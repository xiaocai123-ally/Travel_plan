from langchain_classic.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from graph.state import TravelState
from model import model
from tools.Search import tavily_search
from tools.calculator import calculator

# 工具
tools = [calculator,tavily_search]
# 规划节点
def planner(state: TravelState) -> TravelState:
    print(state["user_request"])
    prompt = ChatPromptTemplate.from_messages([

        ("system", "你是一个旅游线路规划专家，负责从用户请求中规划旅游线路。你只能输出JSON格式，不能输出任何其他文字、解释、标点、符号。只返回JSON。"),
        ("human",  """
        根据文本：{user_request}，根据用户的旅游的目的地、天数规划出旅游路线方案，并规划出旅游的线路，输出内容格式为：Day1:地点，Day2:地点，Day3:地点
        并以json格式返回。
        目的地用字符串表示，天数用整数表示。
        返回格式为{{"path":"字符串"}}的格式
        """)
    ])

    chain = prompt | model | StrOutputParser()
    result = chain.invoke({"user_request": state["user_request"]})
    import json
    parse = json.loads(result)
    new_state = {
        "path": parse["path"],
    }
    return TravelState(**new_state)



# 预算节点
def budget(state: TravelState) -> dict:
    print(state["path"])
    prompt = ChatPromptTemplate.from_messages([
        ("system", "你是旅游预算专家，根据目的地对旅游地点进行预算，预算必须包括酒店，景点门票，只返回数字。"),
        ("user", "目的地：{path}\n请返回旅游预算数字："),
        ("placeholder", "{agent_scratchpad}"),
    ])
    agent = create_tool_calling_agent(model, tools, prompt)
    agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)
    result = agent_executor.invoke({"path": state["path"]})
    print(result)
    budget_value = result["output"]
    try:
        budget_num = int(budget_value)
    except:
        budget_num = 1500  # 默认预算
    return {
        "budget_analysis": budget_num
    }

# 研究员节点
def researcher(state: TravelState) -> dict:
    print(state["path"])
    prompt = ChatPromptTemplate.from_messages([
        ("system", "你是旅游博主，知道旅游地的全部网红美食和网红打卡点，你只能输出JSON格式，不能输出任何其他文字、解释、标点、符号。只返回JSON。"),
        ("user", """根据提供的路线：{path}\n设计一份当地的旅游攻略，输出的内容格式为：{{path:"Day1:地点 打卡点：地点，Day2:地点 打卡点:，Day3:地点 打卡点"}}:\n
         不需要改变原有的path内容比如：Day1:故宫 Day2:八达岭 只在每个Day后面加上打卡点就好"""
                 ),
        ("placeholder", "{agent_scratchpad}"),
    ])
    agent = create_tool_calling_agent(model, tools, prompt)
    agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)
    result = agent_executor.invoke({"path": state["path"]})
    import json
    parse = json.loads(result["output"])
    new_state = {
        "path": parse["path"],
    }
    return TravelState(**new_state)



