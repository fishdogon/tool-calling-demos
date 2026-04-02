from app.client import call_model_with_tools, clean_model_message_content
from app.tool_registry import TOOLS_SCHEMA, TOOL_FUNCTION_MAP
import json

def run_weather_agent():
    print("=== 天气助手（Tool Calling Demo）===")
    user_input = input("请输入你的问题：").strip()

    if not user_input:
        print("输入不能为空。")
        return

    messages = [
        {
            "role": "system",
            "content": "你是一个天气助手。当用户询问天气时，你应该优先调用工具获取信息，再结合工具结果回答。不要编造天气。"
        },
        {
            "role": "user",
            "content": user_input
        }
    ]

    try:
        response = call_model_with_tools(messages, TOOLS_SCHEMA)
        message = response.choices[0].message

        # 看模型是否决定调用工具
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

                # 把模型的工具调用信息加入消息历史
                messages.append(message)

                # 把工具执行结果也加入消息历史
                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": json.dumps(tool_result, ensure_ascii=False)
                })

            # 再次调用模型，让它基于工具结果输出最终答案
            second_response = call_model_with_tools(messages, TOOLS_SCHEMA)
            final_answer = second_response.choices[0].message.content
            final_answer = clean_model_message_content(final_answer)

            print("\n最终回答：")
            print(final_answer)

        else:
            print("\n模型未调用工具，直接回答：")
            print(message.content)

    except Exception as e:
        print(f"\n调用失败：{e}")

if __name__ == "__main__":
    run_weather_agent()