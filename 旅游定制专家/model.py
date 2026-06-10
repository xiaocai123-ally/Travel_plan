import os

from langchain_openai import ChatOpenAI

# 获得大语言模型
def get_model():
    return ChatOpenAI(
        model_name="qwen3.7-max",
        api_key=os.getenv("DASHSCOPE_API_KEY"),
        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

model = get_model()