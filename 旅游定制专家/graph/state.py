from typing import TypedDict, List, Optional


# 总状态
class TravelState(TypedDict):
    # 输入
    user_request: str      # 用户输入
    path: Optional[str]  # 路线
    budget_limit: float       # 预算限制

    # 中间状态
    draft_plan: Optional[dict]  # 规划师的输出
    budget_analysis: Optional[dict]  # 预算师的输出
    research_data: Optional[dict]  # 研究员的输出

    # 输出
    final_plan: str


# 规划师状态
class PlannerState(TypedDict):

    destination: Optional[str]  # 目的地
    days: int  # 天数

    draft_plan: Optional[dict]  # 规划师的输出


# 预算师状态
class BudgetState(TypedDict):

    budget_limit: float  # 预算限制

    budget_analysis: Optional[dict]  # 预算师的输出


# 研究员状态
class ResearcherState(TypedDict):

    research_data: Optional[dict]  # 研究员的输出


# 评审员状态
class CriticState(TypedDict):

    draft_plan: Optional[dict]  # 规划师的输出
    budget_analysis: Optional[dict]  # 预算师的输出
    research_data: Optional[dict]  # 研究员的输出

    critic_feedback: Optional[str]  # 评审的反馈