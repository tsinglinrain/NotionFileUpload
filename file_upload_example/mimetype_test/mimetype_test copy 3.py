import mimetypes

# 创建一个全新的 MimeTypes 实例，不加载系统文件
mt = mimetypes.MimeTypes()
print(f"Fresh instance: {mt.guess_type('example.ico')}")

# 查看模块级别的内置类型
print(f"Common types ico: {mimetypes.common_types.get('.ico', 'Not found')}")

# 查看是否在源码的硬编码映射中
import mimetypes
print("Checking mimetypes source...")
