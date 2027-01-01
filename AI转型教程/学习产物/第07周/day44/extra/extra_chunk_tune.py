# ===== day44 跟练任务说明 v3.1(实现由你本人盲写于本注释下方) =====
# 文件:extra_chunk_tune.py | 位置:学习产物\第07周\day44\extra\ | 规模为主产物子集 | 禁:embedding/向量化/Chroma(Day45);rerank/评测(第08周)
# 【题目·逐字抄自教程「跟练清单」】对同一段文档分别用 chunk_size=50/100/200(overlap 固定 20)切分,
# 打印三组的片段数与平均片段长度,观察参数对切分粒度的影响。
# 【越界→隔离目录】同主产物:embedding/Chroma(Day45)、SemanticChunker 等进阶切分器(主教材 88-90 集)→欲试放 day44/beyond/,放对目录即留痕
# 【教材·只读】同周教程 Day44「教材与章节」段指针,不重列 URL;⚠ 勿顺翻 Datawhale C4/4-6(Day45-47)
# 【交检】python 跑通无报错;三组各 print 片段数与平均片段长度;平均用内置 sum()(day44 增补·实战必需,见教程跟练清单口径行);index.md 末两行自检(①我说不出出处的知识点,没有写"无";②学了但没落进任何行为的知识点)
# 【加分可选】把调参结论记入 index.md;或加一组 overlap=0 对比相邻片段是否还有重叠
# 【复验待修】(2026-12-31 终检)已销:平均片段长度三组已 print 且与注释观察值一致;余打磨不卡通过:P2 末组 print 标签误写 split_100(应为 split_200);index 自检②无内容写"无"
# ================= 以下开始盲写(壳不得改动下方实现行) =================
from myAgent.utils import MyTextLoader
from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document


def get_ave(d: list[Document]):
    """求切片平均长度"""
    d_len = len(d)
    d_sum = sum([len(r.page_content) for r in d])
    return round(d_sum / d_len, 2)


def split_test(path: Path):
    """读取文件，切割为不同的块进行对比"""
    try:
        text_loader = MyTextLoader(path)
        result_document = text_loader.load()

        split_50 = RecursiveCharacterTextSplitter(
            chunk_size=50, chunk_overlap=20, add_start_index=True
        )
        split_50_chunk = split_50.split_documents(result_document)
        print("split_50:", len(split_50_chunk))
        # 66
        print(f"split_50 平均长度{get_ave(split_50_chunk)}")
        # 33.71

        split_100 = RecursiveCharacterTextSplitter(
            chunk_size=100, chunk_overlap=20, add_start_index=True
        )
        split_100_chunk = split_100.split_documents(result_document)
        print("\n split_100:", len(split_100_chunk))
        # 29
        print(f"split_100 平均长度{get_ave(split_100_chunk)}")
        # 70.59

        split_200 = RecursiveCharacterTextSplitter(
            chunk_size=200, chunk_overlap=20, add_start_index=True
        )
        split_200_chunk = split_200.split_documents(result_document)
        print("\n split_200:", len(split_200_chunk))
        # 14
        print(f"split_200 平均长度{get_ave(split_200_chunk)}")
        # 143.29

    except FileNotFoundError:
        print("文件没有找到")
    except Exception as err:
        print(f"未知错误：{err}")


if __name__ == "__main__":
    file_path = Path(__file__).resolve().parents[1] / "面试题.md"
    print(file_path)
    split_test(file_path)
