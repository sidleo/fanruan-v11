---
name: fanruan-v11
description: "使用独立命令 frcli11 操作 FineReport V11 报表服务器与决策平台。覆盖 server、report（目录/参数/数据集 SQL/数据集预览/模板下载上传/离线 CPT 检查与创作/结构编辑）、export（PDF/Excel/RTF/图片/CSV/批量）、attach、system（版本/健康/模块/权限/登录策略/日志占用）、entry（条目/消息）、user（用户/组织/当前账号角色/语言/收藏/首页）、schedule（定时任务/执行记录/日志）、inspect（运行时性能巡检，插件启用时）与 rpc（远程设计服务，只读白名单/写需确认）。触发词：FineReport 11、帆软、frcli11、V11、远程设计、模板导出、CPT 检查/编辑、数据集预览、定时任务、RPC、接口逆向、本地 Demo/FVS 看板学习。"
license: MIT
metadata:
  version: 0.1.6
  requires:
    bins: ["frcli11"]
  cliHelp: "frcli11 --help"
---

# fanruan-v11 Skill（frcli11 · FineReport V11）

用 `frcli11` 操作 FineReport V11。本 skill 使用独立命令 `frcli11`、配置目录 `~/.frcli11/` 和环境变量前缀 `FRCLI11_`；远程设计、模板读取与写入均通过本 skill 完成。

## 1. 何时使用

- 连接/排查 FineReport **V11** 服务，读版本、健康、模块和平台信息。
- 找报表、看参数与数据集 SQL、预览 SQL 数据集、导出/出图、下载模板。
- 查/改/跑定时任务与执行记录（写操作需确认）。
- 用 `rpc` 查询和调用 V11 远程设计服务（默认只读白名单）。
- 离线检查/编辑 CPT、检索 V11 函数与公式、做报表创作。
- 学习本地 V11 Demo：用 `local-profile` 看当前安装包 Demo 里的 CPT 报表原型，用 `local-fvs-profile` / `local-fvs-inspect` 看当前安装包里的 FVS 看板页面、控件、图表和交互（数量随版本/安装包不同）。
- 查当前账号的角色、语言、收藏和可见首页；看日志占用。
- **不适用**：FineBI 看板页面、前端 JS 调试以及非 FineReport V11 平台。

## 2. 首次连接

```bash
frcli11 --version
frcli11 server list
frcli11 server test <实例名>

# 需要新实例时：
frcli11 server add <实例名> --url <服务地址> --workspace /webroot \
  -u <账号> -p '<密码>' --set-default
```

非交互环境必须带上 `-p`，否则会等待交互输入。密码只保存在本机 `~/.frcli11/config.yaml`，不要写进仓库或对话。
服务地址示例：只填到端口根路径 `http://host:port`，不要带 `/webroot/decision`。

## 3. V11 关键协议与基线（先读）

- 远程设计 `/verify` 必须带 `mainVersion=11`，否则 V11 服务端报 `[11300113] Main Version Not Match`。
- 远程设计 `/channel` 从 HTTP Header（URL 编码的 `username`、`token`）取身份；仅放序列化 HashMap 会被当匿名请求。
- V11 数据集预览要用 V11 `DBTableData` 序列化骨架生成；旧版本或不匹配版本的固定骨架会反序列化失败。
- 随包 RPC 基线为 44 个服务（其他环境以 `rpc services` 实时清单为准），新服务默认只开放经验证的只读方法。
- 随包 V11 函数目录基线 195 条，含 ACCSUM/COUNTIFS/ENDOFMONTH/GCD/LCM/NUMTOZH/SUMIFS/TEXTGETNUM 等；JVM 函数已不在 V11 安装包中。
- 不同环境可能运行不同 V11 小版本、启用不同插件、采用不同部署布局；以 `system version` 和实际返回为准，不要照搬某个环境的接口数量/路由/函数/样例数量。

协议与验证细节：[V11 远程设计协议](references/remotedesign.md)、[V11 RPC 台账](docs/逆向/v11-rpc-ledger.md)、[V11 接口覆盖台账](docs/逆向/v11-interface-ledger.md)、[V11 实测记录](docs/验证/v11实测记录.md)。

