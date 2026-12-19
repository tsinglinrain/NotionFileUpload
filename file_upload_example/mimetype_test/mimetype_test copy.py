import mimetypes
import os

# 检查各个 mime.types 文件中关于 .ico 的定义
known_files = ['/etc/mime.types', '/etc/httpd/mime.types', '/etc/httpd/conf/mime.types',
               '/etc/apache/mime.types', '/etc/apache2/mime.types']

for file_path in known_files:
    if os.path.exists(file_path):
        print(f"\n=== {file_path} ===")
        try:
            with open(file_path, 'r') as f:
                for line_num, line in enumerate(f, 1):
                    if 'ico' in line.lower() and not line.strip().startswith('#'):
                        print(f"Line {line_num}: {line.strip()}")
        except:
            print("无法读取文件")
