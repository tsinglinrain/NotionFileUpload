import mimetypes
import sys

print(f"操作系统: {sys.platform}")

# 修复访问 types_map 的方式
print("\n=== 对比不同实例 ===")
fresh_mt = mimetypes.MimeTypes()

# MimeTypes 实例的 types_map 是一个包含两个字典的元组
print(f"fresh_mt.types_map 类型: {type(fresh_mt.types_map)}")
print(f"fresh_mt.types_map 长度: {len(fresh_mt.types_map)}")

# 正确访问方式：types_map[0] 是 strict=True, types_map[1] 是 strict=False
if hasattr(fresh_mt, 'types_map') and isinstance(fresh_mt.types_map, tuple):
    strict_types = fresh_mt.types_map[0]  # strict=True
    nonstrict_types = fresh_mt.types_map[1]  # strict=False

    print(f"全新实例 strict .ico: {strict_types.get('.ico', 'Not found')}")
    print(f"全新实例 non-strict .ico: {nonstrict_types.get('.ico', 'Not found')}")

# 对比模块级别
print(f"模块级 types_map .ico: {mimetypes.types_map.get('.ico', 'Not found')}")

# 关键测试：直接比较 guess_type 结果
print(f"\n=== guess_type 结果对比 ===")
print(f"全新实例 guess_type: {fresh_mt.guess_type('test.ico')}")
print(f"模块级 guess_type: {mimetypes.guess_type('test.ico')}")

# 让我们看看是否有其他地方存储了映射
print(f"\n=== 其他可能的映射位置 ===")
if hasattr(mimetypes, 'encodings_map'):
    print(f"encodings_map: {mimetypes.encodings_map}")
if hasattr(mimetypes, 'suffix_map'):
    print(f"suffix_map ico: {mimetypes.suffix_map.get('.ico', 'Not found')}")
