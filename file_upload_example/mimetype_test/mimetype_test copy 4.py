import mimetypes

# 查看模块初始化前后的差异
print("=== 重新初始化前 ===")
mt_fresh = mimetypes.MimeTypes()
print(f"Fresh instance: {mt_fresh.guess_type('example.ico')}")

print("\n=== 模块级别（已初始化）===")
print(f"Module level: {mimetypes.guess_type('example.ico')}")

# 查看实际加载了哪些文件
print(f"\nKnown files: {mimetypes.knownfiles}")

# 尝试手动添加路径并重新初始化
mimetypes.init(files=None)  # 使用默认文件列表
print(f"\nAfter manual init: {mimetypes.guess_type('example.ico')}")

# 检查模块内部是否有额外的硬编码映射
print(f"\nTypes map ico: {mimetypes.types_map.get('.ico')}")
print(f"Suffix map ico: {mimetypes.suffix_map.get('.ico', 'Not found')}")
