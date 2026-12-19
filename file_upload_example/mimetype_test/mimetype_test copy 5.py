import mimetypes

# 检查用户级别的 mime.types 文件
import os
from pathlib import Path

user_files = [
    os.path.expanduser('~/.mime.types'),
    os.path.expanduser('~/.local/share/mime/mime.types'),
    '/usr/share/mime/mime.types'
]

print("=== 检查用户和系统级 MIME 文件 ===")
for file_path in user_files:
    if os.path.exists(file_path):
        print(f"\n找到文件: {file_path}")
        try:
            with open(file_path, 'r') as f:
                for line_num, line in enumerate(f, 1):
                    if 'ico' in line.lower() and not line.strip().startswith('#'):
                        print(f"Line {line_num}: {line.strip()}")
        except Exception as e:
            print(f"无法读取: {e}")
    else:
        print(f"不存在: {file_path}")

# 也检查是否有环境变量影响
print(f"\n=== 环境变量 ===")
print(f"PYTHONPATH: {os.environ.get('PYTHONPATH', 'Not set')}")
print(f"HOME: {os.environ.get('HOME', 'Not set')}")
