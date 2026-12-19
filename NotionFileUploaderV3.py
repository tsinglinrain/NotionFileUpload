import json
import requests
import os
from typing import Optional, BinaryIO, Dict, Any, Generator


class NotionFileUploadsClient:
    """
    Python client mirroring Notion SDK TypeScript interface for File Uploads.
    Provides methods:
      - create_file_upload
      - send_file_upload
      - complete_file_upload
      - retrieve_file_upload
      - list_file_uploads
    """

    def __init__(self, notion_token: str, notion_version: str = "2022-06-28"):
        self.base_url = "https://api.notion.com/v1"
        self.headers = {
            "Authorization": f"Bearer {notion_token}",
            "Notion-Version": notion_version,
        }

    def create_file_upload(
        self,
        mode: str = 'single_part',
        filename: Optional[str] = None,
        content_type: Optional[str] = None,
        external_url: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Initiate a file upload. For external URL uploads, set mode='external_url' and provide external_url and filename.
        """
        url = f"{self.base_url}/file_uploads"
        payload: Dict[str, Any] = {'mode': mode}
        if filename:
            payload['filename'] = filename
        if content_type:
            payload['content_type'] = content_type
        if external_url:
            payload['external_url'] = external_url

        resp = requests.post(url, headers={**self.headers, 'Content-Type': 'application/json'}, json=payload)
        resp.raise_for_status()
        return resp.json()

    def send_file_upload(
        self,
        file_upload_id: str,
        file_stream: BinaryIO,
        filename: Optional[str] = None,
        content_type: Optional[str] = None,
        part_number: Optional[int] = None,
    ) -> Dict[str, Any]:
        """
        Send file bytes to the upload_url. For single_part, omit part_number. For multi-part, include part_number.
        """
        url = f"{self.base_url}/file_uploads/{file_upload_id}/send"
        files = {}
        meta = {}
        if part_number is not None:
            meta['part_number'] = str(part_number)
        # Fallback filename
        if not filename and hasattr(file_stream, 'name'):
            filename = os.path.basename(file_stream.name)
        if filename:
            meta['filename'] = filename
        if content_type:
            headers = {**self.headers}
        else:
            headers = {**self.headers}
        files['file'] = (filename or 'upload', file_stream, content_type or 'application/octet-stream')

        resp = requests.post(url, headers=headers, files={**files, **meta})
        resp.raise_for_status()
        return resp.json()

    def complete_file_upload(self, file_upload_id: str) -> Dict[str, Any]:
        """
        Complete a multi-part file upload. Marks upload as finished.
        """
        url = f"{self.base_url}/file_uploads/{file_upload_id}/complete"
        resp = requests.post(url, headers=self.headers)
        resp.raise_for_status()
        return resp.json()

    def retrieve_file_upload(self, file_upload_id: str) -> Dict[str, Any]:
        """
        Retrieve status and information about a file upload.
        """
        url = f"{self.base_url}/file_uploads/{file_upload_id}"
        resp = requests.get(url, headers=self.headers)
        resp.raise_for_status()
        return resp.json()

    def list_file_uploads(
        self,
        page_size: int = 100,
        start_cursor: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        List file uploads with pagination support.
        """
        url = f"{self.base_url}/file_uploads"
        params: Dict[str, Any] = {'page_size': page_size}
        if start_cursor:
            params['start_cursor'] = start_cursor
        resp = requests.get(url, headers=self.headers, params=params)
        resp.raise_for_status()
        return resp.json()


# === Test cases ===
if __name__ == '__main__':
    import io
    
    TOKEN = 'your_notion_token'
    client = NotionFileUploadsClient(TOKEN)
    
    # 1. 创建小文件上传
    upload = client.create_file_upload(filename='example.png', content_type='image/png')
    print('create_file_upload:', upload)
    upload_id = upload['id']

    # 2. 发送文件内容
    with open('example.png', 'rb') as f:
        result = client.send_file_upload(upload_id, f)
        print('send_file_upload:', result)

    # 3. 完成（对于 multi-part）
    complete = client.complete_file_upload(upload_id)
    print('complete_file_upload:', complete)

    # 4. 检索
    status = client.retrieve_file_upload(upload_id)
    print('retrieve_file_upload:', status)

    # 5. 列表
    listing = client.list_file_uploads(page_size=5)
    print('list_file_uploads:', listing)
