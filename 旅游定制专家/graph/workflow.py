from langgraph.constants import START
from langgraph.graph import StateGraph, END
from graph.node import planner, budget
from graph.state import TravelState


def build_travel_graph():
    # 第一步：创建状态图构建器
    graph_builder = StateGraph(TravelState)  # State为消息类型状态
    # 定义节点
    graph_builder.add_node("planner", planner)
    graph_builder.add_node("budget", budget)
    # 添加图的边（连接关系）：
    graph_builder.add_edge(START, "planner")
    graph_builder.add_edge("planner", "budget")
    graph_builder.add_edge("budget", END)

    graph = graph_builder.compile()
    return graph


