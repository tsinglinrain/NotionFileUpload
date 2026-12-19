import mimetypes

# 查看所有已知的类型映射
print("Common types:")
for ext, mime in mimetypes.common_types.items():
    if 'ico' in ext:
        print(f"{ext}: {mime}")

print("\nAll types:")
for ext, mime in mimetypes.types_map.items():
    if 'ico' in ext:
        print(f"{ext}: {mime}")

# 查看 mimetypes 从哪里加载了数据
print(f"\nKnown files: {mimetypes.knownfiles}")
