# ===== day41 跟练任务说明 v3.1(实现由你本人盲写于本注释下方) =====
# 文件:extra_log_probe.py | 位置:学习产物\第06周\day41\extra\ | 规模为主产物子集 | 禁:写死 key;发请求、调模型
# 【题目·逐字抄自教程「跟练清单」】离线日志追加探针——
#  硬编码 4 条模拟会话事件(user/tool/assistant,其中一条为空行),不发请求;
#  先以 "w" 模式初始化日志文件,再用 `open(..., "a", encoding="utf-8")` 分两批追加写入同一 txt;
#  回读整份文件并 print 日志总行数、各 role 出现次数(空行不计),再 print 结论说明追加没有覆盖第一批内容。本日边界:不写助手本体、不发请求。
# 【越界→隔离目录】重写助手本体/发请求调模型(Day41 主产物);Assistant 类封装(Day41 主产物)→欲试放 day41/beyond/,放对目录即留痕
# 【教材·只读】open/with 文件读写见周03 Day18-19 已学(廖雪峰 13.1 文件读写);⚠ 只练 r/w/a 与 with,勿顺翻其它
# 【交检】python 跑通无报错;print 日志总行数/各 role 计数/追加不覆盖结论;index.md 末两行自检(①我说不出出处的知识点,没有写"无";②学了但没落进任何行为的知识点)
# 【加分可选】把空行也纳入统计并说明与「空行不计」口径的差别;或打印两批追加后各自的行数变化
# ================= 以下开始盲写(壳不得改动下方实现行) =================
from pathlib import Path
import json

user = {"role": "user", "content": "今天的天气如何"}
assistant = {
    "role": "assistant",
    "content": "",
    "tool_calls": [
        {"id": "231231", "name": "get_weather", "arguments": "{'city':'杭州'}"}
    ],
}
tool = {"role": "tool", "tool_call_id": "231231", "content": "多云，2-18°"}
user_empty = {}

path = Path(__file__).resolve().parent / "log.txt"


def write_log():
    """按要求写入数据"""

    try:
        with path.open("w", encoding="utf-8") as f:
            f.write(json.dumps(user, ensure_ascii=False) + "\n")

        with path.open("a", encoding="utf-8") as f_a:
            f_a.write(json.dumps(assistant, ensure_ascii=False) + "\n")
            f_a.write(json.dumps(tool, ensure_ascii=False) + "\n")

        with path.open("a", encoding="utf-8") as f_b:
            user_empty_str = json.dumps(user_empty, ensure_ascii=False)
            if user_empty_str in ["", "{}"]:
                f_b.write("\n")
            else:
                f_b.write(user_empty_str)
    except Exception as err:
        print(f"err:{err}")


def read_log():
    """读取数据"""
    try:
        history = []
        lines_sum = 0
        with path.open("r", encoding="utf-8") as f:
            for line in f:
                lines_sum += 1
                try:
                    t = json.loads(line)
                    history.append(t)
                except json.JSONDecodeError:
                    pass
        role_sums = {}
        for r in history:
            if isinstance(r, dict) and r.get("role", None) is not None:
                role_sums[r["role"]] = role_sums.get(r["role"], 0) + 1
        print(f"总行数{lines_sum}")
        print(f"role 统计：\n{'\n'.join([f'{r}:{role_sums[r]}' for r in role_sums])}")
        print("结论说明追加没有覆盖第一批内容")
    except Exception as err:
        print(f"err:{err}")


if __name__ == "__main__":
    write_log()
    read_log()
