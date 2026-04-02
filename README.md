# TOOL-CALLING-DEMOS

第三周练习项目，核心目标是让模型学会调用工具，并基于工具结果生成最终回答。

## 当前 demo

- weather_agent：天气查询助手
- order_query_agent：订单查询助手
- kb_lookup_agent：知识查询助手

## 目录结构

- app/config.py：环境变量配置
- app/client.py：模型调用封装
- app/tool_registry.py：工具 schema 与工具函数映射
- app/tools/：具体工具实现
- app/agents/：agent 入口
- data/：本地 mock 数据
- notes/：学习笔记

## 安装依赖

```bash
pip install -r requirements.txt

 ## 运行方式

 - 天气助手
 python -m app.agents.weather_agent

 - 订单查询助手
 python -m app.agents.weather_agent

 - 只是查询助手
 python -m app.agents.weather_agent