# ===== day34 跟练 extra v3.1(实现由你本人盲写于本注释下方) =====
# 文件:extra_summarizer.py | 位置:学习产物\第05周\day34\extra\ | ≤150 行 | 禁:明文 key;Schema 校验(第13周【超前】)
#
# 【题目·逐字抄自教程「跟练清单」】文本摘要小工具——
#   用 input()(或复用第03周文件读取)获取一段文本,调模型用 JSON Mode 输出 {summary, keywords} 并解析打印。
#   作为 cli_assistant 结构化模式的独立精简版,练举一反三。
#   key 从环境变量读。
#   知识点/讲解指针见周教程 Day34 段(本壳不复述)
# 【越界→隔离目录】长文本分块/摘要压缩(第06周 Memory)→放 day34/beyond/
# 【教材·只读】见周教程 Day34「教材与章节」段(DeepSeek;官方 json 复习)
# 【交检】python 跑通、每步 print;extra 命名并置于 extra\ 目录
# ================= 以下开始盲写(壳不得改动下方实现行) =================
from message_history import MessageHistory
from my_chat import MyChat
import json
from typing import cast
from openai.types.chat  import ChatCompletion


class SummaryChat:
    '''
        初始化记忆和chat
        初始化定义json mode 格式
        def 模型调用过程，封装格式化输入
    '''

    def __init__(self, msgs=None, format_json=None) -> None:
        default_json = {
            "items": [{
                "summary": "总结用户内容，不超过20个字",
                "keywords": "总结内容关键词，以、分隔"
            }]
        }
        self.format_json = format_json if format_json is not None else default_json
        self.chat = MyChat()
        self.history = MessageHistory(messages=msgs)

    def format_input_msg(self, msg):
        '''将输入格式话为 json mode 模式'''
        result = f'''
            请总结下方```包括的内容,然后以json格式输出：
            格式：{json.dumps(self.format_json)}
            内容：```{msg}```
        '''
        return result

    def ask_create(self, msg):
        '''
        调用ai,使用json Mode 输出
        提示词由输入关注
        '''
        self.history.add_user(self.format_input_msg(msg))
        res, err = self.chat.ask_create(
            msgs=self.history.get(), 
            response_type='json_object'
            )
        if err:
            self.history.del_last()
            return None, err
        else:
            res = cast(ChatCompletion, res) 
            content = res.choices[0].message.content or ''
            self.history.add_assistant(content,res.usage)
            return content, None

    @staticmethod
    def parse_json(s):
        '''解析json字符串'''
        try:
            return json.loads(s)
        except json.JSONDecodeError as err:
            print(f'解析错误：{err}:\n{s}')
            return {}

def user_input():
    """
    获取用户输入，校验合法性，去除空格
    不能少于30个字
    """
    min_len =30
    ipt = input(f'请输入要总结的内容，不少于{min_len}字')
    while len(ipt.strip())<=min_len:
        print(f'内容不能少于{min_len}个字')
        ipt = input(f'请输入要总结的内容，不少于{min_len}字')
    return ipt.strip()
            
def main():
    '''组织逻辑，调用'''
    sys_msg=[{"role":"system","content":"你是一个专业的内容分析师，善于总结归纳内容，提取关键词"}]
    my_chat = SummaryChat(sys_msg)
    user_msg=user_input()
    res,err = my_chat.ask_create(user_msg)
    if err:
        print(err)
    else:
        res_json = my_chat.parse_json(res)
        print(res_json)
        for r in res_json.get('items',[]):
            print(f'总结：{r['summary']} \n 关键词：{r['keywords']}')


if __name__ =='__main__':
    main()