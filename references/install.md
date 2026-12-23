# frcli11 自检 + 自举手册

> 适用场景：执行 `frcli11` 报 `command not found`（或 agent 环境中无本地 shell 工具时无法直接调用命令）。
> 核心：**skill 自带完整 Python 源码**（`src/frcli11/` + `pyproject.toml`），无需网络即可自举，与 PATH / 安装位置 / 操作系统无关。

## 0. 快速结论（三选一）

| 方式 | 命令 | 适用 | 是否需安装 |
|------|------|------|:---:|
| A. 直接调用 | `frcli11 <命令>` | 命令已在 PATH | 否 |
| B. 内置源码直跑（推荐） | `python -m frcli11 <命令>`（在 `<base>/src` 下） | 未入 PATH / 任何环境 | **否（零安装）** |
| C. 装进当前 Python 环境 | `pip install -e <base>` | 希望命令全局可用 | 是（离线可行） |

其中 `<base>` = 本 skill 的 base 目录（SKILL.md 的 `<skill_resources>` 中会注入，形如 `<安装位置>/fanruan_v11`，不同机器不同）。

Windows 用户注意：`.sh` 脚本无法直接运行，统一用 **`python run.py`** 或方式 B。

## 0.1 不同环境的变量（不要照抄本机路径）

| 事项 | 本工具的做法 | 换环境时要确认 |
| --- | --- | --- |
| FineReport 安装目录 | 脚本用 `$FINEREPORT_HOME`；不会内置某个人的安装路径 | 指向**当前环境**的安装根（安装器/WAR/Tomcat 解包布局不同），或直接把实际 `reportlets` 目录传给本地分析命令 |
| 站点地址/上下文 | `server add --url` + `--workspace`；默认 `/webroot` 只是常见值 | 反代前缀、ROOT 部署、自定义 context 需按实际填写；先 `server test` |
| 用户配置 | 默认 `~/.frcli11/config.yaml`，可用 `FRCLI11_CONFIG` 指向别的文件 | 多环境可用不同配置/实例名；不要把某人的配置或路径写进脚本 |
| 实例/令牌/备份 | `~/.frcli11/tokens/`、`~/.frcli11/backups/`；token 目录可用 `FRCLI11_TOKEN_DIR` 覆盖 | 同机多环境建议用 `FRCLI11_CONFIG` 分开配置；`FRCLI11_CONFIG` 指到不存在的文件时按空配置处理，不回落到本机默认配置；token 不可跨机器复制 |
| 远程设计版本记录 | 默认不发送 Designer 版本；可用 `FRCLI11_DESIGNER_VERSION` 指定 | 只有目标服务要求时才设置，不要假定别人也是 11.5.18 |
| V11 小版本/插件 | 运行时读 `system version`；`rpc services` 读线上清单 | 函数/路由/RPC 方法数和 Demo 数量会变；按目标安装包重新生成基线和预览骨架 |

标准账号密码登录不覆盖 SSO/验证码/第三方认证站点；这类环境需要确认平台允许的登录方式，不能假设 `server add` 一定可登录。

## 1. 自检（确认是否真的缺失）

```bash
command -v frcli11 && frcli11 --version
# 或（Windows / 无 shell 时）:
python -c "import shutil; print(shutil.which('frcli11'))"
```

有输出 = 命令可用，直接用即可，无需自举。**注意**：`command -v` 命中的可能是 pip 装的旧副本，可用 `ls -l "$(command -v frcli11)"` 看它是否指向本 skill 的 `references/frcli11`。

## 2. 自举方式 B —— 内置源码直跑（最稳，零安装，跨平台）

```bash
cd <base>/src
python -m frcli11 --version        # 验证
python -m frcli11 server list
```

或使用配套启动器（等价，且不要求 cd）：

```bash
# Unix (macOS/Linux):
<base>/references/run.sh server list
# 跨平台 (Windows/macOS/Linux 通用):
python <base>/references/run.py server list
```

> 原理：`python -m frcli11` 把 `src/` 当作包路径，绕开 PATH。只要求环境里有 Python 3.10+。

### 自动建软链（一次自举，之后直接可用）

`run.py` 在自举成功后，会**自动在 PATH 中可写的用户级目录**（如 `~/.local/bin`、`~/bin`）创建
`frcli11` 软链，指向 `references/frcli11` 独立 shim（非 run.py，无递归）。

- **第一次**：`python run.py <命令>` 自举执行 → 同时建好软链；
- **第二次起**：直接敲 `frcli11 <命令>` 即可，shell 命中软链，不再 `command not found`。

> 若建链失败（Windows 无 symlink 权限 / 目录只读），run.py 静默跳过，继续用 `python run.py` 即可，功能不受影响。

