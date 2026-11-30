# day35 笔记(学习者本人填写 · 周检测 + 对账)
## 闸门测试
1.creat_client 配置层，配置模型内容
2.ask_creat 会话层，整理模型消息内容，处理错误信息
3.交互层 由调用的地方处理 __main__

## 知识点补充
### SystemError 在内置异常里表示什么？

SystemError 表示的是解释器内部的错误——即 Python 解释器自身的 C 实现出了问题（比如某个内置函数/扩展模块没有正确设置异常就返回了错误标志）。
它属于 Exception 这个分支：
BaseException
 ├── SystemExit          ← 直接继承 BaseException
 ├── KeyboardInterrupt
 └── Exception
      └── SystemError    ← 属于 Exception 家族
所以它语义上是“解释器坏了，不是你的代码该主动抛的”，日常业务代码里几乎不该主动 raise 它

### 和 SystemExit 被 raise 后的行为差异
|-----|SystemExit|	SystemError|
|-----|-----|-----|
|继承自	| BaseException（绕开 except Exception）|	Exception|
|被 except Exception 捕获？|	否，会穿透	是，会被捕获|
|未捕获时	| 解释器静默退出（不打印 traceback），可带退出码/消息|打印 traceback，进程以非 0 退出|

## 两行自检
- ① 我说不出出处的知识点:无
- ② 学了但没落进任何行为的知识点:无
