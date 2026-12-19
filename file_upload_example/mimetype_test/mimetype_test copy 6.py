# 检查 mimetypes 模块的内置映射
import mimetypes

# 创建一个完全空的实例，不加载任何外部文件
mt = mimetypes.MimeTypes()
print("=== 空实例的所有 ico 相关映射 ===")
for ext, mime in mt.types_map[True].items():  # True = strict
    if 'ico' in ext:
        print(f"Strict: {ext} -> {mime}")

for ext, mime in mt.types_map[False].items():  # False = non-strict
    if 'ico' in ext:
        print(f"Non-strict: {ext} -> {mime}")
