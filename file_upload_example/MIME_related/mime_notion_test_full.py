from notion_client.notion_mime_detector import NotionMIMETypeDetector
import mimetypes

if __name__ == "__main__":
    # Create an instance
    detector = NotionMIMETypeDetector()

    # Test various file types
    test_files = [
        "example.ico",
        "document.pdf",
        "music.mp3",
        "video.mp4",
        "image.jpg",
        "archive.zip",
        "figure.png",
        "data.json",
        "presentation.pptx",
        "music.flac"
    ]

    print("=== Notion MIME Type Detection Results ===")
    for filename in test_files:
        mime_type, encoding = detector.guess_type(filename)
        is_supported = detector.is_supported_by_notion(filename)

        # Compare with the system default result
        system_mime, _ = mimetypes.guess_type(filename)

        print(f"File: {filename}")
        print(f"  Notion Detection: {mime_type}")
        print(f"  System Default: {system_mime}")
        print(f"  Supported: {is_supported}")
        print(f"  Consistency: {'✓' if mime_type == system_mime else '✗'}")
        print()

    # Display all supported extensions
    print("=== Display Supported Extensions by Category ===")
    categories = detector.get_supported_extensions_by_category()
    for category, extensions in categories.items():
        print(f"{category.upper()}: {', '.join(sorted(extensions))}")
