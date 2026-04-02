import json
from pathlib import Path

def lookup_faq(query: str) -> dict:
    data_path = Path(__file__).resolve().parents[2] / "data" / "faq.json"

    with open(data_path, "r", encoding="utf-8") as f:
        faq_list = json.load(f)

    query = query.strip()

    # 最简单的匹配策略：看 query 是否包含 faq question 的关键片段
    for item in faq_list:
        if item["question"] in query or query in item["question"]:
            return item

    # 再做一个宽松匹配：只要有部分关键词重合就返回第一条命中的
    for item in faq_list:
        q_words = set(query.replace("？", "").replace("怎么办", "").replace("为什么", ""))
        faq_words = set(item["question"])
        if len(q_words & faq_words) >= 2:
            return item

    return {
        "question": query,
        "answer": "未找到明确匹配的知识条目，建议转人工或进一步补充问题描述。"
    }