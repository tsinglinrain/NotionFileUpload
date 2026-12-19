import os
import json
from typing import Dict

from notion_client import Client

from dotenv import load_dotenv
load_dotenv()

# Initialize the client
NOTION_TOKEN = os.getenv("NOTION_TOKEN", "")
notion = Client(auth=NOTION_TOKEN)

def main():
    response = notion.file_uploads.list()
    print("List of file uploads.")

    with open("./examples/file_uploads/file_uploads1.json", "w", encoding="utf-8") as f:
        json.dump(response, f, ensure_ascii=False, indent=4)



if __name__ == "__main__":
    main()

