# ===== day40 跟练任务说明 v3.1(实现由你本人盲写于本注释下方) =====
# 文件:extra_registry_audit.py | 位置:学习产物\第06周\day40\extra\ | 规模为主产物子集 | 禁:写死 key;发请求、调模型
# 【题目·逐字抄自教程「跟练清单」】离线注册表↔schema 一致性审计——
#  硬编码一套带 3 处不一致的「注册表 + tools 列表」(①注册表有函数但 schema 未声明 ②schema 声明了但注册表无函数
#  ③required 列了函数不接受的参数名),遍历比对并 print「不一致点 → 运行时会发生什么(模型无法调用/分派兜底/解包 TypeError)→ 修正」;
#  不发请求、不调模型(本日边界)。
# 【越界→隔离目录】真发请求验证后果、流式 FC 助手(Day41);并行 tool_calls、tool_choice(超前)→欲试放 day40/beyond/,放对目录即留痕
# 【教材·只读】注册表与 schema 口径见周教程 Day40「教材与章节」段(百炼 function_mapper / 智谱 3 工具示例);⚠ 勿顺翻栏所列边界节不读
# 【交检】python 跑通无报错、3 处不一致都 print 出「不一致点→运行时后果→修正」;index.md 末两行自检(①我说不出出处的知识点,没有写"无";②学了但没落进任何行为的知识点)
# 【加分可选】再补第 4 处不一致(如 schema 的 name 与注册表键大小写不一致),看你的审计是否仍能报出
# 【复验记录】2026-12-22 复验通过:3 处不一致与修正已输出;以目的(熟悉 schema 与缺失结果)验收,按签名泛化检测属超前不要求
# ================= 以下开始盲写(壳不得改动下方实现行) =================


def get_user_into(name):
    """获取用户信息"""
    return {"name": name, "age": 33}


def get_user_score(name):
    """获取成绩"""
    return {"name": name, "score": 88}


def get_user_tip(name):
    """获取成绩"""
    return {"name": name, "tip": "是个好人"}


get_user_into_schema = {
    "type": "function",
    "function": {
        "name": "get_user_into",
        "description": "根据名称 获取用户信息",
        "parameters": {
            "type": "object",
            "properties": {
                "name": {"type": "string", "description": "用户名称"},
            },
            "required": ["name"],
        },
    },
}
get_user_test_schema = {
    "type": "function",
    "function": {
        "name": "get_user_test",
        "description": "根据名称 获取用户test",
        "parameters": {
            "type": "object",
            "properties": {
                "name": {"type": "string", "description": "用户名称"},
            },
            "required": ["name"],
        },
    },
}

get_user_tip_schema = {
    "type": "function",
    "function": {
        "name": "get_user_tip",
        "description": "根据名称 获取用户评价",
        "parameters": {
            "type": "object",
            "properties": {
                "name": {"type": "string", "description": "用户名称"},
            },
            "required": ["name", "id"],
        },
    },
}
# ①注册表有函数但 schema 未声明
REGISTRY = {
    "get_user_into": get_user_into,
    "get_user_score": get_user_score,
    "get_user_tip": get_user_tip,
}
tools = [get_user_into_schema, get_user_test_schema, get_user_tip_schema]


def main():
    """打印对比"""
    tools_function_name = [tool["function"]["name"] for tool in tools]
    for tool_name in tools_function_name:
        if tool_name not in REGISTRY:
            print(f"{tool_name} 方法不在注册表内，运行无法调用")
            print("修正：tools 删除对应 schema")

    for registry_name in REGISTRY:
        if registry_name not in tools_function_name:
            print(f"{registry_name} 未注册schema,永远不会被调用")
            print("修正:tools 添加对应工具")

    for tool in tools:
        tool_name = tool["function"]["name"]
        tool_required = tool["function"]["parameters"]["required"]
        extra_params = [d for d in tool_required if d != "name"]
        if len(extra_params):
            print(f"{tool_name} 和函数不一致")
            print("修正：参数名保持一致")


if __name__ == "__main__":
    main()
