# ===== day34 产物任务说明 v3.1(项目日;实现由你本人盲写于本注释下方) =====
# 文件:cli_assistant.py | 位置:学习产物\第05周\day34\ | ≤150 行(项目日,教程口径) | 禁:明文 key;流式/Function Calling(第06周【超前】)
#
# 【题目·逐字抄自教程「当日产出」】命令行问答助手(项目日,≤150行)
#   配置层:从环境变量读 key(零硬编码,缺失优雅退出),创建国产端点客户端;
#   会话层:用 messages 列表维护多轮上下文,首条为 system prompt 设定助手人设,每轮把 user 输入与 assistant 回复 append 回列表
#   交互层:while + input 菜单驱动,支持"普通问答"与"结构化模式"两种输入;输入退出词(q/退出)break
#   结构化模式:让模型用 JSON Mode 把用户给的一段话总结为 {summary, keywords},用 json.loads 解析后打印摘要与关键词列表
#   会话存档:每轮问答结束后,把本轮 user 消息与 assistant 回复用 json.dumps(d, ensure_ascii=False) 转成一行 JSON,
#   以追加模式("a", encoding="utf-8")写入 output/chat_history.jsonl(文件不存在自动新建);
#   output/ 目录用 pathlib.mkdir(parents=True, exist_ok=True) 幂等创建(day29 已学),存档失败只打印提示不中断对话
#   设置 temperature 并注释其作用;全链路 try/except 兜底网络/鉴权/解析异常,单次失败不导致程序崩溃
#   python cli_assistant.py 可交互跑通,演示"多轮问答 + 一次结构化总结 + 会话落盘"完整闭环,
#   每步有 print,跑完确认 output/chat_history.jsonl 逐轮追加(知识点/分层示意见周教程 Day34 各段,指针不重列;讲解段仅示意非产物答案)
# 【越界→隔离目录】流式逐字输出/Function Calling(第06周);异步并发调用(【超前】);Schema 严格校验(第13周)→欲试放 day34/beyond/,放对目录即留痕
# 【教材·只读】精读页见周教程 Day34「教材与章节」段(综合复习,回查各页标注复习日,勿整章重读)
# 【交检】跑通无报错、每步 print;确认 output/chat_history.jsonl 已生成且逐轮追加;index.md 覆盖分层设计思路+末两行自检(①说不出出处的知识点写"无";②学了但没落进任何行为的知识点)
# 【加分可选】把"结构化模式"抽成独立函数复用 day33 写法;或加一个"清空上下文重新开始"的菜单项
# ================= 以下开始盲写(壳不得改动下方实现行) =================
from my_chat import MyChat
from message_history import MessageHistory
from pathlib import Path
import json