## 3.1 换到别的环境时先核对

- **服务端版本与插件**：`frcli11 system version` 看 core/decision/report 的 minorVersion；路由、函数、RPC 服务、Demo 语料都可能随小版本和插件变化。`rpc services` 是实时清单；随包 `rpc_services.py` 只是基线，发现 `missing_in_local` / `local_only` 或方法签名不符时，按目标安装包用 `python -m frcli11.rpc_catalog --home <目标安装目录> --services <实时清单.json> -o src/frcli11/rpc_services.py` 重新生成。
- **安装布局与 Demo 路径**：`$FINEREPORT_HOME` 必须指向当前环境自己的 FineReport 安装目录；Windows/Linux/macOS 路径不同，安装器、WAR/Tomcat 解包部署的 `webapps/webroot/WEB-INF/reportlets/...` 也可能不同。找不到 `demo` 时先定位本机实际的 `reportlets` 目录，不要假设某台机器的绝对路径。
- **地址与上下文**：`server add --url` 填协议+主机+端口（经反向代理时可含代理前缀）；`--workspace` 取决于部署上下文（`/webroot`、`/` 或自定义）。先 `server test` 再 `system version`。
- **认证方式**：本 CLI 面向标准账号密码登录（含加密传输）；SSO、验证码、免密/第三方登录环境可能无法直接登录，请使用该环境允许的标准账号或先在平台侧确认。
- **远程设计骨架**：`report preview` 的 `DBTableData` 骨架由 11.0.x 服务端 JAR 生成；另一小版本若报 `InvalidClassException`/预览失败，用**目标服务端**对应版本 JAR 重新运行 `tools/GenDatasetSkeleton.java` 并替换骨架，不要拿本机 Design 版本硬试。
- **跨平台运行**：macOS/Linux 可用 `frcli11` 或 `references/run.sh`；Windows/不确定环境用 `python -m frcli11` 或 `python references/run.py`（PATH 注入方式不同）。文档中的 `$VAR`、`export` 是 Unix shell 示例；PowerShell 用 `$env:VAR="..."`。

## 4. 命令速查

```text
frcli11 [--version] [-i INSTANCE]

server     list / add / remove / set-default / test
report     list [/目录] [--keyword K] [--type cpt]
           info / paras / datasets [--sql] / preview / download / image / fonts / versions
           serverdatasets / columns / authed / functions / formula-check
           local-examples / local-profile / local-inspect
           local-fvs-profile / local-fvs-inspect / validate / refs
           edit / cell / dataset / param / style / table / crosstab / highlight / page / chart / widget / link
           new / sheet / upload / delete / ws-list / row / column / range
export     pdf / excel / word / image / csv REPORT [-o FILE] [--params JSON]
           batch MANIFEST.yaml
attach     upload / remove
system     version / health / modules / authority / login-policy / log-size
entry      list / roots / all / messages
user       list / me / departments / posts / roles / language / favorites / homepages
schedule   list / tasks / get / exists / history / record / records / log / setting
           create / update / pause / resume / delete / run / executing
inspect    status / run REPORT [--op page|view] [--params JSON]
rpc        services [--local] / methods CLASS [--local] / call CLASS METHOD --arg ... [--yes]
```

先看 `frcli11 <组> --help` 和子命令 `--help`，参数以此为准。

## 5. 只读常用配方

```bash
# 报表与取数口径
frcli11 report list "demo_group" --keyword 销售 -f table
FRCLI11_TIMEOUT=300 frcli11 report datasets "demo_group/report.cpt" --sql -f table
FRCLI11_TIMEOUT=300 frcli11 report paras "demo_group/report.cpt"
FRCLI11_TIMEOUT=300 frcli11 report preview "demo_group/report.cpt" \
  --dataset ds1 --params '{"edate":"20260331"}' --rows 20 -f json

# 导出并核对产物（不要只看 status:ok）
FRCLI11_TIMEOUT=300 frcli11 export excel "demo_group/report.cpt" \
  -o out/report_20260331.xlsx --params '{"edate":"20260331"}'
python3 -c "print(open('out/report_20260331.xlsx','rb').read(4) == b'PK\\x03\\x04')"
```

