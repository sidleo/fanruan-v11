# FineReport V11 CLI & Agent Skill（fanruan-v11 / frcli11）

[![Tests](https://github.com/sidleo/fanruan-v11/actions/workflows/tests.yml/badge.svg)](https://github.com/sidleo/fanruan-v11/actions/workflows/tests.yml)
[![Release](https://img.shields.io/github/v/release/sidleo/fanruan-v11?label=release)](https://github.com/sidleo/fanruan-v11/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](pyproject.toml)
[![skills.sh](https://skills.sh/b/sidleo/fanruan-v11)](https://skills.sh/sidleo/fanruan-v11)

**用命令行和 AI Agent 操作 FineReport V11（帆软报表）：查报表、预览数据集、导出 Excel/PDF、编辑 CPT 模板、管理定时任务、调用远程设计 RPC。**

`fanruan_v11` 提供独立命令行工具 **`frcli11`** 和 Agent skill **`fanruan-v11`**，面向报表开发、运维自动化与 Agent 工作流；使用独立的 `~/.frcli11/` 配置与 `FRCLI11_*` 环境变量。

当前版本 **0.1.5**。验证基线是 FineReport Designer 11.5.18 + 服务端 11.0.28；这只是本次验证环境，不是运行前提。其他环境可用不同 V11 小版本、插件、部署上下文和安装路径，使用前用 `frcli11 system version` / `server test` 核对，并按目标安装包重新生成 RPC 清单或数据集预览骨架。

## 能力

| 命令组 | 用途 |
| --- | --- |
| `server` | 本地多实例配置、连接测试。 |
| `report` | 目录/参数/数据集 SQL/预览/下载/图片/字体/版本/服务器数据集/字段；离线本地示例、CPT 画像、FVS 看板画像/检查、结构检查与编辑；新建/修改/上传/删除 CPT；41 个 report 子命令（查询/导出/检查/创作/结构编辑/FVS 只读分析）。 |
| `export` | PDF / Excel / Word(RTF) / 图片 / CSV / 批量导出，内置产物魔数与出错页检查。 |
| `attach` | 服务器附件缓存上传/删除。 |
| `system` | 版本、健康、模块、权限开关、登录策略、日志占用。 |
| `entry` | 平台条目与消息（只读）。 |
| `user` | 用户、组织、岗位；当前账号的角色、语言、收藏、首页（V11 新增只读）。 |
| `schedule` | 定时任务查询、创建、更新、暂停/恢复、运行、记录与日志。 |
| `inspect` | 模板性能巡检（需服务端安装 `com.fr.plugin.ins`）。 |
| `rpc` | 远程设计服务/方法查询与受控调用；随包基线含 44 个服务、208 个方法，其他环境以 `rpc services` 实时清单为准。 |

## V11 协议与基线要点

- 远程设计 `/verify` 需要 `mainVersion=11`；`/channel` 从 URL 编码的 `username`、`token` 请求头取身份。
- 数据集预览使用从 V11 JAR 重新生成的 `DBTableData` 序列化骨架。
- 随包 RPC 清单与函数目录是 V11 基线（44 个服务 / 195 条函数）；其他小版本与插件组合用实时清单和实际安装包为准，JVM 函数不在 V11 安装包中。
- 接口清单与覆盖台账在 [docs/逆向/v11-interface-ledger.md](docs/逆向/v11-interface-ledger.md)；实机记录在 [docs/验证/v11实测记录.md](docs/验证/v11实测记录.md)。
- 本地 Demo 语料学习的手册和命令在 [references/v11-demo-corpus.md](references/v11-demo-corpus.md)；文中的数量是某次环境样本，其他环境用 `local-profile` / `local-fvs-profile` 重新统计。

## 安装与使用

需要 Python 3.10+，依赖在 `pyproject.toml`。

```bash
# macOS / Linux
python3 -m venv .venv && source .venv/bin/activate
# Windows PowerShell: py -m venv .venv; .\.venv\Scripts\Activate.ps1
python -m pip install -e .
frcli11 --version
frcli11 server add v11 --url http://host:port --workspace /webroot -u USER -p 'PASSWORD' --set-default
frcli11 server test v11
frcli11 system version -f table
```

已有依赖时也可直接 `PYTHONPATH=src python3 -m frcli11 ...`；内置启动入口是 `references/frcli11` / `references/run.py`。

### 作为 Agent skill 安装

skill 只依赖标准的 `SKILL.md` 和随包文件，不绑定特定 Agent。用 [skills CLI](https://github.com/vercel-labs/skills) 安装：

```bash
npx skills add sidleo/fanruan-v11
```

也可以手动把仓库放到所用 Agent 的 skill 目录（例如 `~/.agents/skills/fanruan-v11` 或 `~/.claude/skills/fanruan-v11`）；`dist/fanruan-v11.skill` 是同一份内容的 zip 包，解压到 skill 目录即可。Agent 使用说明见 [SKILL.md](SKILL.md)。

**不同环境的差异**：`--workspace` 取决于部署上下文（默认 `/webroot` 不是所有部署都相同），`--url` 按实际主机/端口/反代前缀填写；`$FINEREPORT_HOME` 指向当前环境自己的安装目录。服务端 V11 小版本、插件和账号权限会改变路由/RPC/函数/Demo 的数量与可用性，换环境时先看 `frcli11 system version`、`rpc services`，并按目标安装包重新生成基线（见 [docs/逆向/README.md](docs/逆向/README.md)）。标准账号密码登录不覆盖 SSO/验证码环境。

## 安全规则

- 只读命令直接运行；`export`、`preview`、`image`、`inspect run` 会触发服务端计算。
- 模板写前设置 `FRCLI11_WRITE_SCOPE="<授权目录>"`（或对本次目标显式 `--any-path`）；未设范围直接拒绝。
- 写前占锁/备份，写后回读；不要强抢模板锁。
- 调度/权限/集群/备份变更先确认影响与备份；不要在现有生产任务上试验。测试使用专用临时对象并在结束后清理。

## 开发

唯一源码在 `src/frcli11/`。协议说明见 [references/remotedesign.md](references/remotedesign.md)，逆向与生成工具在 `tools/`；重新生成路由/函数目录或 RPC 签名需要 JDK（`javap` 在 PATH 中，Windows 注意用 JDK 而非仅 JRE），路径用 `$FINEREPORT_HOME` 指向**当前目标环境**的安装包：

```bash
# 重新提取常量路由、生成覆盖台账
python3 tools/extract_routes.py --home "$FINEREPORT_HOME" \
  --json docs/逆向/v11-rest-routes.json --md docs/逆向/v11-rest-routes.md
python3 tools/build_coverage.py docs/逆向/v11-rest-routes.json \
  --json docs/逆向/v11-interface-ledger.json --md docs/逆向/v11-interface-ledger.md

# 用实机服务重新生成 RPC 服务签名清单（需要真实凭据的环境自行配置）
FINEREPORT_HOME="$FINEREPORT_HOME" PYTHONPATH=src python3 -m frcli11.rpc_catalog \
  --home "$FINEREPORT_HOME" --services live-services.json -o src/frcli11/rpc_services.py

# 回归测试
PYTHONPATH=src python3 -m pytest tests/ -q
```

## English overview

**FineReport V11 CLI & Agent Skill (`frcli11` / `fanruan-v11`)** is a Python 3.10+ command-line toolkit and agent skill for FineReport V11 (FanRuan decision platform). It covers report management, dataset SQL and preview, Excel/PDF/RTF/image/CSV export, safe CPT template editing, scheduled task inspection and triggering, remote design RPC, and offline study tools for the bundled Demo corpus (CPT profiles and FVS dashboard inspection).

```bash
git clone https://github.com/sidleo/fanruan-v11.git
cd fanruan-v11
python3 -m venv .venv && source .venv/bin/activate
python -m pip install -e .
frcli11 --help
```

See [SKILL.md](SKILL.md) for the agent workflow and [references/install.md](references/install.md) for setup and environment-specific configuration.

## 参与贡献

- 发现 Bug 或有新需求：欢迎提交 Issue（请勿包含真实服务器地址、账号、Token 或业务数据）。
- 欢迎 PR；提交前请运行 `PYTHONPATH=src python3 -m pytest tests/ -q`，并确保不引入敏感信息。

## License

MIT License。详见 [LICENSE](LICENSE)。
