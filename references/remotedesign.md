# FineReport V11 远程设计协议（frcli11 实测口径）

本文件对应 `src/frcli11/remotedesign.py`、`jser.py`、`rdcrypto.py`。协议基线来自 FineReport V11（一次实测为服务端 11.0.28 + Designer 11.5.18）；**不同 V11 小版本可能调整握手或版本字段**，先看目标服务的 `system version` 与 `/main/version`，再以目标环境的服务端/Designer JAR（`WorkspaceHttpConnector`、`FunctionalHttpRequest`）复核，不要套用旧版或关闭服务端校验。

## 1. V11 远程设计关键点

远程设计 `/verify` 必须带 `mainVersion`；缺省时 V11 服务端会返回 `[11300113] Main Version Not Match`。
此外 V11 的 `/channel` 从 **HTTP 请求头** 取调用者身份，不能只把用户名/token 放在序列化元数据里。

## 2. 握手流程

1. `POST {workspace}/decision/remote/design/check` → `data` 含 `transmissionEncryption`（2=AES，3=SM4）、`frontSeed`、`frontSM4Key` 等；密码按 `rdcrypto.encrypt_password` 加密。
2. `GET/POST {workspace}/decision/remote/design/main/version` → `{"data":"11"}`。客户端必须核对主版本是 `11`，不能把 10 或未知版本当作 V11。
3. `POST {workspace}/decision/remote/design/verify`（表单）：
   - `username`
   - `password`（按第 1 步加密）
   - `mainVersion=11`
   - `designerJarVersion` 可选，只用于服务端连接记录；客户端不写死本地版本。若目标服务需要，设置环境变量 `FRCLI11_DESIGNER_VERSION=<目标 Designer 版本>` 后自动带上
   → `data` 为远程设计 JWT。
4. `POST {workspace}/decision/remote/design/channel`：
   - body：`gzip(InvocationPack + HashMap metadata)`（沿用既有 Java 序列化布局；本次 11.0.28 实测接受，其他小版本若拒绝需按对应服务端类复核）
   - Header：`Content-Type: application/octet-stream`、`username: <URL 编码用户名>`、`token: <URL 编码 JWT>`
   - 返回：`gzip(ResultSerializer Marker)`，解压后读 `objectBytes` / `exception`。

`POST {workspace}/decision/remote/design/service` 可用 `username`+加密密码+`mainVersion=11` 取服务清单；也可以只读本地 `rpc_services.py`。

## 3. V11 数据集预览

`report preview` 调用远程设计 RPC：

`com.fr.data.operator.DataOperatorProvider.previewTableData(TableData, Map, int)`

第一个参数是一份由 V11 **服务端同版本 JAR** 中的 `DBTableData(NameDatabaseConnection, sql)` 生成的 JDK 序列化骨架；旧版或不匹配版本的固定骨架在 V11 会反序列化为不完整对象并被服务端拒绝/空指针。随包骨架是 11.0.x 的基线；目标服务的小版本不同且预览报 `InvalidClassException`/空指针时，必须用**目标服务端**的 JAR 重新生成（Designer 客户端 JAR 可能与服务端不同），运行时只替换连接名和 SQL 两个 marker（`@@FRCLI_CONN@@` / `@@FRCLI_SQL@@`）。

不同部署方式（安装器 vs WAR/Tomcat）的 JAR 路径也不同。`GenDatasetSkeleton.java` 的 classpath 要指向目标服务端实际 `webapps/webroot/WEB-INF/lib/*`（或等价的 `WEB-INF/lib`）。

复现：

```bash
FR_HOME="$FINEREPORT_HOME"
javac -nowarn -cp "$FR_HOME/webapps/webroot/WEB-INF/lib/*" -d /tmp/fr11gen tools/GenDatasetSkeleton.java
java -cp "/tmp/fr11gen:$FR_HOME/webapps/webroot/WEB-INF/lib/*" GenDatasetSkeleton
# 把输出 Base64 填入 src/frcli11/dataset_preview.py 的 _TABLE_DATA_SKELETON
```

## 4. 安全边界

- 远程设计 JWT 能调用的方法取决于服务端 `/service` 清单；客户端 `rpc.py` 的 `POLICY` 是额外的白名单，不是服务端替代品。
- 模板写前占用锁、备份并回读校验；写范围由 `FRCLI11_WRITE_SCOPE` 限定，未设置时拒绝（`--any-path` 是一次显式放行）。
- 不修改或绕过服务端版本校验、权限校验与模板锁。
