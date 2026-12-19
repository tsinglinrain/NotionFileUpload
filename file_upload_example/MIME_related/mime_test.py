import mimetypes
mimetypes.init(files=[])

file_name = "example.mkv"  # Replace with your file name
mime_type, _ = mimetypes.guess_type(file_name)

print(mime_type)
