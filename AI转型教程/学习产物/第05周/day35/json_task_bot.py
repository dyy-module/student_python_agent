# ===== day35 周检测任务说明 v3.1(闸门:45 分钟内盲写,不看教材/不看本周产物) =====
# 文件:json_task_bot.py | 位置:学习产物\第05周\day35\ | ≤180 行(周末检测放宽) | 禁:明文 key;流式/Function Calling/Schema 校验(【超前】)
#
# 【题目·逐字抄自教程「周检测」】45 分钟内独立盲写:读 key→调国产大模型→用 Prompt 完成任务→JSON Mode 输出并解析打印
#   1. 从环境变量读取国产大模型 API key(缺失则打印设置提示并优雅退出),零硬编码、不得写明文 key
#   2. 用大模型 SDK 创建客户端,base_url 指向所选国产端点
#   3. 组织 messages:含一条 system(设定角色,如"信息提炼助手")+ 一条 user(给定一段用户评论文本,要求提炼要点)
#   4. 开启 JSON Mode(response_format=json_object),要求模型返回含指定字段的 JSON(如 points 列表 + sentiment 情感标签)
#   5. 用 json.loads 解析返回,try/except 兜住解析失败;遍历打印每个要点与情感标签
#   6. 打印本次调用的 token 消耗(usage)
# 【通过标准】一次跑通无未捕获异常;key 从环境变量;messages 含 system+user;JSON Mode 可被 loads 成功解析;遍历打印要点+情感+token;每步 print;仅用截至 day35 闭包、三方仅大模型 SDK、≤180 行
# 【未通过补救】个别字段/参数拼错→对照 Day30/Day33 讲解订正+次日重盲写(≤45min);messages 组织或 JSON 解析不通→重做 Day31+Day33;严重超时(>90min)→第06周前 2 天补欠账,闸门顺延不取消
# 【越界→隔离目录】流式 Streaming/Function Calling(第06周);异步并发(【超前】);Schema/Pydantic(第13周)→如想试放 day35/beyond/,放对目录即留痕(检测不计分)
# 【交检】python 跑通无报错、每步 print;确认无明文 key;index.md 末两行自检(①说不出出处的知识点写"无";②学了但没落进任何行为的知识点)
# ================= 以下开始限时盲写(壳不得改动下方实现行) =================
from dotenv import load_dotenv
import os
from openai import OpenAI,AuthenticationError,RateLimitError,BadRequestError,InternalServerError,APIConnectionError,OpenAIError
import json

load_dotenv()
DASHSCOPE_API_KEY = os.getenv('DASHSCOPE_API_KEY',None)
BASE_URL ="https://ws-l9ip5sskm8s5scpy.cn-beijing.maas.aliyuncs.com/compatible-mode/v1"

def creat_client():
    '''创建并返回client'''
    if not DASHSCOPE_API_KEY:
        raise SystemExit('DASHSCOPE_API_KEY不存在，请在.env 里添加')
    else:
        return OpenAI(
            api_key=DASHSCOPE_API_KEY,
            base_url=BASE_URL
        )

def ask_create(msgs,response_format_type = None):
    '''处理ai 请求，兜底错误，返回结果'''
    try:
        client =creat_client()
        res = client.chat.completions.create(
            model="qwen3.8-flash",
            messages=msgs,
            response_format= {
                'type':response_format_type or 'text'
            }
        )

        return res,None
    except AuthenticationError:
        return None,'身份校验失败，请检查.env 内的DASHSCOPE_API_KEY'
    except RateLimitError as err:
        return None,f'请求过于频繁：{err}'
    except BadRequestError as err:
        return None,f'请求失败：{err.message}'
    except InternalServerError as err:
        return None,f'服务有问题{err}'
    except APIConnectionError as err:
        return None,f'请检查你的网络'
    except OpenAIError as err:
        return None,f'ai未知错误{err}'
    except Exception as err:
        return None,f'程序未知错误{err}'
    
def parse_json(s):
    '''解析字符串，返回dict'''
    try:
        return json.loads(s)
    except json.JSONDecodeError as err:
        print(f'解析失败：{err}\n{s}')
        return {}


