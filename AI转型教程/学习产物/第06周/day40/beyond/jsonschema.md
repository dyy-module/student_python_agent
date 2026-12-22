## 1. 是什么？是否需要单独安装

**jsonschema 是 JSON Schema 规范在 Python 中的实现**，用来对 JSON 数据（或任何可转换为 JSON 的 Python 对象）按照预先定义好的 Schema 进行结构化校验。它不是 Python 标准库的一部分，**必须单独安装**。

安装命令：

```
pip install jsonschema
```

如果你需要校验 `format`（如 `email`、`date-time`、`uri` 等语义格式），还需要安装额外的可选依赖：

```
pip install "jsonschema[format]"
```

> **关键提示**：安装 `format` extra 只是引入了依赖，**并不会自动启用 format 校验**。即使 Schema 中写了 `"format": "email"`，默认情况下也不会对格式做任何检查，必须显式传入 `format_checker` 才会生效。

当前主流版本支持 Draft 4、Draft 6、Draft 7、Draft 2019-09 和 Draft 2020-12。新项目建议优先使用 **Draft 2020-12** 或 **Draft 7**，避免使用过低的 Draft 版本。


## 2. 常用方法及示例

### 2.1 三种基础校验方式

| 方式 | 行为 | 适用场景 |
|---|---|---|
| `validate(instance, schema)` | 遇到第一个错误就抛出 `ValidationError` | 快速判断“是否合法”，不需要知道所有错误 |
| `Validator(schema).iter_errors(instance)` | 迭代返回**所有**错误，不中断 | 需要一次性看到全部问题，用于表单校验、测试报告 |
| `Validator(schema).is_valid(instance)` | 返回 `True` / `False`，不构造异常 | 只需布尔结果，追求最高效率 |

**方式一：`validate()` 快速失败**

```python
from jsonschema import validate, ValidationError

schema = {
    "type": "object",
    "required": ["name", "age"],
    "properties": {
        "name": {"type": "string"},
        "age": {"type": "integer", "minimum": 0},
    },
}

try:
    validate(instance={"name": "Alice", "age": "not-an-int"}, schema=schema)
except ValidationError as e:
    print(e.message)  # 'not-an-int' is not of type 'integer'
```

`validate()` 会先检查 Schema 本身是否合法，再校验实例；如果 Schema 有误，会抛出 `SchemaError`。

**方式二：`iter_errors()` 收集全部错误**

```python
from jsonschema import Draft202012Validator

validator = Draft202012Validator(schema)
errors = list(validator.iter_errors({"age": -5}))  # name 缺失，age 为负

for err in errors:
    print(err.message)
# 'name' is a required property
# -5 is less than the minimum of 0
```

`iter_errors` 是“惰性校验”的入口，适合需要完整错误列表的场景。

**方式三：`is_valid()` 布尔判断**

```python
if validator.is_valid(data):
    ...
```

不构造异常对象，在数据量较大、只需判断合法性的循环中最轻量。

### 2.2 预创建 Validator 实例——最重要的性能习惯

如果同一个 Schema 要被用来校验多个实例，**不要反复调用 `validate(instance, schema)`**。`validate()` 每次都会重新检查 Schema 是否合法，带来不必要的开销。正确做法是**预创建 Validator 实例，重复使用**：

```python
from jsonschema import Draft202012Validator

validator = Draft202012Validator(schema)   # 只创建一次

for item in dataset:
    errors = list(validator.iter_errors(item))
```

官方文档明确指出，如果 Schema 已经确认合法、且要校验多个实例，应直接使用具体 Validator 类的 `validate` 或 `iter_errors` 方法。

### 2.3 显式选择 Draft 版本

不指定 Validator 类时，`validate()` 会根据 Schema 中的 `$schema` 自动推断版本；**如果没有 `$schema`，默认使用最新 Draft**，这在不同库版本下可能带来行为变化。更稳妥的做法是**显式指定 Validator 类**：

```python
from jsonschema import Draft7Validator, Draft202012Validator

validator = Draft202012Validator(schema)
# 或者
validator = Draft7Validator(schema)
```

