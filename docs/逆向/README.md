# V11 逆向清单与覆盖台账（环境作用域）

本目录的清单来自**一次安装包快照**（FineReport 安装包含服务端 11.0.28 同代 JAR 与 Designer 11.5.18；含当时已安装的插件），用于：

- 说明 V11 有哪些路由/远程 RPC/函数可接入；
- 给接口覆盖状态提供可复查的基线；
- 记录生成方法，换环境时可重复提取。

**不是所有 V11 环境的固定清单。** 不同小版本、安装器/ WAR / Tomcat 部署、启用插件、许可和账号权限都会改变路由数量、可用方法与方法签名。

## 换环境后的步骤

先看目标服务的实际版本与模块：

```bash
frcli11 system version -f table
frcli11 system health
```

以下重新提取步骤需要 JDK 的 `javap` 在 PATH 中（Windows 建议使用完整 JDK，而非仅 JRE）。

1. **REST 路由**：用**目标安装包**的 JAR 重新提取：

   ```bash
   FINEREPORT_HOME=/path/to/that/FineReport \
     python3 tools/extract_routes.py --home "$FINEREPORT_HOME" \
       --json docs/逆向/v11-rest-routes.json --md docs/逆向/v11-rest-routes.md
   ```

   脚本自动识别两种常见布局：安装器根（`webapps/webroot/WEB-INF/lib` + 根 `plugins`）或解包后的 webroot（`WEB-INF/lib` + `WEB-INF/plugins`）；自定义布局把 `--home` 指向包含这些目录的根，或按实际路径调整 `discover_jars`。

2. **覆盖台账**：按新路由重新生成并复核状态：

   ```bash
   python3 tools/build_coverage.py docs/逆向/v11-rest-routes.json \
     --json docs/逆向/v11-interface-ledger.json --md docs/逆向/v11-interface-ledger.md
   ```

   `integrated` 只在当前验证环境有实测意义；换环境需重新执行只读验证。管理接口的权限、插件接口是否存在都以实际服务为准。

3. **RPC 服务签名**：`frcli11 rpc services` 取目标服务的实时类清单；方法签名从目标安装包 JAR 反解（需要 JDK `javap`）：

   ```bash
   frcli11 rpc services -f json > /tmp/live-services.json
   # 输出里的 live_services 就是线上服务名数组；生成器也接受裸数组
   FINEREPORT_HOME=/path/to/that/FineReport \
     PYTHONPATH=src python3 -m frcli11.rpc_catalog \
       --home "$FINEREPORT_HOME" --services /tmp/live-services.json \
       -o src/frcli11/rpc_services.py
   ```

   生成后检查 `missing_in_local`/`local_only` 是否清空，并重新跑测试。随包 `rpc_services.py` 是基线，不是所有服务端的服务清单。

4. **本地 Demo 语料**：Demo 数量和目录内容随安装类型变化；用 `report local-profile` / `local-fvs-profile` 对**当前环境实际的 reportlets/demo** 重新统计，不要照搬 `references/v11-demo-corpus.md` 的数字。

5. **数据集预览骨架**：`report preview` 的 `DBTableData` 骨架由服务端同版本 JAR 生成；若目标小版本不同且预览报反序列化/空指针，按 `references/remotedesign.md` 用目标服务端 JAR 重新运行 `tools/GenDatasetSkeleton.java`。

## 文件说明

- `v11-rest-routes.json` / `.md`：静态路由清单（含控制器/方法/JAR 相对路径）。
- `v11-interface-ledger.json` / `.md`：每条的归类、原因；`integrated` 表示在本仓库验证环境已实现并验证。
- `v11-rpc-ledger.md`：随包 RPC 基线的方法策略；换环境以 `rpc services` 实时输出为准。
- `docs/验证/v11实测记录.md`：只记录那一次验证环境（11.0.28）的观察，不是其他环境的验收结论。
