"""Kiểm tra tính hợp lệ của job trước khi đưa vào quá trình thực thi.

Module này xác thực metadata của job, file cấu hình YAML, schema cấu hình,
notebook Jupyter và các đường dẫn input/output nằm trong workspace được phép.
"""

from dataclasses import dataclass, field
from pathlib import Path
from database.models import Job

import yaml
import json

@dataclass
class ValidationResult:
    """Lưu các lỗi và cảnh báo phát hiện khi kiểm tra một job.

    Attributes:
        errors: Danh sách các lỗi khiến job không hợp lệ.
        warnings: Danh sách các cảnh báo không chặn quá trình thực thi.
    """

    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    @property
    def is_valid(self) -> bool:
        """Cho biết job có hợp lệ hay không."""
        return len(self.errors) == 0

class Validator:
    """Kiểm tra job và các tài nguyên liên quan trong một workspace."""

    def __init__(self, workspace_root: str):
        """Khởi tạo validator với thư mục workspace làm giới hạn đường dẫn.

        Args:
            workspace_root: Đường dẫn đến thư mục workspace hiện hữu.

        Raises:
            TypeError: Khi workspace_root không phải chuỗi.
            ValueError: Khi workspace_root rỗng hoặc không phải thư mục hiện hữu.
        """
        if not isinstance(workspace_root, str):
            raise TypeError("workspace_root must be string")
        elif not workspace_root.strip():
            raise ValueError("workspace_root must contain content")
        
        self.workspace_root = Path(workspace_root).resolve()
        if not self.workspace_root.exists():
            raise ValueError("Workspace root does not exist.")

        if not self.workspace_root.is_dir():
            raise ValueError("Workspace root must be a directory.")

    def _resolve_workspace_path(
        self,
        raw_path: str
    ) -> Path | None:
        """Chuẩn hóa một đường dẫn và đảm bảo nó nằm trong workspace.

        Args:
            raw_path: Đường dẫn tuyệt đối hoặc tương đối cần kiểm tra.

        Returns:
            Đường dẫn tuyệt đối đã chuẩn hóa khi hợp lệ; ngược lại trả về None.
        """
        if not isinstance(raw_path, str) or not raw_path.strip():
            return None

        try:
            path = Path(raw_path)
            candidate = path if path.is_absolute() else self.workspace_root / path
            resolved_path = candidate.resolve()
            if resolved_path.is_relative_to(self.workspace_root):
                return resolved_path
        except (OSError, RuntimeError, ValueError):
            return None

        return None

    def _validate_job_metadata(self, job: Job) -> list[str]:
        """Kiểm tra loại và các trường metadata bắt buộc của job.

        Args:
            job: Job cần kiểm tra.

        Returns:
            Danh sách các lỗi metadata phát hiện được.
        """

        errors = []
        if not isinstance(job, Job):
            errors.append('job must be Job')
            return errors

        metadatas = ['id', 'name', 'task_type', 'config_path']
        for metadata in metadatas:
            try:
                value = getattr(job, metadata, None)
                if not isinstance(value, str):
                    errors.append(f'{value} must be string')
                elif not value.strip():
                    errors.append(f'{value} must contain content')
            except Exception as e:
                errors.append(str(e))
        return errors

    def _validate_config_file(self, config_path: str) -> tuple[dict | None, list[str]]:
        """Đọc và parse file cấu hình YAML từ workspace.

        Args:
            config_path: Đường dẫn đến file cấu hình YAML.

        Returns:
            Dữ liệu YAML dạng dictionary cùng danh sách lỗi; dữ liệu là None nếu
            file không thể đọc hoặc nội dung không hợp lệ.
        """
        
        errors = []
        path = self._resolve_workspace_path(config_path)
        if path is None:
            errors.append(
                f'config_path must be a valid path within workspace_root: {self.workspace_root}'
            )
            return None, errors

        # Kiểm tra config có tồn tại
        if not path.exists():
            errors.append('config path is nonexistence')
            return None, errors

        # Kiểm tra đây là file thông thường
        if path.is_file() is False:
            errors.append(f'{path} is not regular file')
            return None, errors

        # Kiểm tra khả năng đọc.
        try:
            with path.open('rb'):
                pass
        except Exception as e:
            errors.append(str(e))
            return None, errors

        # Parse nội dung YAML bằng yaml.safe_load() và Kiểm tra YAML có cấu trúc mapping ở cấp cao nhất.
        data = None
        try:
            with open(path, 'r', encoding='utf-8') as file:
                data = yaml.safe_load(file)
            
            if not isinstance(data, dict):
                raise ValueError("The original content of the YAML file must be in a dictionary format.")
        except Exception as e:
            errors.append(str(e))
            data = None
        
        return data, errors 
    
    def _validate_config_schema(self, config: dict) -> list[str]:
        """Kiểm tra cấu trúc và kiểu dữ liệu của cấu hình job.

        Args:
            config: Dữ liệu cấu hình đã được parse từ YAML.

        Returns:
            Danh sách các lỗi schema phát hiện được.
        """

        errors = []
        required_keys = {
    "schema_version",
    "notebook",
    "inputs",
    "outputs"
}
        try:
            missing_keys = required_keys - config.keys()
            if missing_keys:
                errors.append(f'config missing keys: {missing_keys}')

            unknown_keys = config.keys() - required_keys
            if unknown_keys:
                errors.append(f'config contain unknown keys: {unknown_keys}')
            if 'schema_version' not in missing_keys:
                if not isinstance(config['schema_version'], str):
                    errors.append('schema_version must be string')
                elif config['schema_version'] != "1.0":
                    errors.append('schema_version must equal "1.0"')
            if 'notebook' not in missing_keys:
                if not isinstance(config['notebook'], str):
                    errors.append('notebook must be string')
                elif not config['notebook'].strip():
                    errors.append('notebook must contain content')
            if 'inputs' not in missing_keys:
                if not isinstance(config['inputs'], list):
                    errors.append('inputs must be list')
                else:
                    for input in config['inputs']:
                        if not isinstance(input, str):
                            errors.append('content in inputs must be string')
                        elif not input.strip():
                            errors.append('content must contain content')
                           
            if 'outputs' not in missing_keys:
                if not isinstance(config['outputs'], dict):
                    errors.append('outputs must be dict')
                else:
                    unknown_output_keys = set(config['outputs']) - {'directory'}
                    if unknown_output_keys:
                        errors.append(
                            f'outputs contains unknown keys: {unknown_output_keys}'
                        )

                    if 'directory' not in config['outputs']:
                        errors.append('outputs must contain directory field')
                    else:
                        directory = config['outputs']['directory']

                        if not isinstance(directory, str):
                            errors.append('outputs.directory must be string')
                        elif not directory.strip():
                            errors.append('outputs.directory must contain content')

        except Exception as e:
            errors.append(str(e))
        return errors

    def _validate_notebook(self, notebook_path: str) -> list[str]:
        """Kiểm tra file notebook Jupyter và cấu trúc tối thiểu của nó.

        Args:
            notebook_path: Đường dẫn đến file .ipynb trong workspace.

        Returns:
            Danh sách các lỗi notebook phát hiện được.
        """
        
        errors = []
        path = self._resolve_workspace_path(notebook_path)
        if path is None:
            errors.append(
                f'config_path must be a valid path within workspace_root: {self.workspace_root}'
            )
            return errors

        # Kiểm tra file tồn tại.
        if not path.exists():
            errors.append('config path is nonexistence')
            return errors

        # Kiểm tra là file thông thường.
        if path.is_file() is False:
            errors.append(f'{path} is not regular file')
            return errors

        # Kiểm tra phần mở rộng .ipynb
        if path.suffix.lower() != '.ipynb':
            errors.append('notebook_path must be contain file.ipynb')
            return errors

        # Kiểm tra file có thể đọc.
        try:
            with path.open('rb'):
                pass
        except Exception as e:
            errors.append(str(e))
            return errors

        # Kiểm tra cấu trúc notebook cơ bản
        REQUIRED_KEYS = {"cells", "metadata", "nbformat", "nbformat_minor"}
        try:
            with path.open("r", encoding="utf-8") as f:
                data = json.load(f)

            if not isinstance(data, dict):
                errors.append("Notebook root must be a dictionary.")
                return errors
            missing_keys = REQUIRED_KEYS - data.keys()
            if missing_keys:
                errors.append(f'Notebook is missing required fields: {missing_keys}')
            if'metadata' not in missing_keys and not isinstance(data["metadata"], dict):
                errors.append("The 'metadata' field must be an object (dict).")
            if 'nbformat' in data:
                nbformat = data['nbformat']

                if type(nbformat) is not int:
                    errors.append('nbformat must be integer')
                elif nbformat < 1:
                    errors.append('nbformat must be greater than or equal to 1')

            if 'nbformat_minor' in data:
                nbformat_minor = data['nbformat_minor']

                if type(nbformat_minor) is not int:
                    errors.append('nbformat_minor must be integer')
                elif nbformat_minor < 0:
                    errors.append('nbformat_minor must be greater than or equal to 0')
            if 'cells' not in missing_keys and not isinstance(data["cells"], list):
                errors.append("The 'cells' field must be a list.")
                return errors
            if 'cells' not in missing_keys:
                for i, cell in enumerate(data["cells"]):
                    if not isinstance(cell, dict):
                        errors.append(f"Cell {i} must be dict.")
                        continue
                    if 'cell_type' not in cell:
                        errors.append(f'Cell {i} must contain cell type')
                    else:
                        cell_type = cell['cell_type']

                        if not isinstance(cell_type, str):
                            errors.append(f'Cell {i}: cell_type must be string')
                        elif cell_type not in {'code', 'markdown', 'raw'}:
                            errors.append(f'Cell {i}: invalid cell_type')
                    if 'source' not in cell:
                        errors.append(f'Cell {i} must contain source')
                    else:
                        source = cell['source']
                        if isinstance(source, str):
                            pass
                        elif isinstance(source, list):
                            if not all(isinstance(item, str) for item in source):
                                errors.append('source must be str or List[str]')
                        else:
                            errors.append('source must be str or List[str]')
        except Exception as e:
            errors.append(str(e))
            
        return errors
    
    def _validate_inputs(self, inputs: list[str]) -> list[str]:
        """Kiểm tra danh sách các file input của job.

        Args:
            inputs: Danh sách đường dẫn input trong workspace.

        Returns:
            Danh sách các lỗi input phát hiện được.
        """
        
        errors = []
        if not isinstance(inputs, list):
            return ['inputs must be list']

        if not inputs:
            return []
        
        for i in inputs:
            if not isinstance(i, str):
                errors.append('content in inputs must be string')
                continue

            path = self._resolve_workspace_path(i)
            if path is None:
                errors.append(
                f'config_path must be a valid path within workspace_root: {self.workspace_root}'
            )
                continue
            
            if not path.exists():
                errors.append('Path must be exists.')
                continue

            if not path.is_file():
                errors.append(f'{path} must is a file.')
                continue
            
            try:
                with path.open('rb'):
                    pass
            except Exception as e:
                errors.append(str(e))
        return errors
    
    def _validate_outputs(self, output_directory: str) -> list[str]:
        """Kiểm tra đường dẫn thư mục output của job.

        Args:
            output_directory: Đường dẫn thư mục output trong workspace.

        Returns:
            Danh sách các lỗi output phát hiện được.
        """

        errors = []
        
        path = self._resolve_workspace_path(output_directory)
        
        if path is None:
                errors.append(
                f'config_path must be a valid path within workspace_root: {self.workspace_root}'
            )
                return errors
        
        if path.exists() and not path.is_dir():
            errors.append('Component must be folder.')

        return errors

    def validate(self, job: Job) -> ValidationResult:
        """Chạy toàn bộ quy trình kiểm tra cho một job.

        Args:
            job: Job cần xác thực.

        Returns:
            Kết quả chứa các lỗi phát hiện trong metadata, cấu hình, notebook,
            input và output của job.
        """

        all_error = ValidationResult()
        if not isinstance(job, Job):
            return ValidationResult(errors=['job must be Job'])
        errors = self._validate_job_metadata(job)
        all_error.errors.extend(errors)
        data , errors = self._validate_config_file(job.config_path)
        if data is None:
            all_error.errors.extend(errors)
            return all_error
        errors = self._validate_config_schema(data)
        all_error.errors.extend(errors)
        if errors:
            return all_error
        errors = self._validate_notebook(data['notebook'])
        all_error.errors.extend(errors)
        errors = self._validate_inputs(data['inputs'])
        all_error.errors.extend(errors)
        errors = self._validate_outputs(data['outputs']['directory'])
        all_error.errors.extend(errors)
        return all_error