> ⚠️ **手建软链/包装时，目标必须是 `references/frcli11`，不要指向 `references/run.py`。**
> run.py 会先 `which frcli11` 再调用它，若 PATH 首位那个 `frcli11` 又指向 run.py，就无限自我复制
> （2026-09 实测：1600+ 进程）。run.py 现有护栏兜底，但别依赖它。
>
> ```bash
> # ✅ 对
> printf '#!/bin/sh\nexec python3 "%s/references/frcli11" "$@"\n' "$SKILL" > ~/.local/bin/frcli11
> # 或直接建软链
> ln -sf "$SKILL/references/frcli11" ~/.local/bin/frcli11
>
> # ❌ 错（指向 run.py → 可能递归）
> printf '#!/bin/sh\nexec python3 "%s/references/run.py" "$@"\n' "$SKILL" > ~/.local/bin/frcli11
> ```

### 软链自愈 + 版本一致性（skill 更新后自动切到新代码）

`run.py` 每次运行时还会做两件事，保证不会无感知用旧代码：

1. **软链自愈**：若 PATH 中已有 `frcli11` 软链，但指向的不是当前 skill 的 shim（旧路径 / 失效路径），自动重建指向当前 skill。
2. **版本提示**：若 `frcli11` 来自其他安装（例如 pip 安装或其他副本），`run.py` 会打印该命令的实际来源路径与当前内置源码版本，让 agent 判断是否在用旧版。仅提示，不阻断执行。

> 约定：frcli11 与 skill 共用版本号。发布时同步更新 `src/frcli11/__init__.py` 的 `__version__`、
> `pyproject.toml` 的 `version`、`SKILL.md` frontmatter 的 `metadata.version`，并重新生成分发包。

## 3. 自举方式 C —— pip 安装（装进当前 Python 环境）

```bash
pip install -e <base>          # editable 安装，改源码即生效
frcli11 --version                # 安装后验证
```

> 若 `pip install -e` 报缺依赖：
> ```bash
> pip install "click>=8.0" "httpx>=0.25" "pyyaml>=6.0" "rich>=13.0"
> ```
> （离线环境无法装依赖时，回退方式 B —— 前提是依赖已在 Python 环境中。）

## 4. 自举方式 D —— PYTHONPATH（最小侵入，不装包）

```bash
PYTHONPATH=<base>/src python -m frcli11 --version
# Windows (PowerShell):
# $env:PYTHONPATH = "<base>\src"; python -m frcli11 --version
```

## 5. 依赖核对

| 依赖 | 用途 | 缺失时 |
|------|------|--------|
| `click` | CLI 框架 | `pip install "click>=8.0"` |
| `httpx` | HTTP 客户端 | `pip install "httpx>=0.25"` |
| `pyyaml` | 读取 `~/.frcli11/config.yaml` / batch manifest | `pip install "pyyaml>=6.0"` |
| `rich` | 表格输出（`-f table`） | `pip install "rich>=13.0"` |

自举完成后，使用服务端命令还需配置实例（连接信息不随 skill 分发，每台机器各自配置）；
`report local-examples`、`report local-profile` 和 `report local-inspect` 只读本地文件，不需要配置实例：

```bash
frcli11 server add yh --url https://<服务器> -u <工号> -p '<密码>' --set-default
frcli11 server test
frcli11 report local-profile "<reportlets目录>" --tag grouped-table -n 10   # 纯本地，可在配置前运行
frcli11 report local-inspect "<reportlets目录>/<样例>.cpt" --design         # 纯本地
frcli11 report local-inspect "<reportlets目录>/<样例>.cpt" --sql            # 纯本地，看数据集 SQL/连接名
```

配置落在 `~/.frcli11/config.yaml`，token 缓存在 `~/.frcli11/tokens/<实例>.json`。

## 6. 常见问题

| 现象 | 处理 |
|------|------|
| `python -m frcli11` 报 `ModuleNotFoundError: No module named 'frcli11'` | 未在 `<base>/src` 下执行，或 PYTHONPATH 没指对，检查第 2/4 节 |
| `pip install -e` 报构建错误 | 确认 Python ≥ 3.10；或改用方式 B（零安装） |
| Windows 上 `.sh` 无法运行 | 用 `python <base>/references/run.py`，不要用 run.sh |
| `frcli11` 已装但不入 PATH | 方式 B 或 D 直接可用，无需改 PATH |
| 自举后所有命令返回 `[]` | 与本手册无关：token 缓存过期，`rm -f ~/.frcli11/tokens/*.json` 后重试 |
| `未配置任何 FineReport 实例` | 见第 5 节，`frcli11 server add` 配置实例 |
| 命令跑起来但卡住不动 | `server add` 未带 `-p`，交互式输入密码被阻塞；改为带 `-p` 重建实例 |
| 想确认自己跑的是哪份代码 | `ls -l "$(command -v frcli11)"`；本 skill 的应为软链指向 `<base>/references/frcli11` |
