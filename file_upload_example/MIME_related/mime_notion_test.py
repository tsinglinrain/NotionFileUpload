from notion_client.notion_mime_detector import NotionMIMETypeDetector

# Basic usage
mime_type, encoding = NotionMIMETypeDetector.guess_type("example.ico")
print(mime_type)  # Output: image/vnd.microsoft.icon

# Handling ambiguous file types
video_mime, _ = NotionMIMETypeDetector.guess_type("./yyy/movie.mp4", "video")
print(video_mime)  # Output: video/mp4
audio_mime, _ = NotionMIMETypeDetector.guess_type("song.mp4", "audio")
print(audio_mime)  # Output: audio/mp4

# Check if the file is supported
is_supported = NotionMIMETypeDetector.is_supported_by_notion("document.pdf")
print(is_supported)  # Output: True

