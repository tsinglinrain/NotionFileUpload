import time
import requests
from pprint import pprint
from typing import Dict, List, Any
from dotenv import load_dotenv
import os
import json
from notion_client import Client

# 仅本地开发时加载 .env 文件（Docker 环境会跳过）
if os.getenv("ENV") != "production":
    load_dotenv()  # 默认加载 .env 文件 


class NotionClient:
    def __init__(self, db_feed_id, token):
        self.client = Client(auth=token)
        self.db_feed_id = db_feed_id

    def get_choose_rss_sources(self):
        """读取订阅源数据库中所有checbox为True 的订阅源
        
        如果数据库包含超过 100 条数据，需要分页获取所有数据"""
        results = []
        next_cursor = None
        while True:
            response = self.client.databases.query(
                database_id=self.db_feed_id,
                filter={"property": "Checkbox", "checkbox": {"equals": True}},
                start_cursor=next_cursor
            )
            results.extend(response["results"])
            next_cursor = response.get("next_cursor")
            if not next_cursor:
                break
        
        # pprint(results)
        # return [{"id": item["id"], "url": item["properties"]["Feed Url"]["url"]} for item in results["results"]]
        with open("rss_sources.json", "w", encoding="utf-8") as f:
            json.dump(results, f, ensure_ascii=False, indent=4)
        return results
    
def notion_para_get():

    database_id = os.getenv("NOTION_DATABASE_ID")
    token = os.getenv("NOTION_TOKEN")
    return database_id, token

def main():
    # 读取环境变量
    db_feed_id, token = notion_para_get()
    # 创建 NotionClient 实例
    notion_client = NotionClient(db_feed_id, token)
    
    # 获取所有选中的订阅源
    sources = notion_client.get_choose_rss_sources()
    
    # 打印结果
    for source in sources:
        print(source["properties"]["Files"]["files"][0]["name"])
        print(source["properties"]["Files"]["files"][0]["file"]["url"])

if __name__ == "__main__":
    main()