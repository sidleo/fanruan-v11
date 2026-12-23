# 项目协作规则

本目录是 FineReport V11 独立工具与 skill。源码唯一位置为 `src/frcli11/`，不要把其他版本或其他 CLI 的配置/代码混入本工具。

- 命令名 `frcli11`，配置/令牌/备份目录 `~/.frcli11/`，环境变量前缀 `FRCLI11_`。
- 协议边界：`/verify` 带 `mainVersion=11`，`/channel` 带 URL 编码的 `username`、`token` 请求头；只对主版本 11 使用远程设计。不要绕过版本/权限校验。
- `report preview` 的 `DBTableData` 骨架由 `tools/GenDatasetSkeleton.java` 从 V11 JAR 生成；服务端版本变化后重新生成。
- 模板写入统一经过写范围检查（`FRCLI11_WRITE_SCOPE` / `--any-path`），写前占锁/备份，写后回读。未获明确授权不改生产模板/任务。
- 新增路由或 RPC 方法时：先跑 `tools/extract_routes.py` / `frcli11.rpc_catalog`，更新 `docs/逆向/` 台账；RPC 新服务默认 `deny`，确认只读后才加 `read`。
- 命令参数/语义变化同步 `SKILL.md` 与相应 `references/` 文档；`SKILL.md` 只留入口和关键差异。
- 测试：`PYTHONPATH=src python3 -m pytest tests/ -q`；发布包：`tools/build_skill.sh`（脱敏黑名单在仓库外）。
- 本仓库保持脱敏：不写真实服务器地址、账号、密码、工号、组织/报表/连接名；资产实例只写本机独立配置。
- 文档、命令与示例必须能在别人的环境复用：安装目录用 `$FINEREPORT_HOME`/实际 reportlets 参数，不写本机绝对路径；服务地址/上下文用参数和 `--workspace`；不写死 Designer 版本、Demo 数量或服务端小版本。换环境时的自检步骤见 `SKILL.md` §3.1 与 `docs/逆向/README.md`。
