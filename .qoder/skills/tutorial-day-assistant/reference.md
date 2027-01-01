# 参考资料:规则、闭包表、映射与模板

## 一、教程生成 15 条规则(种子文档)
1. 目标导向:每模块必须回答"对拿 AI Agent/AI应用 offer 有什么直接作用",无关内容不排期。
2. 颗粒度:精确到天;时间分配按主计划执行规范(每日7h:技术5h+英语0.5h+输出1h+复盘0.5h;各 day 教程内再细分学习/练习/笔记)。
3. 教材要求:优先免费中文(廖雪峰、B站优质系统课、官方中文文档、菜鸟教程),给具体可访问 URL;英文只作翻译后补充。
4. 优势利用:利用 9 年 JS/TS 做"语法映射式"教学(讲差异而非讲基础),已掌握概念加速跳过。
5. 评测机制:每周日设检测点,给限时任务+明确通过标准+未通过补救方案。
6. 项目驱动:产出 ≥3 个可写简历的开源项目(商品知识库导购问答、营销活动配置Copilot、电商素材优化微工具)。
7. 求职同步:第5周末启动投递准备(简历/GitHub Profile/博客/面试题库)。
8. 现实校准:时间/薪资基于杭州真实权威数据,过于乐观须标注并给保守版。
9. 知识点闭包:产物只能用当日及以前已学知识点;附知识点清单;超前须标【超前】+最小片段;Day22 前禁第三方库。教程可为达到真实可用而增补必要知识点(见规则12软上限),但增补项须当日首教当日即用,不得未教先用;Day22 前禁三方库这一条不随含金量放松。
10. 三方对齐:每日输出含 4 列核对表(学习内容|教材章节|当日产物|所用知识点),四列互相覆盖。
11. 连续性:生成新周前读取上周实际产物与检测结果,开头给"与主计划差异说明"。
12. 难度上限(2026-11-12 修订):"工作日单产物 ≤120 行、周六项目日 ≤150 行、周日/检测 ≤180 行"为**硬护栏**(不可破);"当日首教新知识点 ≤5"降为**软上限(适量即可)**,它控的是当日陌生语法/概念的认知负荷,不是复杂度上限。当任务为达到真实可用确需更多知识点时,教程**可增补必要知识点**突破 5,但须同时满足:(i)当日首教当日即用于产物(闭包自洽,不产生未教先用);(ii)单产物仍守 ≤120/≤150/≤180 行(按工作日/项目日/周日取对应上限);(iii)突破 5 时在教程「本日新增」栏逐条列出并标"实战必需"。保持可判定性靠(i)(ii)(iii)三条硬约束,不以"适量"为模糊豁免。
13. 产物命名:固定产物文件名列死;跟练统一 extra_*.py 放 extra\ 子目录,不混放。
14. 笔记质量:index.md 代码块纯 Python 可运行,禁混 JS 语法(如 // 注释);覆盖当日全部学习内容。
15. 单一事实源:主计划为唯一事实源,周文件调整须回写并在头部记录变更点。

## 二、知识点首次教学日程表(闭包判定权威)
- 第01周(day1-7):print/input、f-string、基础类型(int/float/str/bool/None)、if/elif/else、for/while/range/enumerate/break/continue、字符串切片与方法、list/tuple/dict/set、random.randint、datetime.date、推导式、切片进阶、生成器表达式。
- 第02周(day8-14):def/docstring、参数全体系、lambda、map/filter、模块与包、import;闭包、nonlocal、装饰器概念。
- 第03周(day15-21):OOP(class/继承/多态/魔术方法)、文件读写(with/open)、异常 try/except 全体系、isinstance/type(day15 首教,正式教材锚点见第七节 10.4 获取对象信息)。【访问限制(私有属性 `__xxx` / name mangling,廖雪峰10.2)不属任何周的首教项,全程为【超前】识别项;day15 为越界高发日(10.1 下一页即 10.2),day17 随 @property 出现;与 day18/20/21 文件持久化有已知冲突(私有属性 name mangling 使序列化出现 `_类名__属性` 丑键或读回时属性名对不上),故 day15/day20 产物均用实例公开属性】
- 第04周(day22-28):venv/pip/requirements.txt、requests(Day22 第三方库解禁点)、正则 re、类型提示 typing、asyncio(含 gather,v1.6/2026-11-07 起正式教;create_task/Task 对象调度仍超前)。
- 第05周(day29-35):大模型 SDK、环境变量读 key、Chat API、Prompt 工程、结构化输出 JSON Mode(key 零硬编码)。
- 第06周(day36-42):流式 Streaming、Function Calling。
- 第07周(day43-49):LangChain、LCEL、向量数据库、RAG 全链路、Dify/Coze 入门;内置聚合 sum(2026-12-28 曾登记"day44 增补";2026-12-30 day44 复验订正:day25 typed_stats.py 求平均/day27/day36/message_history 早已使用,属往期已学旧点,验收不得按当日新知要求自检②回填;教程"day44 增补"字面留周日对账批量订正)。
- 第08周(day50-56):引用标注、重排 rerank、RAG 评测方法。
- 第09周(day57-63):Agent、Tool、Memory、LangGraph 入门、MCP(认知)。
- 第10周(day64-70):TS SSE、流式渲染、打字机效果(前端线开始)。
- 第11周(day71-77):Vercel AI SDK/LangChain.js、工具调用可视化。
- 第12周(day78-84):Agent 交互模式、React 流式对话组件。
- 第13周(day85-91):FastAPI、Docker、docker-compose。
- 第14周(day92-98):云端部署(服务器/域名/HTTPS/备案)。
- 第15-17周(day99-119):旗舰作品集、差异化项目、博客、简历、求职冲刺。
- 阶段闸门日:day28 / day42 / day63 / day84 / day98。

## 三、dayX → 周/文件夹映射
- 第 NN 周 = ceil(X / 7);周日(day7/14/21/28...)为检测日。
- 周01=day1-7,周02=day8-14,周03=day15-21,周04=day22-28,周05=day29-35,周06=day36-42,周07=day43-49,周08=day50-56,周09=day57-63,周10=day64-70,周11=day71-77,周12=day78-84,周13=day85-91,周14=day92-98,周15=day99-105,周16=day106-112,周17=day113-119。

## 四、4 维度评分标准(功能3 用)
| 维度 | 5分 | 3分 | 1分 |
|---|---|---|---|
| 功能完整性 | 满足全部要求且有边界处理,并体现真实度(非理想输入处理/错误恢复/边界空值/可配置不硬编码/多步组合,至少一项) | 满足主要要求,漏个别点 | 核心功能缺失/跑不通 |
| 闭包合规 | 仅用当日及以前知识点,无违规 | 有轻微超前但已标【超前】 | 用了未教知识点或Day22前用第三方库 |
| 行数与命名 | 行数达标、命名与extra分离全对 | 略超行数或命名小瑕疵 | 严重超行数/命名混乱/extra混放 |
| 代码质量 | 可读性好、print清晰、命名规范 | 基本可读,输出欠清晰 | 难读、无输出、无边界处理 |
结论口径:四维均≥4 且功能完整=通过;有 3 分项=部分通过;有 1 分项或功能跑不通=未通过。

## 五、输出模板

### 检测报告模板(功能1)
```
# dayX 教程检测报告
## 一、定位
- 文件:<路径>;所属:第NN周(<主题>);当日时长:<5h/7h>
## 二、合理性校验
| 检查项 | 结论 | 说明/问题 |
|---|---|---|
| 九段骨架完整性 | 通过/问题 | ... |
| 闭包合规 | ... | ... |
| 教-用链条(产出要求是否当日有出处) | ... | ... |
| 难度上限(行数/新知识点) | ... | ... |
| 第三方库(Day22前) | ... | ... |
| 交检口径(两行自检)是否写明 | ... | ... |
| 知识点-教材锚点矩阵 | ... | 见第三节附表 |
| 时间分配匹配(行数总和=当日时长) | ... | ... |
| JS→Python对照 | ... | ... |
| index.md纯Python要求 | ... | ... |
## 三、教材链接核验
| URL | 状态 | 判定 | 建议 |
|---|---|---|---|
| ... | 200/404/412... | 可访问/失效/需人工确认 | 保留/替换为... |
### 三·补 知识点-教材锚点矩阵(逐条学习知识点)
| 知识点 | 出现在学习内容 | 讲解有示例 | 产出要求使用 | 教材是否真讲该点(锚点URL) | 结论 |
|---|---|---|---|---|---|
| ... | 是/否 | 是/否 | 是/否 | 是(URL)/否(无任一链接讲到) | 通过/问题 |
### 三·补2 教程侧反模式自查表(逐条过 reference.md 第九节)
| # | 反模式 | 结论 | 定位/订正 |
|---|---|---|---|
| 1 | 三无项 | 通过/问题 | ... |
| 2 | 矛盾信号 | ... | ... |
| 3 | 相邻页越界 | ... | ... |
| 4 | 锚点不覆盖 | ... | ... |
| 5 | 抽象范围词不可判定 | ... | ... |
| 6 | 冗余重复(阅读长度) | ... | ... |
| 7 | 判罚错配 | ... | ... |
| 8 | 产物壳缺栏 | ... | ... |
| 9 | 题面双源 | ... | ... |
## 四、总体结论与修正建议
- 结论:合格/需修正
- 修正项:1. ... 2. ...
- 若已改写周教程文件:须在周文件头部「变更记录」追加订正条目(单一事实源)
```

### 产物注释壳模板(功能2)
> 功能2 不再生成 `.md`,而是直接创建对应 `.py` 文件,内容仅为下述以 `#` 开头的需求注释;零可执行代码、零签名骨架、零伪代码、零思路。学习者在注释下方盲写。
```
# ===== dayX 产物任务说明 v3.1(实现由你本人盲写于本注释下方) =====
# 文件:<名>.py | 位置:dayN\ | ≤<工作日120/项目·周日150~180> 行 | 禁:第三方库(Day22前)、未学知识点(如 try/except)
#
# 【题目·对齐教程】<把周教程 DayX「当日产出/跟练清单」的题面原文逐字照抄进本行(学习者就地可读、免翻页)>
#   单一事实源(2026-10-25):题目=逐字照抄教程题面(一字不改、不扩写,照抄天然与教程一致);知识点/教材/参考页才用指针(见教程对应段、不重列);day20 教训=壳改写·扩写教程题面致两处对不上
# 【越界→隔离目录】<预列本日高发项:知识点名(出处)> 分号并列;仅作 heads-up,要试请放 dayN/beyond/ 目录(不写进交检产物)
#   口径(2026-10-20 简化):放对 `dayN/beyond/` 目录即留痕,学习者不需誊出处/归属/影响;归属由助教对账时按闭包表自行补全
# 【教材·只读】精读页见周教程 DayX「教材与章节」段(不在此重列,以教程为唯一出处)
#   ⚠ <精读章>下一页即 <章名>(dayXX 项),勿顺翻;越界项放 dayN/beyond/
# 【交检】跑通无报错、每步 print;index.md 末两行自检(①我说不出出处的知识点,没有写"无";②学了但没落进任何行为的知识点;2026-10-24 起不再誊写行为-知识点表,行为对账由助教读产物完成)
# 【加分可选】<一行分号列点,不展开>
# 【复验待修】仅验收后由助教追加,≤8 行:P0 必修 / P1 P2 可缓;每条一行,按方法名定位(不写行号,免偏移)
# ================= 以下开始盲写(壳不得改动下方实现行) =================
```
闭包与教材边界信息**不得缺失**:题目逐字抄教程题面原文(就地可读、免翻页);知识点/教材改为指针——引用周教程对应段、v3.1 不再逐条重列【可用知识点】/URL;越界与禁区由抬头「禁:…」行 + 【越界→隔离目录】栏承载。
跟练同理生成 extra\extra_<name>.py:把周教程「跟练清单」的题面原文逐字抄进壳(不另写、不扩写一套要求),知识点/教材用指针。

**注释壳长度上限(2026-10-10 v1.3 反冗余红线;2026-10-25 v3.1 收紧)**:单文件注释壳 **≤15 行**(含复验标注);每栏 1–2 行,一行一信息点,**禁成段散文与多级子弹**;加分项与越界项用分号并列成单行。**题目逐字抄教程题面原文(可就地读、免翻页),知识点/教材用指针不重列;任何栏都不得改写或扩写教程没有的要求**(照抄=两处天然一致;改写/扩写即触发第九节第9条"题面双源")。**壳的注释行数永远不得超过学习者已有实现行数**;超限即按第九节第6条压缩。栏目标签为 v3.1 统一口径,生成新日壳照同一顺序输出,便于跨日对账。
硬性自查(写入前逐条过):①零可执行代码/零签名骨架/零伪代码/零思路;②闭包三态与教材边界信息不得缺失——缺失即等于把越界风险转嫁给学习者(day15 教训);③越界栏不得给出用法示例,只列名称与出处;**口径改为“放 dayN/beyond/ 隔离目录即留痕”,不得要求学习者现场誊「出处|归属|影响」四栏(转嫁教程索引账,属判罚错配);三无项(f-string 内三目、`if __name__=='__main__'`)既不要求留痕也不要求隔离,直接用**;④**整壳 ≤15 行且不得长于学习者实现行数**(day15 曾出现 61 行壳包 48 行代码的倒挂,day20 起收紧);⑤若该日含闭卷一问/思考题,必须把**问题原文**抄进壳(单行+出处指针),不得只写“见教程”;⑥**题目是否逐字抄自教程题面(未改写/未扩写),知识点/教材是否用指针未重列**(day20 因壳改写教程题面定为红线,见第九节第9条)。

### 验收报告模板(功能3)
```
# dayX 产物验收报告
## 一、运行结果
- python <名>.py:<跑通/报错摘要(不改代码)>
## 二、4维度评分
| 维度 | 分数(1-5) | 说明 |
|---|---|---|
| 功能完整性 | | |
| 闭包合规 | | |
| 行数与命名 | | |
| 代码质量 | | |
## 三、结论
- 通过/部分通过/未通过
## 四、改进建议(指出问题与方向,不给修复代码)
1. ...
## 五、学习指导(薄弱点→教材/视频)
- ...
## 六、次日预告
- ...
```

## 六、已核验教材视频/文档锚点(供功能1比对)
- Python系统课(A级):黑马程序员 Python 零基础全套 https://www.bilibili.com/video/BV1qW4y1a7fU
- 大模型API官方文档(A级):DeepSeek https://api-docs.deepseek.com/zh-cn/ (2026-11-15 实测:首次调用页覆盖 base_url/api_key/OpenAI SDK/os.environ.get/messages/choices[0].message.content;usage/total_tokens 在 Chat API 参考页 https://api-docs.deepseek.com/zh-cn/api/create-chat-completion ;模型名 deepseek-flash/deepseek-v4-pro,旧名 deepseek-chat/deepseek-reasoner 2026-07-24 停用见官方更新日志 /zh-cn/updates;platform 旧域 429 反爬·疑似存活;多轮对话专页 day31 核心锚点,2026-11-18 抓正文核验真讲无状态+历史拼接+assistant 回传 https://api-docs.deepseek.com/zh-cn/guides/multi_round_chat ;temperature 现实口径:deepseek-flash 思考模式不生效/非思考恒 1.0 被忽略,温度实验用百炼端点;第06周锚点 2026-11-29 实测:无流式专页(sitemap 证实),流式真出处=Chat API 参考页 200(Streaming)段 https://api-docs.deepseek.com/zh-cn/api/create-chat-completion (chunk/delta.content/finish_reason/data:[DONE] 完整SSE示例);FC 专页 https://api-docs.deepseek.com/zh-cn/guides/tool_calls (声明→识别→assistant 消息入列→role=tool+tool_call_id→二次请求完整闭环;示例未演示 json.loads arguments,解析看百炼/智谱页;页内延迟加载/strict 模式/Responses API 属超前勿顺翻)) ;智谱GLM https://docs.bigmodel.cn/cn/guide/develop/http/introduction (HTTP介绍页只有 curl stream:true 示例、不讲 delta 消费、无工具内容;第06周真专页经 llms.txt 目录实测:流式消息 https://docs.bigmodel.cn/cn/guide/capabilities/streaming.md (stream=True/delta/finish_reason/[DONE]/print(end,flush) 全覆盖,Python 示例用 zai-sdk 机制同构)、工具调用 https://docs.bigmodel.cn/cn/guide/capabilities/function-calling.md (json.loads/tool_call_id/3工具多工具+未知函数兜底)、工具流式输出 https://docs.bigmodel.cn/cn/guide/capabilities/stream-tool.md ,2026-11-29 抓正文核验) ;阿里云百炼(OpenAI兼容-Chat,第05周起主用,2026-11-12 实测覆盖 Chat 参数) https://help.aliyun.com/zh/model-studio/qwen-api-via-openai-chat-completions ;百炼多轮对话专页(day31 核心锚点,2026-11-18 核验真讲工作原理+逐轮 append+system 人设/while+input 示例;页内上下文管理策略/Responses API 属第06周勿顺翻;max_tokens 官方标即将废弃→max_completion_tokens) https://help.aliyun.com/document_detail/2866125.html ;阿里云百炼 Function Calling(第06周用) https://help.aliyun.com/zh/model-studio/qwen-function-calling (2026-11-29 抓正文核验:真讲 tools schema/required/json.loads arguments/role=tool+tool_call_id/二次请求总结/"流式输出"节(FC+stream);页内"并行工具调用/强制工具调用"两节=第06周超前项勿顺翻;多工具示例为同一工具调两次,Day40 多工具 schema 锚点补智谱 FC 专页)
- 第06周 FC 锚点复测(2026-12-16 day39 检测,三页均 200 且逐条 grep 覆盖性复核):百炼 qwen-function-calling 页仍真讲 json.loads 解析 arguments / role="tool"+tool_call_id 回填 / 二次请求总结 / 并行工具调用节(超前) / 强制工具调用(超前) / 流式输出节(day41 锚点仍有效),并新增「调用 GLM 系列模型的 Function Calling 需 extra_body={"tool_stream": True},否则模型不会返回 tool_calls」说明(该点智谱 FC 页未讲);智谱 capabilities/function-calling.md 真讲 json.loads / tool_call_id / 未知函数兜底 / 多工具遍历,页内含 tool_choice(默认且仅支持 auto)与「实践建议」节(参数设计/错误处理/输入验证/权限控制,与 Day40 参数校验重叠)需勿顺翻;DeepSeek guides/tool_calls 页基础闭环仍在(非思考模式样例:messages.append(assistant 消息) + role=tool 带 tool_call_id + 二次请求,未演示 json.loads),页面已扩编延迟加载工具 / Anthropic API / Responses API / 在对话中间插入工具调用 / strict 模式——其中「在对话中间插入工具调用」节末的 Chat Completion API 配对规则(带 tool_calls 的 assistant 消息后必须紧跟 tool_call_id 匹配的 tool 消息,API 校验配对并拒绝重复 ID)是回填顺序的权威出处;三页均无 `func(**args)` 同形示例(** 解包语法出处仍为周02 参数全体系,属抽象范围词,不得据此判学习者违规)。
- 第07周 RAG/LangChain 锚点复测(2026-12-24 day43-49 检测,均抓正文/目录核验):①python.langchain.com 已 301→docs.langchain.com(Agent 中心,首页 create_agent),Python 侧实测无 LCEL/PromptTemplate/OutputParser 独立教程页;真章节页=chat/deepseek.md(langchain-deepseek 的 ChatDeepSeek+DEEPSEEK_API_KEY;⚠页内模型名仍写旧名 deepseek-chat,以 deepseek-flash 为准)、chat/qwen.md(langchain-qwq 的 ChatQwen+DASHSCOPE_API_KEY)、langchain/models.md、integrations/splitters/index.md(RecursiveCharacterTextSplitter/chunk_size/chunk_overlap)、langchain/chunking.md、langchain/knowledge-base.md(建文档→嵌入→向量库→索引→查询→retrievers;页内 retrieval-optimization 属第08周)、integrations/retrievers/index.md、integrations/vectorstores/index.md;②智谱官方「LangChain 集成」页 https://docs.bigmodel.cn/cn/guide/develop/langchain/introduction 真讲 ChatOpenAI+openai_api_base+os.getenv("ZAI_API_KEY")+ChatPromptTemplate+prompt|llm+invoke(示例 import 为旧路径 langchain.prompts/ConversationBufferMemory,以 langchain_core 为准;页内 高级功能 Agent/对话记忆属第09周);百炼 qwen-function-calling 页不讲 LangChain 也不讲 embedding;③百炼「向量化」页 https://help.aliyun.com/zh/model-studio/embedding 真讲 embedding 调用+DASHSCOPE_API_KEY;④Chroma 真章节=docs.trychroma.com/docs/overview/getting-started(Client/create_collection/add/query(query_texts,n_results)/distances;不含 count)、docs/collections/manage-collections(count/peek)、reference/python(PersistentClient/EphemeralClient)、reference/python/collection(add/get(include)/count/query);重复 id 口径(2026-12-31 实测):Add Data 页 Behaviors 节称静默忽略、reference 页写 ValueError、源码 errors.py 仍有 DuplicateIDError/IDAlreadyExistsError(均 ChromaError 直系子类非 ValueError 子类),实际行为随版本而异,教学按版本无关观察实验(二次 add 观察+count 验证);默认嵌入函数真锚点=docs/embeddings/embedding-functions(默认 all-MiniLM-L6-v2、本地运行、首次自动下载模型文件);faiss.ai 可作 Faiss 定位认知锚点;⚠首抓可能超时,重试可达;⑤Datawhale llm-cookbook 站点直连 .md 实测可达:C3/2 模型提示解析器(真讲 ChatPromptTemplate.from_template+输出解析器)、C4/2 文档加载、C4/3 文档分割(RecursiveCharacterTextSplitter/CharacterTextSplitter)、C4/4 向量库与词向量(真讲 embeddings+chromadb)、C4/5 检索、C4/6 问答(实测文件名为 Question%20Answering.md,_sidebar 拼写 ANswering 为笔误,直连会 404);示例均为旧版 LangChain/OpenAI 写法;⑥Dify 官方 docs.dify.ai 可达,真页= en/api-reference/guides/get-started.md(API Key、基址 https://api.dify.ai/v1)、guides/chat.md(chat-messages 端点);www.coze.cn 抓取仅得 TRAE 壳标题、docs.coze.cn 根 400,标需人工确认;⑦requests.readthedocs.io/zh-cn/latest 实测 404(周04旧结论回归,已换 en/stable/user/quickstart + 廖雪峰 17.2 requests 页);⑧尚硅谷 atguigu.com/video/346 目录实测覆盖:01-04/12-14/20-26/34/36/80-90/91-95/96-97/98-99,无 Dify/Coze 低代码章节,47-77 Memory/Agent/Tool 属第09周。
- Python 官方中文 pathlib(2026-11-14 实测单页全覆盖 Path.cwd/.parent/mkdir(parents,exist_ok)/write_text;day29 首教锚点、day34 存档复用) https://docs.python.org/zh-cn/3/library/pathlib.html
- Prompt(A级):Datawhale LLM入门教程 https://datawhalechina.github.io/llm-cookbook/ (docsify 前端渲染,抓不到首页正文属正常;旧仓库名 prompt-engineering-for-developers 已重定向到 llm-cookbook,2026-11-19 GitHub API 实测,"两套教程"实为同一项目,旧链不得再单列)。day32 精读四章锚点(目录取自站点 _sidebar.md,正文已抓验):C1/2 提示原则 Guidelines(清晰指令原则一+1.4 少样本+原则二思维链认知,2026-11-19 核验)、C1/3 迭代优化 Iterative("裸vs技巧"对比实验方法论+长度约束不精确口径,2026-11-20 核验)、C1/5 推断 Inferring(情感二分类/单标签约束/信息提取,extra 情感分类锚点,2026-11-20 核验)、C1/8 聊天机器人 Chatbot(system 角色设定+user/assistant 示例对,2026-11-19 核验);GitHub blob 链接前缀 https://github.com/datawhalechina/llm-cookbook/blob/main/docs/ + C1/2.%20提示原则%20Guidelines.md 等四章路径。**阅读通道**:站点直连章节 Markdown(同路径 .md,如 https://datawhalechina.github.io/llm-cookbook/C1/3.%20迭代优化%20Iterative.md ,2026-11-20 实测可达)与 docsify 哈希路由(#/C1/…);GitHub 两域 2026-11-20 曾不可达,核验正文优先走站点直连 .md。⚠ C2 问答系统(输入监督/Prompt 链/评估)属第07周及以后、选修 Prompt 高级技巧(CoT/自洽性)属第09周,C1/5 的 JSON 输出示例属 day33 预告,勿顺翻;示例基于 OpenAI API,跟练需替换为国产端点客户端;_sidebar.md 实测(2026-11-29):全书无流式/FC 章节(C1 Prompt/C2 问答/C3-C4 LangChain),不得作第06周流式/FC 锚点
- LangChain/RAG/Agent(A级):尚硅谷 https://www.atguigu.com/video/346/
- FastAPI(A级):黑马 https://yun.itheima.com/course/1084.html
- Docker(A级):尚硅谷 https://www.atguigu.com/video/307
- TS+AI(A级文档):Vercel AI SDK https://ai-sdk.dev/docs/introduction ;Chrome中文 https://developer.chrome.google.cn/blog/prompt-ui-ai-elements-with-vercel-ai?hl=zh_cn
- 文字主教材:廖雪峰 https://liaoxuefeng.com/books/python/ ;官方中文 https://docs.python.org/zh-cn/3/tutorial/ ;菜鸟 https://www.runoob.com/python3/

## 七、章节级文字教材锚点(2026-10-09 仍访问核验;链接可直达具体小节,不得用书根目录当唯一出处)
- 廖雪峰Python(站点自身目录列出的真实路径,前缀 https://liaoxuefeng.com/books/python/):
  - 7.4 生成器 `advanced/generator/index.html`(2026-11-29 站点侧栏目录推得+抓正文核验:真讲 yield 生成器函数/for 消费/惰性执行流程/StopIteration;下一页 7.5 迭代器 `advanced/iterator/index.html` 不在闭包勿顺翻;书根目录页正文为空,目录可从任一节页侧栏获取)
  - 10.1 类和实例 `oop/class/index.html`;10.2 访问限制 `oop/access/index.html`;10.3 继承和多态 `oop/extend/index.html`
  - **10.4 获取对象信息(type()/isinstance()/dir() 的正式出处)`oop/attr/index.html`**;10.5 实例属性和类属性 `oop/props/index.html`
  - 11.4 定制类(dunder/__str__/__len__ 等) `oop-adv/special-method/index.html`;12.1 错误处理 `error-debug-test/error/index.html`
  - 13.1 文件读写 `io/file/index.html`;15 正则表达式 `reg-exp/index.html`;16.1 datetime `built-in-modules/datetime/index.html`;16.13 venv `built-in-modules/venv/index.html`;17.2 requests `third-party-modules/requests/index.html`;23 异步IO `async-io/index.html`
- Python 官方中文(https://docs.python.org/zh-cn/3/):教程 `tutorial/classes.html`(9.类;isinstance/issubclass 仅在 9.5 继承一句带过,**全页不教 type()**)、`tutorial/inputoutput.html`(7.2 文件)、`tutorial/errors.html`(8 异常);参考 `reference/datamodel.html`(特殊方法);内置函数 `library/functions.html#isinstance`(锚点另有 `#type`、`#issubclass`)
- 菜鸟(基础语法用 python3/ 前缀;**内置函数页实际在 /python/ 目录下**):`python3/python3-class.html`(面向对象;旧写的 `python3-object.html` 已 404)、`python3/python3-file-methods.html`、`python3/python3-errors-execptions.html`(注意 execptions 拼写为官方slug)、`python3/python3-string.html`;`python/python-func-isinstance.html`、`python/python-func-type.html`(两页均含 type与isinstance 区别对比)、`python/python-func-issubclass.html`;`python3/python3-iterator-generator.html`(迭代器与生成器,2026-11-29 实测真讲 yield/next/for/按需生成,Day37 语法速查锚点)
- 失效/不可信记录(不得再引用):`runoob.com/python3/python3-object.html`(404)、`runoob.com/python3/python3-error-exception.html`(404)、`runoob.com/python3/python3-ref-isinstance.html`(404)、`liaoxuefeng.com/books/python/object-oriented-programming/...`(无此路径)
- **第04周锚点覆盖性实测(2026-10-24 联网抓正文 grep)**——"页面能开"≠"讲到该点",以下三项必须锁到官方页:
  - 16.13 venv `built-in-modules/venv/index.html`:✅真讲创建/激活/deactivate;❌**不讲 requirements.txt/pip freeze/install -r**→此四点权威锚点=官方 `tutorial/venv.html`(12.虚拟环境和包,实测含 freeze>requirements 与 install -r)
  - 15 正则 `reg-exp/index.html`:✅真讲 match/split/group()/groups()/compile/贪婪;❌**不教 findall/sub**→此两点以官方 `library/re.html` 为准
  - 23.1 协程 `async-io/coroutine/index.html`:⚠**用 yield 老式协程写法,与现代 async def/await 不同**,不得当 day26 锚点;async def/await/asyncio.run 正式出处=**23.2 使用asyncio `async-io/asyncio/index.html`**(站点自身目录实测路径);23.2 下一页 23.3 使用aiohttp `async-io/aiohttp/index.html`=【超前】勿顺翻。**gather 排期订正(周04 v1.6,2026-11-07 学习者质疑经确认)**:该页并发示例即 asyncio.gather,gather 已转 day26 正式教学(作"顺序vs并发"已计概念的语法载体,概念计数仍≤5);旧"gather 超前、产物禁用"口径已废止,验收时不得再据此判越界
  - 17.2 requests `third-party-modules/requests/index.html`:✅真讲 get/params/status_code/text/json()/headers/post/data=/json=/**timeout**(2026-10-28 day23 检测重测订正:旧注记"timeout 未展开"不实,该页末尾有 `timeout=2.5` 示例);⚠**raise_for_status 与完整异常体系该页未讲**→正式出处=requests 官方英文 quickstart `requests.readthedocs.io/en/stable/user/quickstart/`(实测 200,含 Timeout/ConnectionError/HTTPError/RequestException);**中文 zh-cn readthedocs 路径实测 404**(骨架原列链接已同日回写)→维持搜索词口径
  - typing:廖雪峰**无独立小节**(函数章不讲类型提示;2026-11-05 day25 复核维持,当日站点正文抓取为空体→疑似存活·需人工确认)→主锚点=官方 `library/typing.html`(2026-11-05 实测 200,grep 到 Optional[X]≡X|None、Callable[[int],str]、Union 词条;属参考工具页应"按需检索勿通读");**"运行时不强制"概念锚点=官方教程 `tutorial/controlflow.html` 4.9.8 函数注解**(实测正文真讲"注解存入 __annotations__、对函数其他部分没有影响";注:errors.html/appendix.html 两页实测均无注解内容,勿误引)
- GitHub REST 搜索接口(day28 extra_api_compare 锚点,2026-12-14 实测):接口 https://api.github.com/search/repositories 返回 200 真实 JSON,items[].full_name/stargazers_count/description 均在文(description 可为 null);参数与字段文档 https://docs.github.com/zh/rest/search/search (200,覆盖 GET /search/repositories、q/per_page);无需 key、有限流,异常分支兜底即不崩。另:廖 17.2 requests 页 2026-12-14 复测正文可抓,params/status_code/.json()/timeout 真讲(v1.2 结论维持)。
- 第07周 Day44 文档加载/切分锚点覆盖性实测(2026-12-28,均抓正文/目录核验):①尚硅谷 atguigu.com/video/346 目录核实 80_Txt加载/81_PDF+CSV/82_JSON/83_HTML+Markdown+目录、84_为什么切分/86_Character/87_Recursive/88_Token/89_SemanticChunker(依赖 embedding,Day45)/90_其它——本地 txt/md 加载的真出处仅 80/83 集视频;②splitters 集成页 https://docs.langchain.com/oss/python/integrations/splitters/index.md 真讲 RecursiveCharacterTextSplitter/chunk_size/chunk_overlap/split_text/pip install langchain-text-splitters;同页 token/结构类(Markdown/HTML/JSON/code)子页属进阶勿顺翻;③chunking 页 https://docs.langchain.com/oss/python/langchain/chunking.md 真讲为何切分+大小 chunk 权衡表+overlap 调参+Recursive 默认推荐;页内 LangSmith RAG 评测链接属第08周;④Datawhale C4/2 文档加载页真讲 loader.load() 与 Document.page_content/metadata(§1.2),但**只讲 PyPDFLoader(PDF)/GenericLoader+Whisper(YouTube)/WebBaseLoader(网页),不讲本地 txt/md**;PyPDFLoader/TextLoader 均属已停维护 langchain-community;⑤C4/3 文档分割页真讲两类切分器对比与 chunk_size/chunk_overlap/length_function 等 4 参数(import 为旧路径 langchain.text_splitter);⑥新增 loader 接口概念锚点 https://docs.langchain.com/oss/python/integrations/document_loaders/index.md (200,真讲 BaseLoader/load()/lazy_load();页内明确 TextLoader/JSONLoader/PyPDFLoader 属 langchain-community "should no longer be used"——教学体验可用 TextLoader,产物主路线推荐 open/with)。
- 第07周 Day45 向量库与 embedding 锚点覆盖性实测(2026-12-31,均抓正文/接口核验):①B站接口 api.bilibili.com/x/web-interface/view 复核 BV1ZppNzHEY4 共 100P,P91-95 标题与教程逐字一致;P95「数据的多种检索方法」属检索内容,已移 Day46 教材段(Day46=95-97 集,Day45=91-94 集);②Chroma getting-started 真讲 Client/create_collection/add/query/distances 但不含 count(count 在 manage-collections),页首推 Chroma Cloud/CloudClient 属商业托管勿顺翻;③重复 id 行为官方三处互斥(见第六节④),教学口径=二次 add 观察实测;④embedding-functions 页真讲默认 all-MiniLM-L6-v2/本地运行/首次自动下载模型文件;⑤百炼 embedding 页真讲 DASHSCOPE_API_KEY/OpenAI 兼容与 DashScope 两路/text-embedding 系列维度表(现主推 qwen3.7-text-embedding);⑥faiss.ai/milvus.io 均 200 可作定位认知锚点;Datawhale C4/4 §3.2 相似性搜索与 §4 失败案例属 Day46 勿顺翻。

## 八、教材覆盖度核验法(功能1 核心防漏机制)
> 教训原型:第03周 day15 将 type()/isinstance() 列为首教知识点并写进产物硬要求,但当时三条教材链接(廖雪峰书根目录、官方 9. 类、菜鸟 python3-object.html)**无一真正讲到该点**——“页面能打开”不等于“页面教了这个知识点”。后续两轮又暴露同一家族的信息架构缺陷(三无项/矛盾信号/相邻页越界/冗余重列),汇总为第九节清单。

1. **存在性 ≠ 覆盖性**:逐条学习知识点建“知识点-教材锚点矩阵”,不仅测 HTTP 状态,还必须确认目标页面正文真的含该知识点(靠实际抓取后 grep 关键词验证,如 `isinstance`、`type(`)。
2. **链上推目录定位章节**:书根目录类链接先抓站点自身目录(侧栏/章节索引),从目录列表推导真实小节 URL,而非凭记忆猜路径。
3. **只到章节级**:某知识点无专属章节时,要么(a)指向确实讲它的参考页/内置函数页,要么(b)降为“需英文文档/中文搜索词”条目,并标“需人工确认”。
4. **一链多用要查连带**:修正某 URL 时,全文检索该 URL 是否在其他 day 复用(如一个 404 链同时出现在 day15/16/17),一并订正。
5. **教-用链条双向对查**:「当日产出」要求的每个函数/语法,必须在当日「学习内容」或「讲解」有出处;反之学习内容里列的点若产物全程没用到,归入学习者两行自检的第②行「学了但没落进任何行为」(该对账由助教读产物完成,2026-10-24 起学习者不再誊写行为-知识点表)。**旧 4 列核对表(2026-10-10 废止)与自证表全量誊写(2026-10-24 废止)均不得再要求学习者誊写。**
6. **软上限与锚点优先(2026-11-12 修订)**:"当日首教新知识点 ≤5"为软上限(见种子规则12)。某新点若无真正讲到它的教材锚点时,优先级顺序:①先补齐或替换出可信锚点、再当日增补(允许突破 5,须满足规则12三条件);②锚点确实无着落时,才后移至已有同主题链路的当日或后续日,或降为"需英文文档/中文搜索词·需人工确认"。**不得仅因"已够 5 点"就砍掉任务的真实可用性。**
7. **时间标注(2026-11-12 修订)**:各 day 教程不再强制排逐日小时分解表,保留 day 头"当日时长(工作日/周日/项目日)"标签即可;主计划「七、执行规范」的每日 7h 拆解改为个人投入节奏参考,非逐日教程验收硬项。**验收不得再因"各行求和≠当日时长"或"缺英语0.5h/复盘0.5h行"判教程问题。**
8. **学习者笔记反哺校验**:排查 index.md 是否漏记当日某知识点——漏记只是"出处存疑"的信号,不得直接判为教材未讲到该点(成因见第12条四种,须分辨后定性);笔记出现教程未列概念(如访问限制)时,要给出“归入当日范围/标【超前】”的归属建议。
9. **订正后闭环**:若改写了周教程文本,须在周文件头部「变更记录」追加订正条目(改了什么、为何、核验日期);涉及知识点首教日调整时,同步改本节锚点清单与「二、知识点首次教学日程表」。
10. **相邻页越界审计(2026-10-10 day15 新增)**:教材按书序排列,当日精读章节的**下一页往往是后续日的首教项**(廖雪峰 10.1 类和实例 → 下一页 10.2 访问限制 → 10.3 继承和多态),学习者顺序阅读必越界。每个 day 须给出:精读清单(到小节级)+ 一句相邻页勿顺翻提醒 + 越界口径(2026-10-20 简化:越界内容放 `dayN/beyond/` 隔离目录即留痕,不要求学习者誊「出处|归属|影响」四栏,归属由助教对账补);功能2 生成注释壳时【题目·对齐教程】【越界→隔离目录】【教材·只读(指针)】三栏为必填项(即 v3.1 模板中的闭包与边界信息;题目/知识点/教材指向教程原文、不重列)。**节制原则(2026-10-10 v1.3)**:不读/暂缓项**不得逐日重列成表**——归属信息在周头「本周新增(首教)+【超前】预警」已有单一出处,每日一行指针即可,既缩短阅读也避免两处失同步。
11. **矛盾信号自检**:教程内部对同一知识点不得出现互斥表述。典型原型:某日验收区写「本日无超前内容」,却同时存在「本日不需要私有属性」的范围澄清——前者等于向学习者宣告"你不会碰到越界",使越界不可预期,验收时又按闭包判罚。遇此类组合,改写为"高风险越界日 + 留痕口径",不得只删其一来蒙混。同理:一个知识点若同时"不在首教清单、不在超前预警、只有一句口头排除"= **三无项**,必修订到预警清单并写明归属日(访问限制即此原型)。
12. **出处不明不得直接归因为"JS 类比"(2026-10-10 新增,2026-10-24 适配两行自检)**:两行自检第①行写了某知识点「说不出出处」,或某知识点给不出参考页,只能得出"出处不明"一个结论;成因有四种且须当场分辨——①教材本节未讲到(属教程侧锅,按第九节第4条)②出处在往期笔记或往期产物而非教材(如 datetime 的出处是 day12 的 date_tool.py)③读过但忘了位置(定位能力问题,不是知识问题)④确实从往期语言或外部资料带入。**助教不得把①②③当成④输出**,也不得以"说不出=抄 JS"为据扣分;向学习者提问时问"这个写法的机制是什么、为什么这样才对",不问"在哪学的"(2026-10-24 订正:后者易被读成查户口,"肯定不是凭空造的"——探测"借来的会"要靠机制追问而非出处盘问)。
13. **判"抄教材"前先查教材给了什么(2026-10-10 day15 误判订正)**:已实测——廖雪峰各节的「练习」只给**起点代码 + 测试脚手架**,正文不给答案(10.2 末尾只挂一个参考源码文件链接,10.5 连链接都无)。因此"产物与教材逐字相似"大多相似在**题面脚手架**上,不构成照抄证据,不得据此怀疑掌握度(已作废的说法例:"本件与教材例题高度一致 → 不计入已掌握")。真要评掌握,看**增量部分的智力含量**:增量只有一行时,靶子是"能否说清为什么不能写成另一种形式"(例:类属性自增为何必须经类名、而不能走 self);题目有硬性要求而产物未落实、且同页上方已给过可迁移写法时,靶子是"读过却没迁移"。**重盲写可以要求,但理由必须写具体。**

## 九、教程侧反模式清单(功能1 必查,输出为自查表)
> 本清单把 day15 连续两轮暴露的同类缺陷归为一个家族:**不是学习者错,而是教程信息架构缺陷**。每次检测 dayX 教程时,逐项输出 ✅/⚠️ 与定位,缺项均计为**教程侧问题**(不得转嫁为学习者违规)。

| # | 反模式 | 判定方法 | 订正方向 |
|---|---|---|---|
| 1 | **三无项** | 比对该日每个知识点:是否同时不在「首教清单」、不在「【超前】预警」、只有一句口头排除? | 订正入预警清单并写明正式归属 dayXX |
| 2 | **矛盾信号** | 验收区「本日无超前内容」之类绝对断言,与该日范围排除声明/高发越界项是否共存? | 改为"高风险越界日 + 留痕口径" |
| 3 | **相邻页越界** | 精读章节在站点书序上的下一页是否属后续日首教项?是否已写"勿顺翻"提醒? | 精读清单后补一行相邻页提醒 |
| 4 | **锚点不覆盖** | 教材链接能打开,但页面正文是否真的讲了该点(抓取后 grep 关键词)? | 换为真正讲它的章节/参考页 |
| 5 | **抽象范围词不可判定** | 闭包表是否用了"参数全体系""字符串方法"等未展开的集合词,导致三目/解包/*args 等无法判已学? | 标「归属待确认」并登记欠账,**不得据此判学习者违规** |
| 6 | **冗余重复(阅读长度)** | 同一信息是否在多处重列(如逐日重列后续日章节归属)?产物壳是否成段散文、是否长于学习者的实现行数? | 信息只保留单一出处,其余改一行指针;范围类清单只列当日所需;壳≤15行(v3.1) |
| 7 | **判罚错配** | 是否将"越界本身"当违规扣分?是否因教程侧缺说明而扣分学习者? | 口径固定:越界不扣分、未留痕才扣分;教程缺陷归教程侧 |
| 8 | **产物壳缺栏** | 当日 `.py` 壳是否缺【题目·对齐教程】【越界→隔离目录】【教材·只读(指针)】任一? | 按第五节模板 v3.1 重生成注释区(仅改注释,不得动学习者的实现行) |
| 9 | **题面双源(壳复述/改写教程)** | 壳的题目/知识点/教材是否与周教程「当日产出/跟练清单」措辞不一致,或扩写了教程没列的要求? | 题目逐字抄教程题面(就地可读、免翻页),知识点/教材用指针;均严禁改写/扩写(2026-10-25,day20 教训) |

## 十、每日面试加练(功能4)
> 目的:把“学过”变成“被问得出”。服务求职目标(主计划四:AI应用工程师/AI前端)。不新增额外知识点,只把已有闭包重新包装成面试问法。

**配比与选题原则**:
- 每日 2-3 题:**1 题当日新知 + 1–2 题往期复习**(隔期抽取,做主动回忆/间隔重复,不是重教)。
- 优先抽三类点:①**无 JS 对应、必背差异**(self 显式首参、运算符重载 dunder、`if __name__=='__main__'`、GIL/可变默认参数等);②**易错陷阱**(类属性 vs 实例属性遮蔽/共享、可变默认参数、isinstance vs type 继承下差异);③**一句话能说清的建模题**(多态/继承/封装用你当日产物举例)。
- 题型混合:概念对比/“为什么”文字题 + **阅读说输出/小实现**代码题。

**盲写口径(硬约束,与铁律1同源)**:题面文件 `dayN\面试题.md` 只放问题与作答区,**不预置完整参考答案**(尤其阅读说输出题与代码题),防开卷誊写。学习者答完才取参考 key。“对答案/验收dayN面试题”时逐题给:①得分要点/②常见错答/③参考说法(概念题可给完整参考答案;代码题只给验收判据与思路方向,不逐行代写)。

**闭包红线**:面试考点必须落在已学闭包内(Day22 前不考第三方库;超当日范围的知识点不考)。参考 key 里引用教材时复用第七节已核验锚点,不编造。

**题面模板**:
```
# dayX 面试加练(N题)
> 先闭卷作答写在各题“我的回答”下方,再喊“对答案dayX”取参考要点。代码题禁翻产物/教材。
## Q1(当日新知·概念) <问题>
考点:<这题在探什么>;我的回答:
## Q2(往期复习·易错) <问题或阅读说输出片段>
考点:<>;我的回答:
## Q3(往期复习·建模/代码) <问题>
考点:<>;我的回答:
```
