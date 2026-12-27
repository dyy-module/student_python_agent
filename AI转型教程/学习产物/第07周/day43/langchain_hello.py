# ===== day43 产物任务说明 v3.1(实现由你本人盲写于本注释下方) =====
# 文件:langchain_hello.py | 位置:学习产物\第07周\day43\ | ≤120 行 | 禁:写死 key;Agent/Tool/Memory 等第09周内容;旧版 langchain-classic 链
# 【题目·逐字抄自教程「当日产出」】LangChain 最小问答链(≤120行)
#   在 venv 内 pip 安装 langchain 及所选国产模型对应的 langchain 集成包,并把依赖写入 requirements.txt
#   用 LangChain 封装一个国产大模型(通义千问/DeepSeek/GLM 任一,如 ChatDeepSeek/ChatQwen/ChatOpenAI,见「教材与章节」模型封装);api_key 必须用 os.environ 从环境变量读取,零硬编码
#   用 ChatPromptTemplate 定义一个含至少一个变量占位的提示模板
#   用 LCEL 的 `|` 把"提示模板 | 模型 | 输出解析器"串成一条链
#   输入:一个主题字符串;输出:模型对该主题的一句话解释,print 出来
#   必须覆盖行为:模板变量被正确填充、链的 invoke 调用成功、解析器把结果转为字符串、每步有 print(打印所用模型名、模板、最终回答)(所用知识点清单见教程,指针不重列)
# 【越界→隔离目录】Agent/Tool/Memory、多轮记忆链(第09周,主教材 47-77 集);旧版 LLMChain/ConversationBufferMemory(langchain-classic,非首教)→欲试放 day43/beyond/,放对目录即留痕
# 【教材·只读】精读页见周教程 Day43「教材与章节」段(模型封装三选一 / 官方 models 页 / Datawhale C3/2);⚠ 勿顺翻:主教材 47-77 集、智谱页「高级功能」「对话记忆管理」、官方站 agents/tools/middleware 均属第09周
# 【交检】跑通无报错、每步 print;index.md 覆盖全部学习内容(代码块纯 Python 可运行,禁混 JS 语法)并写末两行自检(①我说不出出处的知识点,没有写"无";②学了但没落进任何行为的知识点)
# 【加分可选】打印所用模型名/模板/最终回答时用 f-string;或换另一家国产端点比较同一提示的输出差异
# ================= 以下开始盲写(壳不得改动下方实现行) =================