`export` 会校验文件头/HTML 出错页/排队页；Word 导出实际是 **RTF**，默认后缀 `.rtf`；image 导出过大报 11100023 时改 PDF/Excel。复杂模板给 `FRCLI11_TIMEOUT` 设 300（批量 600）；超大模板单次导出可能耗时十几到数十分钟，可设到 1800–3600 并放后台运行、轮询日志/产物；若报连接被重置（不是超时），原样重试通常比继续调大超时更有效。远程设计通道单独用 `FRCLI11_RD_TIMEOUT`（默认 300）。

```bash
# 当前账号（V11 新增只读）
frcli11 user roles
frcli11 user language
frcli11 user favorites -f table
frcli11 user homepages -f table
frcli11 system log-size

# 调度（只读）
frcli11 schedule list -f table
frcli11 schedule get "<任务名>"          # 拿 taskId / detail
frcli11 schedule record "<任务名>" --all
frcli11 schedule history "<任务名>" -n 5     # 日志详情 id 取这里的 id（<任务名>_same_fire_<时间戳>）
frcli11 schedule log "<history 返回的 id>"  # 不能用 schedule record 里的 uuid/id

# 远程设计
frcli11 rpc services -f table
frcli11 rpc methods com.fr.general.build.BuildInfoOperator
frcli11 rpc call com.fr.general.build.BuildInfoOperator getBuildInfos
```

## 6. 离线模板能力

```bash
# 本地检索、画像、结构与依赖、SQL（不联网）
frcli11 report local-examples "<reportlets目录>" --keyword 汇总
frcli11 report local-profile "<reportlets目录>" --tag crosstab -n 10
frcli11 report local-inspect sample.cpt --sql
frcli11 report local-fvs-profile "<reportlets目录>/demo" -n 20
frcli11 report local-fvs-profile "<reportlets目录>/demo" --tag map -n 10
frcli11 report local-fvs-inspect sample.fvs
frcli11 report validate sample.cpt --local
frcli11 report refs sample.cpt --local --sheet sheet1 --at D5

# 离线编辑，默认 dry-run；加 --apply 写到新文件
frcli11 report column input.cpt --local --sheet sheet1 --delete C:E
frcli11 report column input.cpt --local --sheet sheet1 --delete C:E --apply -o out.cpt
```

V11 本地 Demo 语料的实测画像、代表样板（CPT 与 FVS）和可复制/不可复制边界见 [V11 Demo 语料学习](references/v11-demo-corpus.md)。FVS 目前只做只读解析和画像，**写入/修改仍在 Designer 中做**。

创作、结构编辑、条件属性、分页、图表与公式的完整语法和验收方法：`references/cpt-authoring.md`、`references/cpt-xml.md`、`references/cpt-structure.md`、`references/cpt-patterns.md`、`references/cpt-patterns2.md`、`references/formulas.md`。**不要用 XML 结构猜测替代服务端导出/预览验收。**

## 7. 写入与生产安全（硬规则）

- 只读命令直接执行。`export`、`report preview`、`report image`、`inspect run` 会触发服务端计算；批量前先说明规模。
- 模板写入（`upload/delete/edit --apply/cell/... --apply`）必须显式指定写范围：
  `export FRCLI11_WRITE_SCOPE="<授权目录>"`，或对本目标显式 `--any-path`。未设范围一律拒绝，且在任何网络请求前拒绝。
