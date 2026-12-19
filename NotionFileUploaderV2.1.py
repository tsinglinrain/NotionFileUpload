import json
import requests
import os
import time
from typing import Optional, Dict, List, Union, Any


class NotionFileUploader:
    """
    Notion API文件管理器，支持：
    1. 上传小于20MB的本地文件到Notion
    2. 从外部URL导入文件到Notion
    3. 检索现有文件信息
    """

    def __init__(self, notion_token: str, notion_version: str = "2022-06-28"):
        """
        初始化上传器

        Args:
            notion_token: Notion API token (Bearer token)
            notion_version: Notion API版本
        """
        self.notion_token = notion_token
        self.notion_version = notion_version
        self.base_url = "https://api.notion.com/v1"
        self.headers = {
            "Authorization": f"Bearer {self.notion_token}",
            "Notion-Version": self.notion_version,
        }

    def create_a_file_upload(
        self,
        mode: Optional[str] = "single_part",
        filename: Optional[str] = None,
        content_type: Optional[str] = None,
        number_of_parts: Optional[int] = None,
        external_url: Optional[str] = None,
    ) -> dict:
        """
        创建文件上传对象

        Args:
            filename: 文件名（可选）
            content_type: 文件MIME类型（可选）

        Returns:
            包含file_upload信息的字典，包括id和upload_url
        """
        url = f"{self.base_url}/file_uploads"

        payload: Dict[str, str]  = {"mode": mode}
        if filename:
            payload["filename"] = filename
        if content_type:
            payload["content_type"] = content_type
        if number_of_parts:
            payload["number_of_parts"] = number_of_parts
        if external_url:
            payload["external_url"] = external_url

        headers = self.headers.copy()
        headers["Content-Type"] = "application/json"

        response = requests.post(url, json=payload, headers=headers)

        if response.status_code != 200:
            raise Exception(
                f"File upload object creation failed with status code {response.status_code}: {response.text}"
            )

        return response.json()

    def upload_file_content(
            self,
            file_upload_id: str,
            file_path: str
    ) -> dict:
        """
        步骤2: 上传文件内容

        Args:
            file_upload_id: 从步骤1获得的文件上传ID
            file_path: 本地文件路径

        Returns:
            上传后的文件信息

        这段的原来的代码是没有用函数封装的, 有些困难
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        # 检查文件大小（20MB限制）
        file_size = os.path.getsize(file_path)
        if file_size > 20 * 1024 * 1024:  # 20MB
            raise ValueError("File size exceeds 20MB limit for small file upload")

        url = f"{self.base_url}/file_uploads/{file_upload_id}/send"

        filename = os.path.basename(file_path)

        # 猜测MIME类型
        content_type = self._guess_content_type(file_path)

        headers = self.headers.copy()

        with open(file_path, "rb") as f:
            files = {"file": (filename, f, content_type)}

            response = requests.post(url, headers=headers, files=files)

        if response.status_code != 200:
            raise Exception(
                f"File upload failed with status code {response.status_code}: {response.text}"
            )

        return response.json()

    def upload_file(self, file_path: str, filename: Optional[str] = None) -> str:
        """
        完整的文件上传流程（步骤1+2）

        Args:
            file_path: 本地文件路径
            filename: 自定义文件名（可选，默认使用文件路径中的文件名）

        Returns:
            file_upload_id: 可用于附加到Notion页面/块的文件ID
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        # 如果没有提供filename，从路径中提取
        if not filename:
            filename = os.path.basename(file_path)

        # 猜测内容类型
        content_type = self._guess_content_type(file_path)

        print(f"正在创建文件上传对象: {filename}")

        # 步骤1: 创建文件上传对象
        file_upload_obj = self.create_a_file_upload(filename, content_type)
        file_upload_id = file_upload_obj["id"]

        print(f"文件上传对象已创建，ID: {file_upload_id}")
        print(f"状态: {file_upload_obj['status']}")
        print(f"过期时间: {file_upload_obj['expiry_time']}")

        # 步骤2: 上传文件内容
        print("正在上传文件内容...")
        upload_result = self.upload_file_content(file_upload_id, file_path)

        print(f"文件上传完成！")
        print(f"最终状态: {upload_result['status']}")
        print(f"文件名: {upload_result['filename']}")
        print(f"内容类型: {upload_result['content_type']}")
        print(f"文件大小: {upload_result['content_length']} bytes")

        return file_upload_id

    def _guess_content_type(self, file_path: str) -> str:
        """
        根据文件扩展名猜测MIME类型
        """
        ext = os.path.splitext(file_path)[1].lower()

        mime_types = {
            ".png": "image/png",
            ".jpg": "image/jpeg",
            ".jpeg": "image/jpeg",
            ".gif": "image/gif",
            ".pdf": "application/pdf",
            ".txt": "text/plain",
            ".mp4": "video/mp4",
            ".mp3": "audio/mpeg",
            ".wav": "audio/wav",
            ".doc": "application/msword",
            ".docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            ".zip": "application/zip",
        }

        return mime_types.get(ext, "application/octet-stream")

    def import_external_file(
        self,
        external_url: str,
        filename: str,
        poll_interval: int = 5,
        max_wait_time: int = 300,
    ) -> str:
        """
        从外部URL导入文件到Notion

        Args:
            external_url: 外部文件的公开URL
            filename: 文件名
            poll_interval: 轮询间隔（秒）
            max_wait_time: 最大等待时间（秒）

        Returns:
            file_upload_id: 成功导入后的文件ID
        """
        print(f"正在从外部URL导入文件: {external_url}")

        # 创建外部文件导入请求
        url = f"{self.base_url}/file_uploads"

        payload = {
            "mode": "external_url",
            "external_url": external_url,
            "filename": filename,
        }

        headers = self.headers.copy()
        headers["Content-Type"] = "application/json"

        response = requests.post(url, json=payload, headers=headers)

        if response.status_code != 200:
            raise Exception(
                f"External file import failed with status code {response.status_code}: {response.text}"
            )

        file_upload_obj = response.json()
        file_upload_id = file_upload_obj["id"]

        print(f"外部文件导入请求已创建，ID: {file_upload_id}")
        print(f"初始状态: {file_upload_obj['status']}")

        # 轮询等待导入完成
        return self._wait_for_upload_completion(
            file_upload_id, poll_interval, max_wait_time
        )

    def _wait_for_upload_completion(
        self, file_upload_id: str, poll_interval: int = 5, max_wait_time: int = 300
    ) -> str:
        """
        等待文件上传/导入完成

        Args:
            file_upload_id: 文件上传ID
            poll_interval: 轮询间隔（秒）
            max_wait_time: 最大等待时间（秒）

        Returns:
            file_upload_id: 成功完成后的文件ID
        """
        start_time = time.time()

        while time.time() - start_time < max_wait_time:
            upload_status = self.retrieve_file_upload(file_upload_id)
            status = upload_status["status"]

            print(f"当前状态: {status}")

            if status == "uploaded":
                print("✅ 文件导入成功！")
                if "filename" in upload_status:
                    print(f"文件名: {upload_status['filename']}")
                if "content_type" in upload_status:
                    print(f"内容类型: {upload_status['content_type']}")
                if "content_length" in upload_status:
                    print(f"文件大小: {upload_status['content_length']} bytes")
                return file_upload_id

            elif status == "failed":
                error_msg = "文件导入失败"
                if "file_import_result" in upload_status:
                    import_result = upload_status["file_import_result"]
                    if (
                        import_result.get("type") == "error"
                        and "error" in import_result
                    ):
                        error_detail = import_result["error"]
                        error_msg += f": {error_detail.get('message', 'Unknown error')}"
                raise Exception(error_msg)

            elif status == "pending":
                print(f"文件正在处理中，{poll_interval}秒后重试...")
                time.sleep(poll_interval)

            else:
                print(f"未知状态: {status}，继续等待...")
                time.sleep(poll_interval)

        raise TimeoutError(f"文件导入超时（{max_wait_time}秒）")

    def retrieve_file_upload(self, file_upload_id: str) -> Dict:
        """
        获取文件上传状态

        Args:
            file_upload_id: 文件上传ID

        Returns:
            文件上传状态信息
        """
        url = f"{self.base_url}/file_uploads/{file_upload_id}"

        response = requests.get(url, headers=self.headers)

        if response.status_code != 200:
            raise Exception(
                f"Failed to get file upload status with status code {response.status_code}: {response.text}"
            )

        return response.json()

    def retrieve_page_files(self, page_id: str) -> List[Dict]:
        """
        检索页面中的所有文件

        Args:
            page_id: 页面ID

        Returns:
            页面中的文件列表
        """
        files = []

        # 获取页面信息（包括数据库属性中的文件）
        page_info = self.retrieve_page_info(page_id)

        # 检查页面属性中的文件
        if "properties" in page_info:
            for prop_name, prop_data in page_info["properties"].items():
                if prop_data.get("type") == "files":
                    files.extend(prop_data.get("files", []))

        # 检查页面封面
        if page_info.get("cover"):
            files.append({"type": "cover", "file_info": page_info["cover"]})

        # 检查页面图标
        if page_info.get("icon") and page_info["icon"].get("type") in [
            "file",
            "external",
        ]:
            files.append({"type": "icon", "file_info": page_info["icon"]})

        # 获取页面内容中的文件块
        content_files = self.retrieve_block_files(page_id)
        files.extend(content_files)

        return files

    def retrieve_page_info(self, page_id: str) -> Dict:
        """
        获取页面信息

        Args:
            page_id: 页面ID

        Returns:
            页面信息
        """
        url = f"{self.base_url}/pages/{page_id}"

        response = requests.get(url, headers=self.headers)

        if response.status_code != 200:
            raise Exception(
                f"Failed to retrieve page with status code {response.status_code}: {response.text}"
            )

        return response.json()

    def retrieve_block_files(self, block_id: str) -> List[Dict]:
        """
        检索块中的所有文件

        Args:
            block_id: 块ID或页面ID

        Returns:
            块中的文件列表
        """
        files = []
        url = f"{self.base_url}/blocks/{block_id}/children"

        # 支持分页
        has_more = True
        start_cursor = None

        while has_more:
            params = {}
            if start_cursor:
                params["start_cursor"] = start_cursor

            response = requests.get(url, headers=self.headers, params=params)

            if response.status_code != 200:
                raise Exception(
                    f"Failed to retrieve block children with status code {response.status_code}: {response.text}"
                )

            data = response.json()

            for block in data.get("results", []):
                block_type = block.get("type")

                # 检查各种文件类型的块
                if block_type in ["file", "image", "video", "audio", "pdf"]:
                    file_data = block.get(block_type, {})
                    if file_data:
                        files.append(
                            {
                                "type": block_type,
                                "block_id": block["id"],
                                "file_info": file_data,
                            }
                        )

                # 递归检查子块
                if block.get("has_children"):
                    child_files = self.retrieve_block_files(block["id"])
                    files.extend(child_files)

            has_more = data.get("has_more", False)
            start_cursor = data.get("next_cursor")

        return files

    def download_file(self, file_url: str, local_path: str) -> bool:
        """
        下载Notion中的文件到本地

        Args:
            file_url: Notion文件的临时URL
            local_path: 本地保存路径

        Returns:
            是否下载成功
        """
        try:
            response = requests.get(file_url, stream=True)
            response.raise_for_status()

            os.makedirs(os.path.dirname(local_path), exist_ok=True)

            with open(local_path, "wb") as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)

            print(f"文件已下载到: {local_path}")
            return True

        except Exception as e:
            print(f"下载文件失败: {e}")
            return False

    def refresh_file_urls(self, page_id: str) -> List[Dict]:
        """
        刷新页面中所有文件的临时URL（因为URL会在1小时后过期）

        Args:
            page_id: 页面ID

        Returns:
            刷新后的文件列表
        """
        print(f"正在刷新页面 {page_id} 中的文件URL...")
        return self.retrieve_page_files(page_id)

    def list_file_uploads(
        self,
        status: Optional[str] = None,
        start_cursor: Optional[str] = None,
        page_size: int = 100,
    ) -> Dict[str, Any]:
        """
        List file uploads with pagination support.

        Args:
            status: Optional filter for file upload status (e.g., "pending", "uploaded", "failed")
            start_cursor: Cursor for pagination (optional)
            page_size: Number of results per page (default is 100)
        """
        url = f"{self.base_url}/file_uploads"
        params: Dict[str, Any] = {'page_size': page_size}
        if status:
            params['status'] = status
        if start_cursor:
            params['start_cursor'] = start_cursor
        resp = requests.get(url, headers=self.headers, params=params)
        resp.raise_for_status()
        return resp.json()

