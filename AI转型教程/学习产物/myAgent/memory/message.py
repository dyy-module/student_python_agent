class MessageHistory:
    """
    模型历史消息
    init: 初始化 消息列表，可以是空。初始化 usage 记录列表
    add_system: 添加system消息
    add_user: user 回填
    add_assistant:  assistant回填: content,usage,tools_call
    add_tool: tool信息回填
    usage_tokens_sum: 统计总token使用
    del_last_message: 删除末尾消息，默认条数1
    claer_message: 恢复初始化消息
    """

    def __init__(self, int_msgs) -> None:
        pass
