import requests
import json

url = "http://127.0.0.1/v1/chat-messages"
headers = {
    "Authorization": "Bearer app-VpAnp9zevmplFmWr5CRpAqwp",  # 请替换为你的有效API密钥
    "Content-Type": "application/json",
}

def handle_streaming_response(query, user="zl", conversation_id="", inputs={}, response_mode="streaming"):
    """
    处理流式响应，手动传入query进行回答
    :param query: 问题内容
    :param user: 用户名
    :param conversation_id: 会话ID
    :param inputs: 额外输入（dict）
    :param response_mode: 响应模式
    :return: 完整消息内容
    """
    data = {
        "inputs": inputs,
        "query": query,
        "response_mode": response_mode,
        "conversation_id": conversation_id,
        "user": user,
    }

    response = requests.post(url, headers=headers, data=json.dumps(data), stream=True)
    if response.status_code != 200:
        print(f"请求失败，状态码: {response.status_code}")
        print(f"错误信息: {response.text}")
        return None

    print("流式响应内容:")
    full_message = ""

    for line in response.iter_lines():
        if not line:
            continue
        line_str = line.decode("utf-8")
        if line_str.startswith("data: "):
            line_str = line_str[len("data: "):]
        # print(line_str)
        # 尝试解析JSON
        try:
            data_dict = json.loads(line_str)
            # print(data_dict)
            if data_dict.get("event", "") == "message":
                answer_chunk = data_dict.get("answer", "")
                print(answer_chunk, end="", flush=True)
                full_message += answer_chunk
        except:
            # print("无法解析JSON")
            continue
    return full_message


if __name__ == "__main__":
    # user_query = " iPhone 15 Pro 的产品定位是什么？"
    user_query = "各城市用户占比是多少"
    #user_query = "北京的用户数"
    full_message = handle_streaming_response(user_query)