- 覆盖/删除已有模板前先 `report download` 备份、确认影响；自动备份在 `~/.frcli11/backups/`；写后回读校验。
- 定时任务 `create/update/delete/run/pause/resume`、权限/集群/备份等写操作会影响生产，先在 V11 测试实例或专用临时对象验证并取得确认；`run` 可能触发推送下游。不要拿线上现有任务做试验。补跑/查询前先 `frcli11 server list` 确认当前实例；若环境已统一迁移到 V11，只使用目标 V11 实例，不要混用其他实例或其他 CLI，重复补跑可能导致重复推送。`schedule run` 返回 ok 只代表平台已受理请求，触发是异步的：用 `schedule history/record/executing` 跟进到实际结束，并独立核对产物/下游消息是否送达（例如查平台推送日志 `system/weixin/推送日志.cpt` 或下游群消息）；日志节点 `status=1` 不等于推送成功。`schedule log` 的 log_id 只能取 `schedule history` 返回的 `id`，不能用 `schedule record` 的 uuid/id。
- 模板锁 `TplLockedException` 多半是 Designer 正打开模板；等对方关闭，不硬抢锁、不 `kill -9`。普通写竞争已自动重试约 5s；自动化可设 `FRCLI11_WAIT_LOCK=60` 延长等待；强杀残留锁可约半小时自解，期间可先写新文件名（如 `xxxV2.cpt`）绕过。
- `rpc` 写方法需 `--yes` 且满足写范围；`deny` 方法永远拒绝。`rpc services --local` 可离线查看。

## 8. V11 常见坑

| 现象 | 处理 |
| --- | --- |
| `[11300113] Main Version Not Match` | 确认命令是 `frcli11`，并在远程设计 `/verify` 发 `mainVersion=11`。 |
| 远程设计 `verify` 成功但 `/channel` 返回 HTML/无结果 | `/channel` 身份在 Header（`username`/`token`，URL 编码），不是只在 body 的 metadata。 |
| 数据集预览 `NullPointerException` | 旧版或不匹配版本的 `DBTableData` 骨架不兼容；用 `tools/GenDatasetSkeleton.java` 从目标 V11 jar 重新生成并更新 `dataset_preview.py`。 |
| 管理接口返回 `Fine-Dec_No_Privilege_Access_Page` | 普通账号无权限，不是 CLI 故障；读接口改用 `report/list/export` 等用户侧命令，或换有权限账号。 |
| 较旧小版本对 11.5 文档中的新接口返回 404/HTML | 不同补丁版本能力不同；先 `system version` 核对，以目标服务返回为准，不要套用其他环境的行为。 |
| 导出产物检查失败 | 看错误码和平台原文；HTML 出错页/排队页不算产物；不要只凭 HTTP 200。 |
| 宽表/复杂版面导出长时间卡住（无报错） | 默认分页导出逐页排版，可能几十分钟不出结果；直接 `--params '{"extype":"simple"}'` 原样导出（同一模板、同一日期实测 185 秒完成，分页跑满 1 小时未结束）。 |
| `inspect status` 404 | 目标未安装/未启用 `com.fr.plugin.ins`；不是登录问题。 |
| 大模板 `report datasets` 超时 | 先 `report download`，再 `report local-inspect x.cpt --sql`（离线、秒级）。 |
| 调度日志节点 `status=1` 但群里没收到 | `status=1` 只说明节点结束；核对平台推送日志（如 `system/weixin/推送日志.cpt` 的 `ok` 记录）或群消息。若「自定义类附件处理」节点与导出节点同秒结束（0 秒），可能没有实际执行推送；以推送日志/补跑结果为准。 |
| `-f json` 输出被脚本解析失败 | 警告类提示走 stderr；不要用 `2>&1` 把 stderr 合并进 JSON 文件；只解析 stdout 并检查命令退出码。 |
| 配置/命令混用 | 本 skill 统一使用 `frcli11`、`FRCLI11_*`、`~/.frcli11/`；不要混入其他 CLI 的配置或环境变量。 |

## 9. 开发与验证入口

本仓库的源码是唯一实现：`src/frcli11/`。协议/路由逆向与覆盖台账在 `docs/逆向/`，实机记录在 `docs/验证/`，回归测试在 `tests/`。修改命令参数时同步 `frcli11 <组> --help` 与本文；改协议后先跑：

```bash
PYTHONPATH=src python3 -m pytest tests/ -q
```

端到端实机只做只读验证；写测试用临时新建对象并在结束后清理。
