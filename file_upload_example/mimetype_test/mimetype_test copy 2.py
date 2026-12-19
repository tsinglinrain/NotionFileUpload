import mimetypes
mimetypes.init()  # 强制重新加载
print(f"guess_type: {mimetypes.guess_type('example.ico')}")
print(f"types_map: {mimetypes.types_map.get('.ico', 'Not found')}")