class Chat:
    '''
        定义公共存储路径
        初始化 chat 记忆系统 
        定义save_local_msgs,本地存储每轮对话结果
        定义get_local_msgs，读取本地存储并格式化返回
        定义get_local_list, 读取本地存储文件列表，name,path
        定义ask_ai 函数，处理记忆与请求
        定义ask_summary函数， 结构化请求参数 summary, keywords
    '''
    SavePath = Path(__file__).parent/'output'
    
    def __init__(self,init_msgs=None) -> None:
        self.chat = MyChat()
        self.history = MessageHistory(init_msgs)
    
    def save_local_msgs(self, msg_list,file_name='chat_history'):
        '''
            存储对话信息
            初始存储文件名 file_name.jsonl
        '''
        try:
            output_path = type(self).SavePath
            if not output_path.is_dir():
                output_path.mkdir(parents=True,exist_ok=True)
            file_path = output_path / f'{file_name}.jsonl'
            if not isinstance(msg_list,list):
                raise ValueError('保存的消息体必须为list')
            with file_path.open('a',encoding='utf-8') as f:
                for line in msg_list:
                    f.write(json.dumps(line,ensure_ascii=False)+'\n')
        except json.JSONDecodeError as err:
            print('msg 转换失败：',err)
        except IOError as err:
            print('信息存储失败:',err)
        except ValueError as err:
            print(err)
        except Exception as err:
            print('save_local_msgs未知错误:',err)
    
    def get_local_msgs(self,file_name):
        '''根据文件名称，读取文件内容，格式化为msg list'''
        try:
            current = type(self).SavePath / f'{file_name}.jsonl'
            if current.is_file():
                with current.open(encoding='utf-8') as f:
                    return [json.loads(line) for line in f]
            else:
                print('读取文件不存在')
                return []  
        except json.JSONDecodeError as err:
            print('msg 转换失败：',err)
        except IOError as err:
            print('信息存储失败:',err)
        except Exception as err:
            print('save_local_msgs未知错误:',err)
        return []
    
    def get_save_list(self):
        '''读取对话文件列表'''
        output_path = type(self).SavePath
        return [f.stem for f in output_path.glob('*.jsonl')]
    
    def ask_ai(self, msg, response_type='text'):
        '''调用ai,处理记忆，返回结果'''
        user_msg = self.history.add_user(msg)
        msgs = self.history.get()
        res,err = self.chat.ask_create(msgs,response_type=response_type,temperature=0.8) 
        # temperature 采样温度，调节ai模型回答的随机性。0-1 同样问题：越大，创造随机性越高，两次相同问题的回答越不相似
        
        if err:
            print(err)
            self.history.del_last()
            return None
        elif res:
            content = res.choices[0].message.content
            assistant_msg = self.history.add_assistant(content,res.usage)
            self.save_local_msgs([user_msg,assistant_msg])
            return content
            
    def ask_summary(self,msg):
        '''要求ai 返回json 总结 summary keywords'''
        summary_json={
            'items':[
                {
                    "summary":"总结内容信息，不超过50个字",
                    "keywords":"总结内容，提取关键词"
                 }
            ]
        }
        prompt = f'''
        请以json的形式，回答下方```包括的问题：
        问题：```{msg}```
        格式：{json.dumps(summary_json,ensure_ascii=False)}
        '''
        return self.ask_ai(prompt,response_type='json_object')
    
    @staticmethod
    def parse_json_show(d):
        '''解析json结果,并打印'''
        try:
            result = json.loads(d)
            for data in result.get('items',[]):
                if 'summary' in data and 'keywords' in data:
                    print(f'summary:{data['summary']}')
                    print(f'keywords:{data['keywords']}')
                else:
                    print('返回内容有问题',str(data))
        except json.JSONDecodeError as err:
            print('解析失败',err,d)

def user_input(tip):
    '''获取用户输入，过滤空或者空格'''
    ipt = input(tip)
    while len(ipt.strip())<=0:
        print(f'{tip} 不能为空')
        ipt = input(tip)
    return ipt.strip()
        
    
def main():
    '''
        定制菜单：普通问答，总结模式，查询历史
        循环问答，直到按q退出
    '''
    sys_msg=[{'role':'system','content':'你是助手南宫婉，请以对待韩立的态度帮助我'}]
    now_chat = Chat(init_msgs=sys_msg)
    now_chat.save_local_msgs(sys_msg)
    
    while True:
        print('\n'.join(['1.普通问题','2.总结模式','3.查询历史']))
        req = user_input('请输入序号/q,q为退出：')
        
        if req =='q':
            break
        elif req == '1':
            user_msg = user_input('请输入问题：')
            res = now_chat.ask_ai(user_msg)
            if res:
                print(res)
        elif req == '2':
            user_msg = user_input('请输入问题：')
            res = now_chat.ask_summary(user_msg)
            if res:
                now_chat.parse_json_show(res)
            else:
                print('总结失败，请重试')
        elif req =='3':
            history_file_names = now_chat.get_save_list()
            if len(history_file_names)>0:
                print('\n'.join([f'{i+1}:{r}' for i,r in enumerate(history_file_names)]))
                user_msg = user_input('请输入对应的序号')
                if user_msg.isdigit() and  0< int(user_msg) <= len(history_file_names):
                    history_msgs = now_chat.get_local_msgs(history_file_names[int(user_msg)-1])
                    print('\n'.join([f"{'me' if r['role']=='user' else '婉儿'}:{r['content']}" for r in history_msgs if r['role'] !='system']))
                else:
                    print('选择的历史不存在')
            else:
                print('暂无历史记录')
        else:
            print('请输入正确的菜单')
                
if __name__ =='__main__':
    main()