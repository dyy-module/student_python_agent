# ===== day28 跟练任务说明 v3.1(可选·非闸门评分项;实现由你本人盲写于本注释下方) =====
# 文件:extra_api_compare.py | 位置:day28\extra\ | ≤120 行 | requests 可用(day22 已解禁)
# 【题目·对齐教程】逐字抄自周教程 Day28「跟练清单」原文:
#   extra_api_compare.py:换个角度练 requests 的「JSON 接口」半边(与闸门的「HTML+re」半边互补,不重复 抓取→正则清洗 管道):用 requests.get 带 params 调 GitHub 仓库搜索接口 https://api.github.com/search/repositories(q 自选关键词、per_page=5,必须设 timeout,检查 status_code 为 200 再继续),用 .json() 取 dict,遍历 items 提取每个仓库的 full_name/stargazers_count/description 并 print 对比清单(给提取函数写 typing 标注);用 try/except 兜 Timeout/RequestException,items 为空或字段缺失时 print 友好提示,程序不崩溃。
# 【越界→隔离目录】import json 未首教(.json() 直接给 dict,无需 import);aiohttp/httpx 属【超前】,欲试放 day28/beyond/
# 【教材·只读】接口参数与字段见教程「跟练清单」教材锚点行;requests 复习见 Day23「教材与章节」段(不在此重列)
# 【交检】python extra_api_compare.py 跑通、每步 print;对比清单非空且来自真实抓取;顺带回填 day28 index.md 末两行自检
# ================= 以下开始盲写(勿改动本注释) =================