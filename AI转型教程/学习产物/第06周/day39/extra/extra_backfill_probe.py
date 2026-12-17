# ===== day39 跟练任务说明 v3.1(实现由你本人盲写于本注释下方) =====
# 文件:extra_backfill_probe.py | 位置:学习产物\第06周\day39\extra\ | 规模为主产物子集 | 禁:写死 key;发请求
# 多工具注册表分派(Day40)
# 【题目·逐字抄自教程「跟练清单」】离线回填探针——
#  硬编码 3 条"模型 tool_calls 样例"(①参数正常的 ②arguments 是非法 JSON 的 ③arguments 缺必填键的),不发任何请求;
#  逐条完成「解析 arguments(脏样例不得崩溃,print 可读错误)→ 用 `**` 解包调用本地函数(缺参时兜底不崩溃)→
#  构造完整回填 messages(assistant 的 tool_calls 消息 + `role="tool"` 且带对应 tool_call_id 的结果消息)并把 messages 打印出来 →
#  逐条比对 tool 消息的 tool_call_id 与样例的 call.id 是否一致并 print 结论
#  (其中一条故意把 tool_call_id 写成与 call.id 不一致的值,自检必须报出不一致,并对照 DeepSeek 页配对规则说明接口会怎么反应)」
#  (本日边界:不发请求、不做多工具注册表、不把错误串回填给模型)。
# 【越界→隔离目录】真发请求验证后果、多工具注册表分派与参数校验(Day40)、把错误串回填给模型让模型解释(Day40)→欲试放 day39/beyond/,放对目录即留痕
# 【教材·只读】回填结构口径见周教程 Day39「教材与章节」段(DeepSeek 页「在对话中间插入工具调用」节末的 Chat Completion API 配对规则:带 tool_calls 的 assistant 消息后必须紧跟 tool_call_id 匹配的 tool 消息);⚠ 同页其余节属超前勿顺翻
# 【交检】python 跑通无报错、3 条样例都 print 出解析结果、回填 messages 与 tool_call_id 比对结论;index.md 末两行自检(①我说不出出处的知识点,没有写"无";②学了但没落进任何行为的知识点)
# 【加分可选】给脏样例再补一条"arguments 是合法 JSON 但值类型不对"的,看兜底是否仍不崩溃
# 【复验记录】第4轮通过:空 print 已清✓ 正常样例✓ 兜底✓ tool_calls列表✓ id自检✓
# ================= 以下开始盲写(壳不得改动下方实现行) =================

import json


def get_stu_core(name, id):
    return {"core": "100"}


def get_stu_history(name, id):
    return {"get_stu_history": "get_stu_history"}


def get_stu_base_info(name, id):
    return {"name": "name"}


tools = {
    "get_stu_core": get_stu_core,
    "get_stu_history": get_stu_history,
    "get_stu_base_info": get_stu_base_info,
}


def handle_tools_func(name, args):
    """分发工具函数，没有返回None"""
    if name in tools:
        return tools[name](**args)
    else:
        print(f"函数不存在：{name}")
        return None


tool_calls = [
    {
        "id": "call_925e0dcc91a84bee9ebf4804",
        "function": {
            "arguments": '{"name": "李华", "id": "20240101"}',
            "name": "get_stu_core",
        },
        "type": "function",
        "index": 0,
    },
    {
        "id": "call_3213dw421dasda",
        "function": {
            "arguments": "{name: 李华, id: 20240101}",
            "name": "get_stu_history",
        },
        "type": "function",
        "index": 1,
    },
    {
        "id": "call_3213dw421dasdasss",
        "function": {
            "arguments": '{"name": "李华"}',
            "name": "get_stu_base_info",
        },
        "type": "function",
        "index": 1,
    },
]


def parse_args(d):
    """解析字符串json,兜底不合规数据"""
    if isinstance(d, str):
        try:
            result = json.loads(d)
            return result, None
        except json.JSONDecodeError as err:
            return {}, f"数据格式不正确:\n{err}\n{d}"
    else:
        return {}, f"数据：{d} 不是字符串"


def main():
    """主函数，组织数据"""
    msgs = [
        {"role": "user", "content": "这是一条模拟信息"},
        {
            "role": "assistant",
            "content": "",
            "tool_calls": tool_calls,
        },
    ]
    for tool_info in tool_calls:
        t_id = tool_info["id"]
        t_name = tool_info["function"]["name"]
        t_arguments, err = parse_args(tool_info["function"]["arguments"])
        tool_content = ""
        if err:
            print(err)
            tool_content = {"error": err, "retryable": False}
        elif "id" in t_arguments and "name" in t_arguments:
            tool_content = handle_tools_func(t_name, t_arguments)
        else:
            tool_content = {"error": "arguments 参数非法", "retryable": False}
            print("arguments 参数非法")
        msgs.append(
            {
                "role": "tool",
                "tool_call_id": t_id,
                "content": json.dumps(tool_content, ensure_ascii=False),
            }
        )
    msgs[len(msgs) - 1]["tool_call_id"] += "_err"
    print(json.dumps(msgs, ensure_ascii=False))
    tools_id = [r["id"] for r in tool_calls]
    for msg_info in msgs:
        if msg_info["role"] == "tool":
            msg_id = msg_info["tool_call_id"]
            print("id一致" if msg_id in tools_id else "id 不一致")


if __name__ == "__main__":
    main()
