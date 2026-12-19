import requests
from notion_client import Client
from dotenv import load_dotenv
import os
import re
from typing import Dict, List, Any
import logging
from pprint import pprint
import json

# 仅本地开发时加载 .env 文件（Docker 环境会跳过）
if os.getenv("ENV") != "production":
    load_dotenv()  # 默认加载 .env 文件


class NotionClient:
    def __init__(self, database_id, token, payment_platform):
        self.database_id = database_id
        self.token = token
        self.client: Client = Client(auth=token)
        self.payment_platform = payment_platform

    def create_page(self, properties):
        """Create a new page in the database"""

        try:
            self.client.pages.create(
                icon={"type": "emoji", "emoji": "🎧"},  # 非常贴合,堪称完美图标
                # cover # 也没有需求
                parent={"database_id": self.database_id},
                properties=properties,
                # children=blocks,  # 不要children
            )
            logging.info("Page created successfully\n上传成功")
            print("Page created successfully\n上传成功")
        except Exception as e:
            logging.error(
                f"Failed to create page: {e}\n创建页面失败,自动跳过,请自行检查"
            )
            print(f"Failed to create page: {e}\n创建页面失败,自动跳过,请自行检查")

    def cre_in_database_paper(
        self,
        name,
        description,
        description_sequel,
        publish_date,
        update_frequency,
        ori_price,
        author_name,
        up_name,
        tags,
        source,
        main_cv,
        main_cv_role,
        supporting_cv,
        supporting_cv_role,
        commercial_drama,
        episode_count,
        album_Link,
        platform="饭角",
        time_zone="Asia/Shanghai",
    ):
        """Create a new page in the database"""
        properties = {
            "Name": {"title": [{"text": {"content": name}}]},
            "简介": {"rich_text": [{"text": {"content": description}}]},
            "简介续": {"rich_text": [{"text": {"content": description_sequel}}]},
            "Publish Date": {
                "date": {
                    "start": publish_date,
                    "time_zone": time_zone,  # 时区, 参见官方文档
                }
            },
            "更新": {"select": {"name": update_frequency}},
            "Price": {"number": ori_price},
            "原著": {"select": {"name": author_name}},
            "up主": {"select": {"name": up_name}},
            "Tags": {"multi_select": tags},
            "来源": {"select": {"name": source}},
            "cv主役": {"multi_select": main_cv},
            "饰演角色": {"multi_select": main_cv_role},
            "cv协役": {"multi_select": supporting_cv},
            "协役饰演角色": {"multi_select": supporting_cv_role},
            "商剧": {"select": {"name": commercial_drama}},
            "Episode Count": {"number": episode_count},
            "Album Link": {"url": album_Link},
            "Platform": {"multi_select": [{"name": platform}]},
        }
        self.create_page(properties)

    def get_page(self, page_id):
        """Retrieve a page from the database"""
        try:
            page = self.client.pages.retrieve(page_id=page_id)
            logging.info("Page retrieved successfully\n获取成功")
            print("Page retrieved successfully\n获取成功")
            return page
        except Exception as e:
            logging.error(f"Failed to retrieve page: {e}\n获取页面失败,请自行检查")
            print(f"Failed to retrieve page: {e}\n获取页面失败,请自行检查")
            return None

    def update_page(self, page_id, properties):
        """Update an existing page in the database"""
        try:
            self.client.pages.update(
                icon={"type": "emoji", "emoji": "🎧"},  # 非常贴合,堪称完美图标
                page_id=page_id,
                properties=properties,
            )
            logging.info("Page updated successfully\n更新成功")
            print("Page updated successfully\n更新成功")
        except Exception as e:
            logging.error(f"Failed to update page: {e}\n更新页面失败,请自行检查")
            print(f"Failed to update page: {e}\n更新页面失败,请自行检查")

    def update_in_database_paper(
        self,
        page_id,
        name,
        description,
        description_sequel,
        publish_date,
        update_frequency,
        ori_price,
        author_name,
        up_name,
        tags,
        source,
        main_cv,
        main_cv_role,
        supporting_cv,
        supporting_cv_role,
        commercial_drama,
        episode_count,
        album_Link,
        platform="饭角",
        time_zone="Asia/Shanghai",
    ):
        """Create a new page in the database"""
        properties = {
            "Name": {"title": [{"text": {"content": name}}]},
            "简介": {"rich_text": [{"text": {"content": description}}]},
            "简介续": {"rich_text": [{"text": {"content": description_sequel}}]},
            "Publish Date": {
                "date": {
                    "start": publish_date,
                    "time_zone": time_zone,  # 时区, 参见官方文档
                }
            },
            "更新": {"select": {"name": update_frequency}},
            "Price": {"number": ori_price},
            "原著": {"select": {"name": author_name}},
            "up主": {"select": {"name": up_name}},
            "Tags": {"multi_select": tags},
            "来源": {"select": {"name": source}},
            "cv主役": {"multi_select": main_cv},
            "饰演角色": {"multi_select": main_cv_role},
            "cv协役": {"multi_select": supporting_cv},
            "协役饰演角色": {"multi_select": supporting_cv_role},
            "商剧": {"select": {"name": commercial_drama}},
            "Episode Count": {"number": episode_count},
            "Album Link": {"url": album_Link},
            "Platform": {"multi_select": [{"name": platform}]},
        }
        self.update_page(page_id, properties)


def page_test():
    """测试函数"""
    page_id = "1e899f72bada802ab959c21dd86be8c3"
    database_id = os.getenv("NOTION_DATABASE_ID")
    token = os.getenv("NOTION_TOKEN")

    notion_client = NotionClient(database_id, token, "fanjiao")
    page = notion_client.get_page(page_id)
    with open("page.json", "w", encoding="utf-8") as f:
        json.dump(page, f, ensure_ascii=False, indent=4)
    # pprint(page)


if __name__ == "__main__":
    # main()
    # main_update()
    page_test()