不同 Draft 对关键字的支持差异很大，显式指定可以避免“关键字被静默忽略”的问题（见第 3 节）。

### 2.4 启用 format 校验

如前所述，`format` 默认不生效。需要同时做两件事：

**（1）安装 `format` extra：**

```
pip install "jsonschema[format]"
```

**（2）传入 `format_checker`：**

```python
from jsonschema import Draft202012Validator, FormatChecker

validator = Draft202012Validator(schema, format_checker=FormatChecker())
errors = list(validator.iter_errors(data))
```

只安装依赖而不传 `format_checker`，`format` 仍然只是注解，不会触发校验。


## 3. 需要注意的点

### 3.1 Draft 版本不匹配：关键字“写了却不生效”

这是实际项目中最隐蔽的坑之一。**高版本新增的关键字在低版本 Validator 下会被完全忽略，不会报错，也不会校验**。

典型例子：`dependentSchemas`、`if/then/else`、`const`、`unevaluatedProperties` 等关键字在 Draft 4 中根本不存在。如果你用 `Draft4Validator` 去跑包含这些关键字的 Schema，校验会“通过”，但相关规则实际上**一条都没有执行**。

**规避方式**：在 Schema 中显式写入 `"$schema"`，并确保代码中使用的 Validator 类与之匹配。对于新项目，直接使用 `Draft202012Validator`。

### 3.2 `format` 默认不校验

第 1 节已经说明。这一点之所以重要，是因为**Schema 中有 `"format": "email"` 并不等于会校验邮箱格式**。如果你依赖 format 校验来拦截非法数据，必须显式配置 `FormatChecker`；如果不需要，则不要误以为它在“自动工作”。规范本身也要求实现默认禁用 format 的断言行为。

### 3.3 `RefResolver` 已弃用，新代码应迁移到 `referencing`

`jsonschema.RefResolver` 是旧版的 `$ref` 解析机制，**从 4.18 起已被弃用**，新代码应使用 `referencing` 库配合 `Registry`：

```python
from jsonschema import Draft202012Validator
from referencing import Registry, Resource
from referencing.jsonschema import DRAFT202012

resource = Resource.from_contents(schema, default_specification=DRAFT202012)
registry = Registry().with_resource("https://example.com/schema", resource)

validator = Draft202012Validator(schema, registry=registry)
```

迁移的核心变化：`RefResolver` 的 `store` 接受普通 dict，而 `Registry` 要求的是 `Resource` 对象，不能直接传 dict。对于本地 Schema 存储和受控引用解析，显式 `Registry` 是推荐的安全默认方式。

### 3.4 性能：预创建 Validator + 缓存 Schema 加载

`jsonschema` 的纯 Python 实现在复杂 Schema 或大数据量下可能成为瓶颈。实测中，对于复杂 Schema 和大实例，`jsonschema-rs` 可以比 `jsonschema` 快 **215 到 15,699 倍**；即使在普通场景下，`fastjsonschema` 的编译型实现也能显著减少每次校验的开销。

如果不引入替代库，至少要做到两点：

- **预创建 Validator 实例**，不要在循环内反复调用 `validate()`；
- **缓存 Schema 的加载结果**（如用 `functools.lru_cache` 包装 `json.load`），避免每次从磁盘读取并重新解析 Schema。

如果校验频率高、Schema 复杂，可以考虑 `fastjsonschema`：它把 Schema 编译为 Python 代码，一次编译后重复使用，适合“Schema 固定、实例极多”的场景。

### 3.5 不要用 `__version__` 获取版本号

`jsonschema.__version__` 已被弃用。应使用：

```python
from importlib.metadata import version
print(version("jsonschema"))
```




**一句话总结**：`jsonschema` 是独立安装的校验库；核心用法是**预创建 Validator + `iter_errors`/`is_valid`**；最容易踩的坑是**Draft 版本不匹配导致关键字静默失效**和 **`format` 默认不校验**，同时新代码不应再使用 `RefResolver`。