if __name__ =='__main__':
    text_qs='''“医生，‘豆包’说你诊断错了。”一名患者因头部外伤到医院就诊，急诊医生给他做了头部CT，确认没有颅内出血。然而，患者却随手将影像报告喂给“豆包”，“豆包”立即判断可能存在颅内出血，并称“可能是医生诊断错误”。急诊医生反复解释无果，只得请来神经外科医生再次阅片，经过一番讲解，总算消除了患者的疑虑。

　　如今，越来越多的患者到医院看病，都要问问“豆包”等AI(人工智能)通用大模型。据悉，仅“豆包”每天的健康咨询量就超过2000万人次。AI已经成为医患之间的“第三方力量”，并对患者的医疗决策产生实际影响。传统的医患双方诊疗模式，正在变成“患者—医生—AI”三方博弈模式。当AI的答案与医生的结论不一致时，有的患者便会质疑医生，无形中增加了医患沟通成本。

　　AI为什么如此受追捧？一是方便。到医院看病，需要经过挂号、候诊、检查等繁琐流程，费时费力；而AI则不知疲倦，24小时在线，随时回应。二是耐心。医生每天需要看很多患者，出诊时非常忙碌，留给每个患者的时间只有几分钟，来不及详细解释病因及治疗细节；而AI则有问必答，百问不烦，直到患者听懂为止。三是平等。传统看病是“医生问诊、患者倾听”的单向模式，医生占据主导地位，患者被动服从；而AI则开启了“平等对话”模式，患者不仅可以质疑，而且可以无限追问，AI的态度超级友好。

　　当诊室响起AI的“旁白”，真正需要警惕的不是技术本身，而是技术滥用。有病问问AI，本来无可厚非。但是，如果对AI过度依赖，甚至用AI给出的答案“问责”医生，这就偏离了正常轨道。从本质上说，AI只是一个辅助工具，医生才是诊疗的主体。AI只是依靠数据和算法输出答案，诊断风险极高。若患者的描述不准确、不完整，AI很可能得出错误的结论。遇到“超纲”问题时，AI极易产生“幻觉”，用看似合理的推测编织谎言。另外，AI通用大模型往往无法分辨错综复杂的病情，漏诊、误诊的概率极高。而医生凭借丰富的临床经验，通过面对面的“叩触视听”，更容易捕捉到患者忽略的关键信息，并给出最佳诊疗方案。如果患者盲目迷信AI，轻则浪费时间，重则耽误病情，得不偿失。

　　当然，患者合理使用AI辅助问诊，有利于减少医患之间的“信息鸿沟”，也有助于患者了解疾病的基本知识。但是，关键决策必须由医生来拍板，这是一条不可逾越的底线。近年来，相关部门陆续出台规定，明确AI问诊只能作为辅助手段，不能替代医生的专业判断和最终决策。因为AI不会承担任何医疗后果，但医生无法推卸责任。这意味着，无论AI技术如何迭代，诊疗的最终决定权仍须由具备资质的医生掌握。医生的核心价值不仅仅来自医学知识，更来自长期积累的临床经验和决断能力。“豆包”可以成为“健康顾问”，但不能成为“主治医生”。因此，患者在主动拥抱AI的同时，也需要保持适度的边界感和分寸感，不可把生命健康完全交给AI。

　　医学是一门科学，也是一门艺术。无论AI如何聪明，都不可能完全取代医生。医生面对的是活生生的人，而人的生命充满了未知数和不确定性，这恰恰是AI的“致命短板”。AI读遍了人类已经写下的所有答案，但它唯独读不到人类还没有写下的那一行答案。而那一行答案，只能来自坚守在病床旁的医者，他们看见了那份痛，记住了那张脸，然后执着地追问为什么。AI可以识别痛苦信号，却无法共情人间疾苦，无法替代医学人文关怀。AI可以无限升级迭代，但良知、敬畏、责任永远属于人类。'''
    
    sys_msg={'role':'system','content':'你是一个文本总结助手'}
    history =[sys_msg]
    print('------text------')
    history.append({
        'role':'user',
        'content':f'提炼文本要点：{text_qs}'
    })
    res,err = ask_create(history)
    if err:
        print(err)
    else:
        content = res.choices[0].message.content
        history.append({
            'role':'assistant',
            'content':content
        })
        print(content if content.strip()!='' else '模型没有返回信息')
        print(f'total_tokens:{res.usage.total_tokens}')
        print(f'prompt_tokens:{res.usage.prompt_tokens}')
        print(f'completion_tokens:{res.usage.completion_tokens}')
        
    print('------json------')
    history_2 =[sys_msg]
    json_demo={
        "summary":'总结概括全文，50字以内',
        "keywords":['时间','标题','行业']
    }
    history_2.append({
        'role':'user',
        'content':f'''
            以json结构回答下方符号 ```(内容)``` 包括的问题
            问题：{text_qs}
            json结构：{json.dumps(json_demo,ensure_ascii=False)}
        '''
    })
    res,err = ask_create(history_2,response_format_type='json_object')
    if err:
        print(err)
    else:
        content= res.choices[0].message.content
        res_dict = parse_json(content)
        summary = res_dict.get('summary',None)
        keywords = res_dict.get('keywords',None)
        if summary and keywords:
            print(f'summary:{summary}')
            print('要点')
            for k in keywords:
                print(k)
            print(f'total_tokens:{res.usage.total_tokens}')
            print(f'prompt_tokens:{res.usage.prompt_tokens}')
            print(f'completion_tokens:{res.usage.completion_tokens}')
            history_2.append({
               "role":"assistant",
               "content":content
            })
        else:
            print('返回内容有误')