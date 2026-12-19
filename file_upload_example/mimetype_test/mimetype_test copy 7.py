import mimetypes
import sys

print(f"操作系统: {sys.platform}")

# 让我们跟踪 init 过程
print("\n=== 追踪初始化过程 ===")

# 创建空实例
mt = mimetypes.MimeTypes()
print(f"空实例: {mt.guess_type('test.ico')}")

# 手动读取系统配置（在 Windows 上会读取注册表）
if sys.platform.startswith('win'):
    print("在 Windows 上，mimetypes 会读取注册表...")

    # 查看 init 前后 types_map 的变化
    print(f"Init 前模块级别: {mimetypes.types_map.get('.ico', 'Not found')}")

    # 强制重新初始化
    mimetypes.init()
    print(f"Init 后模块级别: {mimetypes.types_map.get('.ico', 'Not found')}")

# 检查是否有多个值存在
print(f"\n=== 检查所有 ico 映射 ===")
for strict in [True, False]:
    types = mimetypes.types_map[strict]
    for ext, mime_type in types.items():
        if 'ico' in ext.lower():
            print(f"{'Strict' if strict else 'Non-strict'}: {ext} -> {mime_type}")
