import mimetypes
import sys

print(f"操作系统: {sys.platform}")

# 正确的方式访问 types_map
print("\n=== 检查所有 ico 映射 ===")
print("types_map 结构:", type(mimetypes.types_map))

# types_map 实际上是一个普通字典，不是按 strict/non-strict 分的
for ext, mime_type in mimetypes.types_map.items():
    if 'ico' in ext.lower():
        print(f"映射: {ext} -> {mime_type}")

# 让我们看看 types_map 的完整结构
print(f"\ntypes_map 类型: {type(mimetypes.types_map)}")
print(f"是否为空: {len(mimetypes.types_map) == 0}")

# 创建全新实例并比较
print("\n=== 对比不同实例 ===")
fresh_mt = mimetypes.MimeTypes()
print(f"全新实例的 types_map: {fresh_mt.types_map.get('.ico', 'Not found')}")
print(f"模块级 types_map: {mimetypes.types_map.get('.ico', 'Not found')}")

# 检查是否有 common_types 和 types_map 的区别
print(f"\ncommon_types: {mimetypes.common_types.get('.ico', 'Not found')}")
