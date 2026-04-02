from app.client import call_model_with_tools, clean_model_message_content
from app.tool_registry import TOOLS_SCHEMA, TOOL_FUNCTION_MAP
import json

def run_order_query_agent():
    print("=== 订单查询助手（Tool Calling Demo）===")
    user_input = input("请输入你的问题：").strip()

    if not user_input:
        print("输入不能为空。")
        return

    messages = [
        {
            "role": "system",
            "content": (
                "你是一个订单查询助手。"
                "当用户询问订单状态、订单金额、订单所属停车场等信息时，"
                "你应该优先调用工具获取订单数据，再基于工具结果回答。"
                "不要编造订单信息。"
            )
        },
        {
            "role": "user",
            "content": user_input
        }
    ]

    try:
        response = call_model_with_tools(messages, TOOLS_SCHEMA)
        message = response.choices[0].message

        if message.tool_calls:
            print("\n模型决定调用工具。")

            for tool_call in message.tool_calls:
                function_name = tool_call.function.name
                arguments = json.loads(tool_call.function.arguments)

                print(f"工具名：{function_name}")
                print(f"参数：{arguments}")

                tool_function = TOOL_FUNCTION_MAP[function_name]
                tool_result = tool_function(**arguments)

                print(f"工具返回结果：{tool_result}")

                messages.append(message)
                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": json.dumps(tool_result, ensure_ascii=False)
                })

            second_response = call_model_with_tools(messages, TOOLS_SCHEMA)
            final_answer = second_response.choices[0].message.content
            final_answer = clean_model_message_content(final_answer)

            print("\n最终回答：")
            print(final_answer)

        else:
            print("\n模型未调用工具，直接回答：")
            print(clean_model_message_content(message.content))

    except Exception as e:
        print(f"\n调用失败：{e}")

if __name__ == "__main__":
    run_order_query_agent()