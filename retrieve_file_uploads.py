import os
import json

from notion_client import Client

# Initialize the client
NOTION_TOKEN = os.getenv("NOTION_TOKEN", "")
notion = Client(auth=NOTION_TOKEN)


def main():
    file_upload_id = "21a99f72-bada-81a9-9dd9-00b28cf7508b" # Replace with your actual file upload id
    response = notion.file_uploads.retrieve(file_upload_id=file_upload_id)

    print("Retrieved file upload")
    with open(
        "./examples/file_uploads/file_uploads_retrieve.json", "w", encoding="utf-8"
    ) as f:
        json.dump(response, f, ensure_ascii=False, indent=4)


if __name__ == "__main__":
    main()
