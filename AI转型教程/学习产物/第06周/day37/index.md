# day37 笔记(学习者本人填写)

## 生成器 yield
生成器是python中一种惰性求值的 迭代器。
它不会一次性把结果都算出来，而是每次请求产出下一个值，并在产出后暂停，并保存状态
### 特点
1. 都是一次性的，消费完就不能访问了
2. 节省内存

## 生成器方法
1. send 发送数据并推进
    核心作用：向生成器内部“喂数据”，并让生成器恢复执行，直到遇到下一个 yield
    返回值：返回下一个 yield 表达式的值。如果生成器结束，抛出 StopIteration
    底层机制：send(None) 等价于 next(g)
    注意点：刚创建的生成器，第一次只能send(None)

2. throw(typ, val=None, tb=None)：注入异常并推进
    核心作用：在生成器当前暂停的 yield 处，强行抛出一个异常
    返回值：如果生成器内部捕获了该异常并继续 yield，返回该值；如果没捕获，异常会向外抛出
    底层机制：触发真实的虚拟机异常栈（Traceback），会激活生成器内部的 try...except 和 finally。

3. close()：强制关闭并清理
    核心作用：强制终止生成器，并确保生成器内部的 finally 块被执行（用于释放文件、网络连接、锁等资源）
    返回值：无
    底层机制：close() 在底层等价于 g.throw(GeneratorExit)。它向生成器注入一个特定的关闭信号
    注意点：
    不能吞掉或忽略：生成器内部不能捕获 GeneratorExit 后不退出，也不能在捕获后再次 yield，否则会报 RuntimeError: generator ignored GeneratorExit。
    break 不会自动调用：在 for 循环中用 break 跳出，不会自动触发 close()。如果生成器持有连接（如大模型流式请求），必须手动调用 g.close() 或使用 contextlib.closing

## demo
```python
def triangles():
    """杨辉三角"""
    result = [1]
    try:
        while True:  # while True 无限循环
            d = yield result  # yield 生成器， 计算并返回值
            if d:
                print(d)  # d 为send内容
            result = (
                [1] + [result[i] + result[i + 1] for i in range(len(result) - 1)] + [1]
            )
    except ValueError as err:
        print(err)  # 捕获错误，随后生成器结束


t_gen = triangles()
for t in t_gen:  # for 循环可以触发生成器
    print(t)  # 每次结果 只有在调用的时候才会生成,内存只有生成时的那条数据
    if len(t) > 5:
        break  # 跳出循环，并不会结束生成器
print(next(t_gen))  # 生成器还可以访问
send_result = t_gen.send("发送内容")
print("send_result: ", send_result)  # send_result:  [1, 7, 21, 35, 35, 21, 7, 1]
print(next(t_gen))  # [1, 8, 28, 56, 70, 56, 28, 8, 1]
t_gen.throw(ValueError("报错"))
# 报错 print
# 然后报 StopIteration 的错，程序挂掉。根因：生成器走到函数末尾，生成器结束，抛出StopIteration ，需要自己处理。
# 下方版本不会报错：
# try:
#     t_gen.throw(ValueError("报错"))
# except StopIteration:
#     print("生成器已结束")
print("报错之后：", next(t_gen))
# 不会打印，因为程序挂了。如果不挂还是会抛错StopIteration
t_gen.close()  # 同理

triangles()
```

## 可迭代对象、迭代器、生成器 关系

概念	判定条件	例子
可迭代对象 Iterable	实现了 __iter__()，或实现了 __getitem__()	list、str、dict、tuple、set、文件对象
迭代器 Iterator	实现了 __iter__() 和 __next__()	iter([1,2,3]) 的返回值、生成器、zip、enumerate、map、filter
生成器 Generator	迭代器的一种，用 yield 或生成器表达式创建	你上一题里的 triangles()

关系是：生成器 ⊂ 迭代器 ⊂ 可迭代对象。

```python
from collections.abc import Iterable, Iterator

print(isinstance([1, 2, 3], Iterable))   # True  列表可迭代
print(isinstance([1, 2, 3], Iterator))   # False 列表本身不是迭代器
print(isinstance(iter([1, 2, 3]), Iterator))  # True
print(isinstance((x for x in range(3)), Iterator))  # True 生成器是迭代器

```

### 迭代器协议
迭代器只需要满足两个约定：
1. __iter__()：返回迭代器自身（self），这样迭代器本身也能用在 for 里。
2. __next__()：返回下一个值；没有更多值时抛出 StopIteration。

```python
it = iter([1, 2, 3])
print(it.__next__())  # 1
print(next(it))       # 2   next() 是内置函数，等价于调用 __next__
print(next(it))       # 3
print(next(it))       # 抛出 StopIteration

```
for 循环的本质就是 while + next() + 捕获 StopIteration：

```python
# for x in [1, 2, 3]: print(x)
# 等价于：
it = iter([1, 2, 3])
while True:
    try:
        x = next(it)
    except StopIteration:
        break
    print(x)

```

### 手动实现迭代器

```python
class Triangles:
    def __init__(self):
        self.result = [1]

    def __iter__(self):
        return self          # 协议要求：返回自身

    def __next__(self):
        current = self.result
        self.result = (
            [1] + [current[i] + current[i + 1] for i in range(len(current) - 1)] + [1]
        )
        return current

```
	类迭代器	生成器
状态保存	手动用 self.result 存	yield 自动暂停/恢复，局部变量自动保留
代码量	约 15 行	约 8 行
send / throw / close	没有	内置支持
适合场景	复杂状态、需要额外方法	简单的“算一个、吐一个”

所以日常写“惰性序列”，优先用生成器；只有需要暴露额外方法、或者状态很复杂时才手写迭代器类。
### 迭代器的几个重要特性
只能往前走，不能回头
sum、max、any、list 都会消耗迭代器
```python
it = iter([1, 2, 3])
print(list(it))   # [1, 2, 3]
print(list(it))   # []  已经耗尽了
```

### 迭代器与生成器的关系
生成器就是迭代器，for、next、send、throw、close 都是迭代器协议上的操作
```python
g = triangles()
next(g)       # 调用 __next__，运行到 yield 暂停
g.send("x")   # 也是 __next__ 的变体，顺便把值传进去
g.throw(...)  # 在 yield 处注入异常
g.close()     # 在 yield 处注入 GeneratorExit，让生成器结束

```

## 两行自检
- ① 我说不出出处的知识点:无
- ② 学了但没落进任何行为的知识点:迭代器 send throw