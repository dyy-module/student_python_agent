# ===== day38 跟练任务说明 v3.1(实现由你本人盲写于本注释下方) =====
# 文件:extra_schema_doctor.py | 位置:学习产物\第06周\day38\extra\ | 规模为主产物子集 | 禁:写死 key;
# 发请求;json.loads 解析 arguments / 执行工具(Day39);多工具注册表分派(Day40)
# 【题目·逐字抄自教程「跟练清单」】写 3 个"看着能跑但会误事"的工具 schema(
# ①description 缺失或含糊
# ②required 漏写必填项
# ③properties 的参数名与 required 不一致或 type 写错),
# 逐个 print「缺陷点 → 模型可能怎么误判 / 接口会怎么报错 → 修正后的 schema」;
# 不发请求、不解析 arguments、不执行工具(本日边界)。
# 【越界→隔离目录】真发请求验证缺陷后果、json.loads 解析 / role=tool 回填 / 二次请求(Day39)、注册表分派(Day40)→欲试放 day38/beyond/,放对目录即留痕
# 【教材·只读】schema 字段口径见周教程 Day38「教材与章节」段(百炼 FC 页 tools schema / required);⚠ 同页 json.loads / 回填 / 二次请求属 Day39,勿顺翻
# 【交检】python 跑通无报错、每个 schema 都 print 出三段(缺陷点 / 后果 / 修正);index.md 末两行自检(①我说不出出处的知识点,没有写"无";②学了但没落进任何行为的知识点)
# 【加分可选】给每个缺陷配一句"模型最可能怎么误判"的具体例子
# ================= 以下开始盲写(壳不得改动下方实现行) =================

from my_chat import MyChat
import json

chat = MyChat()
sys_msg = {"role": "system", "content": "你是一位专业的A股分析师"}


# 缺失①description
stu_score = {
    "type": "function",
    "function": {
        "name": "get_stu_score",
        "parameters": {
            "type": "object",
            "properties": {
                "stu_name": {"type": "string", "description": "学生姓名，例如：李铁蛋"}
            },
            "required": ["stu_name"],
        },
    },
}

stu_score_sure = json.loads(json.dumps(stu_score))
stu_score_sure["function"]["description"] = "查询学生成绩函数，入参 学生名称"

# 缺失 required
user_log = {
    "type": "function",
    "function": {
        "name": "get_user_log",
        "parameters": {
            "type": "object",
            "properties": {
                "user_name": {
                    "type": "string",
                    "description": "用户名称，例如：纯牛奶不放糖",
                },
                "user_id": {"type": "string", "description": "用户id，为数字字符串"},
            },
        },
    },
}

user_log_sure = json.loads(json.dumps(user_log))
user_log_sure["function"]["parameters"]["required"] = ["user_id"]

# type 错误
stock_tool = {
    "type": "function",
    "function": {
        "name": "get_stock_history",
        "description": "获取A股个股历史日线行情，返回最近N条记录和摘要统计",
        "parameters": {
            "properties": {
                "symbol": {"type": "string", "description": "6位股票代码，如 002594"},
                "start_date": {"type": "string", "description": "开始日期 YYYYMMDD"},
                "end_date": {"type": "string", "description": "结束日期 YYYYMMDD"},
                "adjust": {
                    "type": "string",
                    "enum": ["qfq", "hfq", ""],
                    "default": "qfq",
                },
                "max_rows": {
                    "type": "integer",
                    "default": 10,
                    "description": "最多返回行数",
                },
            },
            "required": ["symbol"],
        },
    },
}

stock_tool_sure = json.loads(json.dumps(stock_tool))
stock_tool_sure["function"]["parameters"]["type"] = "object"

# 参数名不一致
sku_price = {
    "type": "function",
    "function": {
        "name": "get_sku_price",
        "parameters": {
            "type": "object",
            "properties": {
                "sku_id": {
                    "type": "string",
                    "description": "商品id",
                },
                "bar_code": {"type": "string", "description": "商品条形码"},
            },
            "required": ["skuId", "barCode"],
        },
    },
}

