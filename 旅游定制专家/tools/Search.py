import os
from langchain_core.tools import tool
from tavily import TavilyClient
from dotenv import load_dotenv
load_dotenv()

@tool
def tavily_search(query: str) -> str:
    """
    通用AI联网搜索工具，用于实时信息查询、景点查询、酒店价格、天气、攻略、预算等。
    每次查询必须传入一个自然语言搜索词。
    """
    try:
        client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
        response = client.search(
            query=query,
            search_depth="basic",  # 或 "advanced"
            max_results=3
        )
        # 把结果拼接成字符串给Agent
        result = "\n".join([item["content"] for item in response["results"]])
        return result
    except Exception as e:
        return f"搜索失败：{str(e)}"