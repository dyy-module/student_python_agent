pyproject.toml 详解
一、是什么？
pyproject.toml 是 Python 项目根目录下的标准化配置文件，由三个 PEP 共同定义：
PEP	作用	
PEP 517/518	定义"构建系统"——用什么工具把项目打包成 wheel/sdist	
PEP 621	定义项目元数据（名称、版本、依赖等），取代 setup.py 中的硬编码	
各工具约定	集中存放所有工具的配置（black、ruff、pytest…）	
它解决的痛点是：以前一个项目要散落 setup.py、setup.cfg、requirements.txt、.flake8、MANIFEST.in 等一堆文件，现在一个文件搞定。
一个典型例子：
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"
[project]
name = "mypackage"
version = "0.1.0"
description = "A demo package"
readme = "README.md"
requires-python = ">=3.10"
license = "MIT"                      # PEP 639 新写法，旧写法为 {text = "MIT"}
authors = [{ name = "Alice", email = "a@example.com" }]
dependencies = [
    "requests>=2.31",
    "numpy>=1.24",
]
[project.optional-dependencies]
dev = ["pytest>=8", "ruff>=0.4"]
[project.scripts]                    # 安装后生成命令行入口
mycli = "mypackage.cli:main"
[tool.ruff]
line-length = 100
[tool.pytest.ini_options]
testpaths = ["tests"]
二、怎么生成？
手写：最常见，直接照模板写。
用工具脚手架生成（推荐）：
hatch new myproject —— 生成 hatchling 后端的项目骨架
uv init --package myproject —— uv 生成（默认也是 hatchling）
pdm init —— pdm-backend
poetry init —— poetry-core（Poetry 2.0 已兼容 PEP 621）
构建/安装验证：pip install build && python -m build    # 产出 dist/ 下的 .whl 和 .tar.gz
pip install -e .                        # 可编辑安装，验证元数据正确
三、setuptools vs hatchling
两者都是 [build-system] 里指定的构建后端（负责把源码打包成 wheel），区别如下：
维度	setuptools	hatchling	
定位	老牌事实标准，兼容一切	Hatch 生态的现代后端，2022 年后流行	
包发现	默认可能猜错，常需手动配置 packages / package-dir	零配置自动发现，对 src 布局和平铺布局都友好	
配置复杂度	高，历史包袱多（setup.py 时代遗留写法多）	低，语义干净	
构建速度	较慢，增量构建体验一般	快，构建产物干净	
扩展能力	极强：自定义 setup.py 命令、动态元数据、C/C++/Fortran 扩展	较弱，复杂构建建议换 scikit-build-core / maturin	
插件生态	非常成熟（setuptools-scm 管版本等）	较新但够用，版本管理内置且简洁	
文档/社区	海量，出问题好搜	较新，但官方文档质量高	
工具链配合	pip/build/conda 全兼容	同样兼容，且与 hatch 环境管理器深度集成	
怎么选？
纯 Python 库/应用、新项目 → hatchling（或 flit-core、pdm-backend），配置最少、心智负担最低：
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"
之后甚至可以不用写任何包配置，它自动找包。
有 C/C++ 扩展、需要自定义构建逻辑、老项目维护、企业环境依赖老工具链 → setuptools：
[build-system]
requires = ["setuptools>=61", "wheel"]
build-backend = "setuptools.build_meta"
注意：两者写的是同一套 PEP 621 元数据，后期可以几乎无痛切换——只需换 [build-system] 那几行，[project] 部分基本不用动。
四、补充：还有其他后端可选
flit-core：极简主义，零依赖，适合单文件小包
pdm-backend：PDM 生态，也很快
maturin：Rust 写的 Python 扩展
scikit-build-core：CMake 构建的 C/C++/Fortran 扩展
uv_build：uv 生态的超快构建后端
一句话总结：pyproject.toml 是现代 Python 项目的唯一入口配置；新项目用 hatchling 省心，复杂/传统场景用 setuptools 稳妥，[project] 元数据两边通用，切换成本很低。