sku_price_sure = json.loads(json.dumps(sku_price))
sku_price_sure["function"]["parameters"]["required"] = ["sku_id", "bar_code"]


def ask_ai(msg, tool):
    """调度ai,返回结果"""
    current_msg = [sys_msg, {"role": "user", "content": msg}]
    res, err = chat.ask_create(msgs=current_msg, tools=[tool])
    if err:
        return None, err
    assistant_output = res.choices[0].message

    if assistant_output.content is None:
        assistant_output.content = ""
    if assistant_output.tool_calls is None:
        return assistant_output.content, None
    else:
        tools_usage = "\n".join(
            [
                f"id:{r.id},name:{r.function.name},arguments:{r.function.arguments}"
                for r in assistant_output.tool_calls
            ]
        )
        return f"调用工具\n{tools_usage}", None


def show_result(res, err):
    """展示结果"""
    print(err or res or f"未知问题{res}-{err}")


if __name__ == "__main__":
    print("-----缺失①description stu_score----")
    test_1 = ask_ai("李小明的成绩如何", stu_score)
    show_result(test_1[0], test_1[1])
    # id:call_23856e9db1da42bfb4cf6e2a,name:get_stu_score,arguments:{"stu_name": "李小明"}
    print("实际调用看起来成功了，猜测可能会不调用方法")

    print("\n\n-----test_1_sure----")
    test_1_sure = ask_ai("李小明的成绩如何", stu_score_sure)
    show_result(test_1_sure[0], test_1_sure[1])
    # call_4e48349f31f6429e934d4674,name:get_stu_score,arguments:{"stu_name": "李小明"}
    print("实际调用看起来成功了,看起来没有区别")

    print("\n\n-----缺失 required user_log----")
    test_2 = ask_ai("安妮在网站做了哪些操作", user_log)
    show_result(test_2[0], test_2[1])
    # id:call_11ef0d2747f04656957ceb0d,name:get_user_log,arguments:{"user_name": "安妮"}
    print("实际调用看起来成功了，但返回参数会根据判断自动填写，因为没有 required")

    print("\n\n-----user_log_sure----")
    test_2_s = ask_ai("安妮在网站做了哪些操作", user_log_sure)
    # id:call_27d1b889eb48483bb9f4e478,name:get_user_log,arguments:{"user_name": "安妮", "user_id": ""}
    show_result(test_2_s[0], test_2_s[1])
    print("模型并不会报错，必填空着")

    print("\n\n-----# type 错误 stock_tool----")
    test_3 = ask_ai("分析一下比亚迪股票", stock_tool)
    show_result(test_3[0], test_3[1])
    # id:call_7fec536b81cb412d95eb2365,name:get_stock_history,arguments:{"symbol": "002594", "adjust": "qfq", "max_rows": 60}
    print("看起来type不影响结果")

    print("\n\n----- stock_tool_sure----")
    test_3_3 = ask_ai("分析一下比亚迪股票", stock_tool_sure)
    show_result(test_3_3[0], test_3_3[1])
    # id:call_b1a11f62dd47423d80e1c7fd,name:get_stock_history,arguments:{"symbol": "002594", "adjust": "qfq", "max_rows": 30}
    print("正确执行")

    print("\n\n-----# 参数名不一致 sku_price----")
    test_4 = ask_ai("伊利金典纯牛奶多少钱一箱,barcode:1223123", sku_price)
    show_result(test_4[0], test_4[1])
    # id:call_3854eb895631486ebd61fc9a,name:get_sku_price,arguments:{"sku_id": "", "bar_code": "1223123"}
    print("看起来不影响，参数返回正常")

    print("\n\n-----# sku_price_sure ----")
    test_4_4 = ask_ai("伊利金典纯牛奶多少钱一箱,barcode:1223123", sku_price_sure)
    show_result(test_4_4[0], test_4_4[1])
    # id:call_d6775fd356ac4489b7eb67ed,name:get_sku_price,arguments:{"sku_id": "", "bar_code": "1223123"}
    print("正常返回，参数正常")
