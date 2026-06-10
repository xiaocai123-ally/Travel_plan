# 旅游定制专家

基于 LangGraph + LangChain 构建的智能旅游路线定制系统，通过多 Agent 协作完成旅游路线规划、预算分析和网红打卡点推荐。

## 项目架构

```
旅游定制专家/
├── main.py              # 程序入口
├── config.py            # 配置文件（当前为空）
├── model.py             # LLM 模型定义（通义千问 qwen3.7-max）
├── .env                 # 环境变量（API Key）
├── graph/
│   ├── __init__.py
│   ├── state.py         # 状态定义（TravelState 等 TypedDict）
│   ├── node.py          # 图节点逻辑（规划师、预算师、研究员）
│   └── workflow.py      # LangGraph 工作流构建
└── tools/
    ├── __init__.py
    ├── calculator.py     # 数学计算器工具（基于 numexpr）
    ├── Search.py         # Tavily 联网搜索工具
    └── web_search.py     # 网页搜索工具（待开发）
```

## 工作流程

系统采用 LangGraph 状态图驱动的多 Agent 协作流程：

```
用户请求 → [planner 规划师] → [budget 预算师] → 输出结果
```

1. **规划师（planner）**：根据用户输入的目的地和天数，规划旅游路线（Day1/Day2/Day3...），返回 JSON 格式的路线方案。
2. **预算师（budget）**：基于规划路线，调用计算器工具估算旅游预算（酒店、门票等），返回预算数字。

> 研究员（researcher）节点已实现但未接入当前工作流，用于推荐网红美食和打卡点。

## 使用的工具

| 工具 | 说明 |
|------|------|
| `calculator` | 基于 numexpr 的数学计算器，用于预算计算 |
| `tavily_search` | Tavily AI 联网搜索，用于实时查询景点、酒店价格、天气等信息 |

## 状态定义

- **TravelState**：主状态，包含 `user_request`（用户输入）、`path`（路线）、`budget_limit`（预算限制）、`budget_analysis`（预算分析结果）等字段。

## 环境要求

- Python >= 3.10

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置环境变量

在 `.env` 文件中填写你的 API Key：

```env
DASHSCOPE_API_KEY=你的通义千问API_Key
TAVILY_API_KEY=你的Tavily_API_Key
```

- **DASHSCOPE_API_KEY**：用于调用通义千问大模型，在 [阿里云百炼平台](https://dashscope.console.aliyun.com/) 申请。
- **TAVILY_API_KEY**：用于联网搜索工具，在 [Tavily](https://tavily.com/) 申请。

### 3. 运行

```bash
python main.py
```

默认示例请求为：`"我想去北京玩3天"`

## 技术栈

- **LangGraph**：状态图工作流引擎
- **LangChain**：LLM 应用开发框架
- **通义千问（qwen3.7-max）**：大语言模型
- **Tavily**：AI 联网搜索 API
- **numexpr**：高性能数学表达式计算
