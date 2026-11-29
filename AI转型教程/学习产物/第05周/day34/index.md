# day34 笔记(学习者本人填写)
## pathlib
文档：https://docs.python.org/zh-cn/3/library/pathlib.html#reading-directories

Path.write_text: 默认w 模式，无法切换a
Path.open(mode='r', buffering=-1, encoding=None, errors=None, newline=None) 可以设置a 追加模式

Path.is_file() 判断文件是否存在
Path.is_dir() 判断文件夹是否存在

## 设计思路
定义一个class Chat 负责处理 ai 记忆读写，文件存档读写
定义一个主函数，负责交互
实现关注点单一分离

还不太完善，名字没有让ai给，现在只能建一个文件。存储的消息有模板信息。打印没有区分json 还是text

## 两行自检
- ① 我说不出出处的知识点:无
- ② 学了但没落进任何行为的知识点:无


