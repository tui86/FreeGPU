"""Điểm vào để tải cấu hình và hiển thị thông tin ứng dụng."""

from pathlib import Path
import yaml

BASE_DIR = Path(__file__).resolve().parent
CONFIG_PATH = BASE_DIR / "config.yaml"

def load_config():
    """Tải cấu hình từ file config.yaml.

    Args:
        Không có.

    Returns:
        dict: Dữ liệu cấu hình được nạp từ YAML.
    """
    with CONFIG_PATH.open("r", encoding="utf-8") as file:
        config = yaml.safe_load(file)
    return config

def main():
    """Đọc cấu hình và in các thông tin khởi động chính.

    Args:
        Không có.

    Returns:
        None: Hàm chỉ ghi thông tin ra màn hình.
    """
    config = load_config()
    print(f'app, name: {config['app']['name']}')
    print(f'app, version: {config['app']['version']}')
    print(f'database, url: {config['database']['url']}')
    print(f'storage, root: {config['storage']['root']}')
    print(f'execution, default_backend: {config['execution']['default_backend']}')
    print(f'execution, max_retries: {config['execution']['max_retries']}')

if __name__ == '__main__':
    main()