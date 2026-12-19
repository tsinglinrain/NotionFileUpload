import time
import requests
from pprint import pprint
from typing import Dict, List, Any
from dotenv import load_dotenv
import os
import json

# 仅本地开发时加载 .env 文件（Docker 环境会跳过）
if os.getenv("ENV") != "production":
    load_dotenv()  # 默认加载 .env 文件

class NotionClientFileUpload:
    def __init__(self, token, database_id):
        self.token = token
        self.database_id = database_id
        self.file_upload_id = None
        self.headers = {
            "Authorization": "".join(["Bearer", " ", token]),
            "Notion-Version": "2022-06-28"
        }

    def cre_file_upload(self, filename="file_upload_test"):

        url = "https://api.notion.com/v1/file_uploads"
        headers = self.headers | {"Content-Type": "application/json"}
        # payload = {"filename": filename}
        payload = {}

        response = requests.post(url, headers=headers, json=payload)

        # 打印响应状态码和内容
        print(f"Status Code: {response.status_code}")
        with open("cre_file_uploads.json", "w", encoding="utf-8") as f:
            json.dump(response.json(), f, ensure_ascii=False, indent=4)
        
        data: Dict = response.json()
        self.file_upload_id = data.get("id", "")
        return data.get("id", "")  # 返回响应的 JSON 数据

    def sent_file_upload(self, file_path, content_type):
    
        url = f"https://api.notion.com/v1/file_uploads/{self.file_upload_id}/send"

        headers = self.headers

        filename = os.path.basename(file_path)
        
        with open(file_path, "rb") as f:
            files = {
                "file": (filename, f, content_type)
            }
            response = requests.post(url, headers=headers, files=files)

        print(f"Status Code: {response.status_code}")
        print("Response Body:", response.json())

    def sent_file_upload_url(self, file_url, name):
        '''Importing external files'''

        url = f"https://api.notion.com/v1/file_uploads"

        headers = self.headers | {"Content-Type": "application/json"}

        payload = {
            "mode": "external_url",
            "external_url": file_url,
            "filename": name   
        }


        response = requests.post(url, headers=headers, json=payload)

        print(f"Status Code: {response.status_code}")
        try:
            print("Response JSON:", response.json())
        except ValueError:
            print("Response Text:", response.text)

    def complete_file_upload(self):
        '''大文件分段上传才有用'''
        url = f"https://api.notion.com/v1/file_uploads/{self.file_upload_id}/complete"

        headers = self.headers | {"Content-Type": "application/json"}

        response = requests.post(url, headers=headers)
        print(f"Status Code: {response.status_code}")
        # 如果返回的是 JSON，可以用 response.json()：
        try:
            print("Response JSON:", response.json())
        except ValueError:
            print("Response Text:", response.text)
    
    def create_page(self, title="Image Upload Test"):
        """Create a new page in the database
        
        这里作为图片上传的展示"""
        url = "https://api.notion.com/v1/pages"
        headers = self.headers | {"Content-Type": "application/json"}
        payload = {
            "parent": {"database_id": self.database_id},
            "properties": {
                "Name": {
                    "title": [
                        {
                            "text": {
                                "content": title
                            }
                        }
                    ]
                },
                "Files": {
                    "type": "files",
                    "files": [
                        {
                            "type": "file_upload",
                            "file_upload": {
                                "id": self.file_upload_id
                            },
                        }
                    ]
                }
            },
            "children": [
                # {
                #     "type": "image",
                #     "image": {
                #         "type": "file_upload",
                #         "file_upload": {
                #             "id": self.file_upload_id
                #         }
                #     }
                # },
                {
                    "type": "video",
                    "video": {
                        "type": "file_upload",
                        "file_upload": {
                            "id": self.file_upload_id
                        }
                    }
                }
            ]
        }
        response = requests.post(url, headers=headers, json=payload)
        print(f"Status Code: {response.status_code}")

    def create_page_external(self, title="Image Upload Test"):
        """Create a new page in the database
        
        这里作为图片上传的展示"""
        url = "https://api.notion.com/v1/pages"
        headers = self.headers | {"Content-Type": "application/json"}
        payload = {
            "parent": {"database_id": self.database_id},
            "properties": {
                "Name": {
                    "title": [
                        {
                            "text": {
                                "content": title
                            }
                        }
                    ]
                },
                "Files": {
                    "type": "files",
                    "files": [
                        {
                            "type": "file_upload",
                            "file_upload": {
                                "id": self.file_upload_id
                            },
                            # "name": "logotest.png"
                        }
                    ]
                },
                # "Files2": {
                #     "type": "files",
                #     "files": [
                #         {
                #             "type": "external",
                #             "external": {
                #                 "url": "https://theinitium.com/wp-content/uploads/2023/12/473029c00d4b45778c1f0b459bf2d532.jpg?w=1024"
                #             },
                #             # "name": "logotest.png"
                #         }
                #     ]
                # }
            },
            # "children": [
            #     {
            #         "type": "image",
            #         "image": {
            #             "type": "file_upload",
            #             "file_upload": {
            #                 "id": self.file_upload_id
            #             }
            #         }
            #     },
            #     {
            #         "type": "image",
            #         "image": {
            #             "type": "external",
            #             "external": {
            #                 "url": "https://theinitium.com/wp-content/uploads/2023/12/473029c00d4b45778c1f0b459bf2d532.jpg?w=1024"
            #             }
            #         }
            #     }
            # ]
        }
        response = requests.post(url, headers=headers, json=payload)
        print(f"Status Code: {response.status_code}")

    def list_file_uploads(self):
        url = "https://api.notion.com/v1/file_uploads?page_size=100"
        headers = self.headers | {"accept": "application/json"}
        response = requests.get(url, headers=headers)
        print(f"Status Code: {response.status_code}")
        # print("Response Body:", response.text)
        # print("Response Json:", response.json())


        data: Dict = response.json()
        with open("file_uploads1.json", "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

        return data.get("results", [])

def notion_para_get():

    database_id = os.getenv("NOTION_DATABASE_ID")
    token = os.getenv("NOTION_TOKEN")
    return database_id, token


def main():
    database_id, token = notion_para_get()
    print(token)
    notionclient = NotionClientFileUpload(token, database_id)
    # id = notionclient.cre_file_upload()
    print(id)
    notionclient.file_upload_id = "1fa99f72-bada-8138-b72f-00b2fd64fc79"
    # file_path="wuhouguozhi.png"
    # file_path = "lixi.png"
    # file_path = "jinriligang.jpg"
    # file_path = "juejiangyouxi.png"
    # notionclient.sent_file_upload(file_path)
    # time.sleep(10)
    # notionclient.complete_file_upload()
    notionclient.create_page()

def main2():
    database_id, token = notion_para_get()
    print(token)

    # file_path = "冰刃鸢尾.png"
    # file_path = "JKbaohufa.png"
    file_path = "zhonglishixiao.mp4"
    content_type="video/mp4"
    file_title = file_path.split(".")[0]

    notionclient = NotionClientFileUpload(token, database_id)
    id = notionclient.cre_file_upload(filename=file_title)
    print(id)

    notionclient.sent_file_upload(file_path, content_type=content_type)
    # time.sleep(10)
    notionclient.create_page(title=file_title)

def test():
    database_id, token = notion_para_get()
    print(token)
    notionclient = NotionClientFileUpload(token, database_id)
    notionclient.list_file_uploads()

def test_Importing_external_files():
    database_id, token = notion_para_get()
    print(token)
    file_url = "https://cn.bing.com/th?id=OHR.MonaValePool_ZH-CN7968271596_UHD.jpg"
    notionclient = NotionClientFileUpload(token, database_id)
    notionclient.sent_file_upload_url(file_url)
    time.sleep(10)
    notionclient.list_file_uploads()

def test_create_page_external():
    database_id, token = notion_para_get()
    # print(token)
    notionclient = NotionClientFileUpload(token, database_id)
    # id = notionclient.cre_file_upload()
    print(id)
    notionclient.file_upload_id = "1fa99f72-bada-8138-b72f-00b2fd64fc79"
    notionclient.create_page_external(title="Image Upload Test for LinuxDO")

def test_create_page_external_all():
    database_id, token = notion_para_get()
    print(token)
    file_url = "https://fanjiao-media.fanjiao.co/FoXrhlrnTtn4cQVF9NH2cTtROFoO?imageMogr2/crop/!1075.8370370370371x1438a0a0/format/png/thumbnail/400x"
    notionclient = NotionClientFileUpload(token, database_id)
    notionclient.sent_file_upload_url(file_url, "luoyinji.png")
    time.sleep(20)
    # notionclient.list_file_uploads()
    notionclient.create_page_external()

def list_all():
    database_id, token = notion_para_get()
    print(token)
    notionclient = NotionClientFileUpload(token, database_id)

    notionclient.list_file_uploads()

def test_cre_files_upload():
    database_id, token = notion_para_get()
    print(token)
    notionclient = NotionClientFileUpload(token, database_id)
    notionclient.cre_file_upload(filename="test_cre_file_upload.png")

if __name__ == "__main__":
    # main()
    # main2()
    # test()
    # test_Importing_external_files()
    # test_create_page_external()
    # test_create_page_external_all()
    # list_all()
    test_cre_files_upload()