import json
import requests
import mimetypes
import os
from typing import Optional, Dict, Any, List
from pathlib import Path


class NotionFileUploader:
    """
    A class to handle Notion file uploads and attachments to database pages.
    
    This class implements the complete file upload lifecycle:
    1. Create a file upload object
    2. Send the file content to Notion
    3. Attach the file to database pages or blocks
    """
    
    def __init__(self, notion_token: str):
        """
        Initialize the NotionFileUploader.
        
        Args:
            notion_token (str): Your Notion API token
            notion_version (str): Notion API version to use
        """
        self.notion_token = notion_token
        self.notion_version = "2022-06-28"
        self.base_url = "https://api.notion.com/v1"
        self.headers = {
            "Authorization": f"Bearer {self.notion_token}",
            "Content-Type": "application/json",
            "Notion-Version": self.notion_version
        }
    
    def create_file_upload(self, filename: str, content_type: str) -> Dict[str, Any]:
        """
        Step 1: Create a file upload object.
        
        Args:
            filename (str): Name of the file to upload
            content_type (str): MIME type of the file
            
        Returns:
            Dict containing the file upload object with id and upload_url
            
        Raises:
            Exception: If the file upload creation fails
        """
        payload = {
            "filename": filename,
            "content_type": content_type
        }
        
        response = requests.post(
            f"{self.base_url}/file_uploads",
            json=payload,
            headers=self.headers
        )
        
        if response.status_code != 200:
            raise Exception(
                f"File upload creation failed with status code {response.status_code}: {response.text}"
            )
        
        return response.json()
    
    def send_file_content(self, file_upload_id: str, file_path: str) -> Dict[str, Any]:
        """
        Step 2: Send the actual file content to Notion.
        
        Args:
            file_upload_id (str): The ID from the file upload object
            file_path (str): Path to the file to upload
            
        Returns:
            Dict containing the updated file upload object
            
        Raises:
            Exception: If the file upload fails
            FileNotFoundError: If the file doesn't exist
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
        
        filename = os.path.basename(file_path)
        content_type, _ = mimetypes.guess_type(file_path)
        
        if content_type is None:
            content_type = "application/octet-stream"
        
        headers = {
            "Authorization": f"Bearer {self.notion_token}",
            "Notion-Version": self.notion_version
        }
        
        with open(file_path, "rb") as f:
            files = {
                "file": (filename, f, content_type)
            }
            
            response = requests.post(
                f"{self.base_url}/file_uploads/{file_upload_id}/send",
                headers=headers,
                files=files
            )
        
        if response.status_code != 200:
            raise Exception(
                f"File upload failed with status code {response.status_code}: {response.text}"
            )
        
        return response.json()
    
    def upload_file(self, file_path: str) -> str:
        """
        Complete file upload process (Steps 1 and 2 combined).
        
        Args:
            file_path (str): Path to the file to upload
            
        Returns:
            str: The file_upload_id that can be used to attach the file
            
        Raises:
            Exception: If any step of the upload process fails
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
        
        filename = os.path.basename(file_path)
        content_type, _ = mimetypes.guess_type(file_path)
        
        if content_type is None:
            content_type = "application/octet-stream"
        
        # Step 1: Create file upload object
        print(f"Creating file upload object for {filename}...")
        file_upload_obj = self.create_file_upload(filename, content_type)
        file_upload_id = file_upload_obj["id"]
        
        # Step 2: Send file content
        print(f"Uploading file content...")
        upload_result = self.send_file_content(file_upload_id, file_path)
        
        if upload_result["status"] == "uploaded":
            print(f"File uploaded successfully! ID: {file_upload_id}")
            return file_upload_id
        else:
            raise Exception(f"File upload failed. Status: {upload_result['status']}")
    
    def attach_file_to_page_property(
        self, 
        page_id: str, 
        file_upload_id: str, 
        property_name: str, 
        file_name: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Step 3: Attach uploaded file to a files property on a database page.
        
        Args:
            page_id (str): ID of the page to update
            file_upload_id (str): ID of the uploaded file
            property_name (str): Name of the files property to update
            file_name (str, optional): Display name for the file
            
        Returns:
            Dict containing the updated page object
            
        Raises:
            Exception: If the attachment fails
        """
        file_obj = {
            "type": "file_upload",
            "file_upload": {"id": file_upload_id}
        }
        
        if file_name:
            file_obj["name"] = file_name
        
        payload = {
            "properties": {
                property_name: {
                    "type": "files",
                    "files": [file_obj]
                }
            }
        }
        
        response = requests.patch(
            f"{self.base_url}/pages/{page_id}",
            json=payload,
            headers=self.headers
        )
        
        if response.status_code != 200:
            raise Exception(
                f"File attachment failed with status code {response.status_code}: {response.text}"
            )
        
        return response.json()
    
    def append_multiple_files_to_property(
        self, 
        page_id: str, 
        file_upload_ids: List[str], 
        property_name: str, 
        file_names: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """
        Attach multiple uploaded files to a files property on a database page.
        
        Args:
            page_id (str): ID of the page to update
            file_upload_ids (List[str]): List of uploaded file IDs
            property_name (str): Name of the files property to update
            file_names (List[str], optional): Display names for the files
            
        Returns:
            Dict containing the updated page object
            
        Raises:
            Exception: If the attachment fails
        """
        files = []
        
        for i, file_upload_id in enumerate(file_upload_ids):
            file_obj = {
                "type": "file_upload",
                "file_upload": {"id": file_upload_id}
            }
            
            if file_names and i < len(file_names):
                file_obj["name"] = file_names[i]
            
            files.append(file_obj)
        
        payload = {
            "properties": {
                property_name: {
                    "type": "files",
                    "files": files
                }
            }
        }
        
        response = requests.patch(
            f"{self.base_url}/pages/{page_id}",
            json=payload,
            headers=self.headers
        )
        
        if response.status_code != 200:
            raise Exception(
                f"Multiple files attachment failed with status code {response.status_code}: {response.text}"
            )
        
        return response.json()
    
    def add_file_block_to_page(
        self, 
        page_id: str, 
        file_upload_id: str, 
        block_type: str = "file"
    ) -> Dict[str, Any]:
        """
        Add a file block (file, image, video, audio, pdf) to a page.
        
        Args:
            page_id (str): ID of the page to add the block to
            file_upload_id (str): ID of the uploaded file
            block_type (str): Type of block ("file", "image", "video", "audio", "pdf")
            
        Returns:
            Dict containing the response from the append operation
            
        Raises:
            Exception: If the block addition fails
        """
        valid_block_types = ["file", "image", "video", "audio", "pdf"]
        if block_type not in valid_block_types:
            raise ValueError(f"Invalid block type. Must be one of: {valid_block_types}")
        
        payload = {
            "children": [
                {
                    "object": "block",
                    "type": block_type,
                    block_type: {
                        "type": "file_upload",
                        "file_upload": {
                            "id": file_upload_id
                        }
                    }
                }
            ]
        }
        
        response = requests.patch(
            f"{self.base_url}/blocks/{page_id}/children",
            json=payload,
            headers=self.headers
        )
        
        if response.status_code != 200:
            raise Exception(
                f"Block append failed with status code {response.status_code}: {response.text}"
            )
        
        return response.json()
    
    def upload_and_attach_to_property(
        self, 
        file_path: str, 
        page_id: str, 
        property_name: str, 
        file_name: Optional[str] = None
    ) -> str:
        """
        Complete workflow: Upload a file and attach it to a page property.
        
        Args:
            file_path (str): Path to the file to upload
            page_id (str): ID of the page to update
            property_name (str): Name of the files property to update
            file_name (str, optional): Display name for the file
            
        Returns:
            str: The file_upload_id of the uploaded file
            
        Raises:
            Exception: If any step fails
        """
        # Upload the file
        file_upload_id = self.upload_file(file_path)
        
        # Attach to page property
        display_name = file_name or os.path.basename(file_path)
        self.attach_file_to_page_property(page_id, file_upload_id, property_name, display_name)
        
        print(f"File successfully attached to page property '{property_name}'")
        return file_upload_id


# Example usage
if __name__ == "__main__":
    # Initialize the uploader
    NOTION_TOKEN = "your_notion_token_here"
    uploader = NotionFileUploader(NOTION_TOKEN)
    
    # Example 1: Upload a file and get the ID
    try:
        file_upload_id = uploader.upload_file("path/to/your/file.pdf")
        print(f"Uploaded file ID: {file_upload_id}")
    except Exception as e:
        print(f"Upload failed: {e}")
    
    # Example 2: Attach uploaded file to a database page property
    try:
        PAGE_ID = "your_page_id_here"
        PROPERTY_NAME = "Attachments"  # Name of your files property
        
        result = uploader.attach_file_to_page_property(
            page_id=PAGE_ID,
            file_upload_id=file_upload_id,
            property_name=PROPERTY_NAME,
            file_name="My Document.pdf"
        )
        print("File attached successfully!")
    except Exception as e:
        print(f"Attachment failed: {e}")
    
    # Example 3: Complete workflow in one step
    try:
        file_id = uploader.upload_and_attach_to_property(
            file_path="path/to/your/file.pdf",
            page_id=PAGE_ID,
            property_name=PROPERTY_NAME,
            file_name="Complete Workflow File.pdf"
        )
        print(f"Complete workflow successful! File ID: {file_id}")
    except Exception as e:
        print(f"Workflow failed: {e}")