hatchling 在 pyproject.toml 中的常用配置
hatchling 的配置分两大块：
[project]：标准 PEP 621 元数据（任何后端通用）
[tool.hatch...]：hatchling/hatch 专属配置
一、基础骨架（最小配置）
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"
[project]
name = "mypackage"
version = "0.1.0"
description = "A demo package"
readme = "README.md"
license = "MIT"
requires-python = ">=3.10"
authors = [{ name = "Alice", email = "alice@example.com" }]
dependencies = [
    "requests>=2.31",
]
[project.urls]
Homepage = "https://github.com/alice/mypackage"
Repository = "https://github.com/alice/mypackage"
Issues = "https://github.com/alice/mypackage/issues"
[project.optional-dependencies]
dev = ["pytest>=8", "ruff>=0.4"]
docs = ["mkdocs"]
[project.scripts]                 # 命令行入口，安装后生成可执行命令
mycli = "mypackage.cli:main"
包名转换：name = "my-package" 会自动对应导入目录 my_package/（需和 import 名匹配，规则是统一转小写、-→_）。如果包名和导入目录名不一致，用：
[tool.hatch.build.targets.wheel]
packages = ["src/my_package"]
二、动态版本
hatchling 的招牌功能，不用装 setuptools-scm 那套插件。写法是先在 [project] 里声明动态，再指定来源：
[project]
name = "mypackage"
dynamic = ["version"]
[tool.hatch.version]
path = "src/mypackage/__init__.py"   # 方式1：从 __version__ = "x.y.z" 读取
从 Git 标签取版本（单文件小项目、不推荐大项目用 src 布局时也能用）：
[tool.hatch.version]
source = "regex"
path = "src/mypackage/__init__.py"   # 配合 commit 时正则替换
[tool.hatch.version.raw-options]
local_scheme = "no-local-version"
推荐做法：直接用 vcs 源（基于 Git tag）：
[tool.hatch.version]
source = "vcs"          # 版本来自 git tag，如 v1.2.0
tag 格式默认需要 v 前缀，可自定义：
[tool.hatch.version.raw-options]
version_scheme = "no-guess-dev"
三、构建目标配置 [tool.hatch.build.targets.*]
1. 只打包指定目录（src 布局最常用）
[tool.hatch.build.targets.wheel]
packages = ["src/mypackage"]
2. 排除文件（不进 wheel/sdist）
[tool.hatch.build.targets.wheel]
exclude = ["tests/", "*.pyc", "__pycache__/"]
[tool.hatch.build.targets.sdist]
exclude = [".github/", "docs/", "tests/"]
3. 强制包含非 Python 文件（数据文件）
hatchling 默认会带上包目录里的非 .py 文件，但若在 exclude 全局规则外，可显式 include：
[tool.hatch.build.targets.wheel]
include = ["src/mypackage/data/*.json"]
4. 路径重写（把 src/mypackage 打包成顶层 mypackage）
当 packages 写法不适用时的等价写法：
[tool.hatch.build.targets.wheel]
sources = ["src"]           # 打包时去掉 src/ 前缀
5. 强制包含被 VCS 忽略的文件
[tool.hatch.build]
artifacts = ["*.so"]        # 即使在 .gitignore 里也打包
4 补充：[tool.hatch.build] 全局部分
[tool.hatch.build]
include = ["src/mypackage", "tests"]     # sdist 额外带上
exclude = ["**/.DS_Store"]
四、Hatch 环境管理 [tool.hatch.envs.*]
严格说这是 hatch 命令行工具的配置（不参与构建），但写在同一个文件里，是 hatchling 项目最常见的搭配：
[tool.hatch.envs.default]
dependencies = ["pytest", "ruff"]
# 定义环境变量
[tool.hatch.envs.default.env-vars]
MY_API_KEY = "dev-key"
# 自定义环境：指定 Python 版本
[tool.hatch.envs.py311]
python = "3.11"             # hatch 会自动下载安装该版本
# 测试专用环境
[tool.hatch.envs.test]
dependencies = ["pytest", "pytest-cov"]
scripts = { test = "pytest {args:tests}" }   # hatch run test:test
# scripts 里 {args:...} 是参数占位，{env:XXX} 是环境变量
[tool.hatch.envs.default.scripts]
lint = "ruff check src tests"
fmt  = "ruff format src tests"
check = ["lint", "fmt --check"]   # 脚本可以串行执行多条
常用命令对应：
hatch env show            # 查看所有环境
hatch run lint           # 运行 default 环境的 lint 脚本
hatch run test:test -x    # 传参给 pytest
五、完整实战示例（src 布局，推荐模板）
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"
[project]
name = "mypackage"
dynamic = ["version"]
description = "A demo package"
readme = "README.md"
license = "MIT"
requires-python = ">=3.10"
authors = [{ name = "Alice", email = "alice@example.com" }]
keywords = ["demo", "example"]
classifiers = [
    "Development Status :: 4 - Beta",
    "Programming Language :: Python :: 3.10",
    "Programming Language :: Python :: 3.12",
]
dependencies = ["requests>=2.31"]
[project.optional-dependencies]
dev = ["pytest>=8", "ruff>=0.4", "mypy"]
[project.urls]
Repository = "https://github.com/alice/mypackage"
Issues = "https://github.com/alice/mypackage/issues"
[project.scripts]
mycli = "mypackage.cli:main"
# ---------- hatchling 专属 ----------
[tool.hatch.version]
path = "src/mypackage/__init__.py"
[tool.hatch.build.targets.wheel]
packages = ["src/mypackage"]
[tool.hatch.build.targets.sdist]
exclude = [".github/", "docs/"]
[tool.hatch.envs.default]
dependencies = ["pytest", "ruff", "mypy"]
[tool.hatch.envs.default.scripts]
test = "pytest {args:tests}"
lint = "ruff check src tests"
fmt  = "ruff format src tests"
# ---------- 其他工具配置也可以放这里 ----------
[tool.ruff]
line-length = 100
target-version = "py310"
[tool.mypy]
strict = true
[tool.pytest.ini_options]
testpaths = ["tests"]
六、几个实用要点
dynamic = ["version"] + [tool.hatch.version].path 是最省心的版本管理：只维护 __init__.py 里的 __version__ 一处。
src 布局（src/mypackage/）是 hatchling 项目的推荐布局，配合 packages = ["src/mypackage"] 一行搞定。
sources = ["src"] vs packages = ["src/mypackage"]：后者更精确，前者是“把 src 里的东西当顶层”，多包项目注意区别。
hatchling 构建配置和 hatch 环境配置互相独立——即使用 pip install -e . + venv 而不用 hatch 命令，[tool.hatch.envs] 部分也只是闲置，不影响构建。
验证配置：python -m build 后解压 dist 里的 wheel 检查文件是否齐、有没有打进去多余的东西（tests/、.github/ 混进 sdist 是常见问题）。