"""Kiểm tra Job có đủ điều kiện để thực thi hay không."""

from dataclasses import dataclass, field
from pathlib import Path
from database.models import Job

import yaml
import json

@dataclass
class ValidationResult:
    """Kết quả kiểm tra tính hợp lệ của một job."""

    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    @property
    def is_valid(self) -> bool:
        return len(self.errors) == 0

class Validator:
    def __init__(self, workspace_root: str):
        if not isinstance(workspace_root, str):
            raise TypeError("workspace_root must be string")
        elif not workspace_root.strip():
            raise ValueError("workspace_root must contain content")
        
        self.workspace_root = Path(workspace_root).resolve()

    def _resolve_workspace_path(
        self,
        raw_path: str
    ) -> Path | None:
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

        errors = []
        if not isinstance(job, Job):
            errors.append(str(ValueError('job must be Job')))
        metadatas = ['id', 'name', 'task_type', 'config_path']
        for metadata in metadatas:
            try:
                value = getattr(job, metadata)
                if not isinstance(value, str):
                    errors.append(f'{value} must be string')
                elif not value.strip():
                    errors.append(f'{value} must contain content')
            except Exception as e:
                errors.append(str(e))
        return errors

    def _validate_config_file(self, config_path: str) -> tuple[dict | None, list[str]]:
        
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
        try:
            if path.is_file() is False:
                raise ValueError(f'{path} is not regular file')
        except Exception as e:
            errors.append(str(e))

        # Kiểm tra khả năng đọc.
        try:
            with path.open('rb'):
                pass
        except Exception as e:
            errors.append(str(e))

        # Parse nội dung YAML bằng yaml.safe_load() và Kiểm tra YAML có cấu trúc mapping ở cấp cao nhất.
        data = None
        try:
            with open(path, 'r', encoding='utf-8') as file:
                data = yaml.safe_load(file)
            
            if not isinstance(data, dict):
                raise ValueError("The original content of the YAML file must be in a dictionary format.")
        except Exception as e:
            errors.append(str(e))
        
        return (data, errors) if data else (None, errors)

    def _validate_config_schema(self, config: dict) -> list[str]:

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
            if not isinstance(config['schema_version'], str):
                errors.append('schema_version must be string')
            if config['schema_version'] != "1.0":
                errors.append('schema_version must equal "1.0"')
            if not isinstance(config['notebook'], str):
                errors.append('notebook must be string')
            if not config['notebook'].strip():
                errors.append('notebook must contain content')
            if not isinstance(config['inputs'], list):
                errors.append('inputs must be list')
            for input in config['inputs']:
                if not isinstance(input, str):
                    errors.append('content in inputs must be string')
                if not input.strip():
                    errors.append('content must contain content')
            if not isinstance(config['outputs'], dict):
                errors.append('outputs must be dict')
            if config['outputs'].get('directory', None) is None:
                errors.append('outputs must contain directory field')
            if not isinstance(config['outputs']['directory'], str):
                errors.append('outputs.directory must be string')
            if not config['outputs']['directory'].strip():
                errors.append('outputs.directory must contain content')
        except Exception as e:
            errors.append(str(e))
        return errors

    def _validate_notebook(self, notebook_path: str) -> list[str]:
        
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
        try:
            if path.is_file() is False:
                raise ValueError(f'{path} is not regular file')
        except Exception as e:
            errors.append(str(e))

        # Kiểm tra phần mở rộng .ipynb
        try:
            if path.suffix.lower() != '.ipynb':
                raise ValueError('notebook_path must be contain file.ipynb')
        except Exception as e:
            errors.append(str(e))

        # Kiểm tra file có thể đọc.
        try:
            with path.open('rb'):
                pass
        except Exception as e:
            errors.append(str(e))

        # Kiểm tra nội dung JSON hợp lệ.  
        try:
            data = json.loads(path)
            if not isinstance(data, dict):
                raise ValueError("JSON cấp cao nhất phải là object (dict)")
        except Exception as e:
            errors.append(str(e))

        # Kiểm tra cấu trúc notebook cơ bản
        REQUIRED_KEYS = {"cells", "metadata", "nbformat", "nbformat_minor"}
        try:
            with path.open("r", encoding="utf-8") as f:
                data = json.load(f)
            missing_keys = REQUIRED_KEYS - data.keys()
            if missing_keys:
                errors.append(f'Notebook is missing required fields: {missing_keys}')
            if not isinstance(data["cells"], list):
                errors.append("The 'cells' field must be a list.")
            if not isinstance(data["metadata"], dict):
                errors.append("The 'metadata' field must be an object (dict).")
            if not isinstance(data["nbformat"], int) or not isinstance(data["nbformat_minor"], int):
                errors.append("'nbformat' and 'nbformat_minor' must be integers.")

            for i, cell in enumerate(data["cells"]):
                if not isinstance(cell, dict) or "cell_type" not in cell or "source" not in cell:
                    errors.append(f"Cell {i} is missing 'cell_type' or 'source'.")
        except Exception as e:
            errors.append(e)
        return errors
    
    def _validate_inputs(self, inputs: list[str]) -> list[str]:
        
        errors = []
        if not isinstance(inputs, list):
            errors.append('inputs must be list')
        
        if len(inputs) == 0:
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

        all_error = ValidationResult()
        errors = self._validate_job_metadata(job)
        all_error.errors.extend(errors)
        data , errors = self._validate_config_file(job.config_path)
        if data is None:
            all_error.errors.extend(errors)
            return all_error
        errors = self._validate_config_schema(data)
        all_error.errors.extend(errors)
        errors = self._validate_notebook(data['notebook'])
        all_error.errors.extend(errors)
        errors = self._validate_inputs(data['inputs'])
        all_error.errors.extend(errors)
        errors = self._validate_outputs(data['outputs']['directory'])
        all_error.errors.extend(errors)
        return all_error