# 使用示例
if __name__ == "__main__":
    # 使用示例
    NOTION_TOKEN = "your_notion_token_here"  # 替换为你的Notion API token

    uploader = NotionFileUploader(NOTION_TOKEN)

    print("=== Notion文件管理器示例 ===\n")

    try:
        # 示例1: 上传本地文件
        print("1. 上传本地文件:")
        # file_upload_id = uploader.upload_file("path/to/your/file.png")
        # print(f"✅ 本地文件上传成功！File Upload ID: {file_upload_id}\n")

        # 示例2: 从外部URL导入文件
        print("2. 从外部URL导入文件:")
        # external_file_id = uploader.import_external_file(
        #     "https://example.com/image.png",
        #     "imported_image.png"
        # )
        # print(f"✅ 外部文件导入成功！File Upload ID: {external_file_id}\n")

        # 示例3: 检索页面中的所有文件
        print("3. 检索页面文件:")
        # page_id = "your_page_id_here"
        # files = uploader.retrieve_page_files(page_id)
        # print(f"找到 {len(files)} 个文件:")
        # for i, file in enumerate(files, 1):
        #     print(f"  {i}. 类型: {file['type']}")
        #     if 'file_info' in file:
        #         file_info = file['file_info']
        #         if file_info.get('type') == 'file':
        #             print(f"     URL: {file_info['file']['url'][:50]}...")
        #             print(f"     过期时间: {file_info['file'].get('expiry_time', 'N/A')}")

        # 示例4: 下载文件
        print("4. 下载文件:")
        # file_url = "https://s3.us-west-2.amazonaws.com/secure.notion-static.com/..."
        # success = uploader.download_file(file_url, "downloads/notion_file.png")
        # if success:
        #     print("✅ 文件下载成功！")

        # 示例5: 刷新文件URL
        print("5. 刷新文件URL:")
        # refreshed_files = uploader.refresh_file_urls(page_id)
        # print(f"✅ 已刷新 {len(refreshed_files)} 个文件的URL")

        print("请取消注释相应的代码行来测试各个功能")

    except Exception as e:
        print(f"❌ 操作失败: {e}")
