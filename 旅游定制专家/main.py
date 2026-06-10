from graph.workflow import build_travel_graph

app = build_travel_graph()
result = app.invoke({"user_request": "我想去北京玩3天"})
print(result)