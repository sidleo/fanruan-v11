# 远程设计 RPC 服务清单（FineReport V11 实测）

随包基线来自一次实测目标服务返回的 44 个服务类、208 个方法（由对应 V11 安装包反解签名）。**不同 V11 小版本和插件组合会多/少服务和方法**；实际以 `frcli11 rpc services` 的线上清单为准，签名不一致时按目标安装包用 `python -m frcli11.rpc_catalog --home <目标安装目录> --services <实时清单.json> -o src/frcli11/rpc_services.py` 重新生成。完整签名与逐方法客户端策略见
[V11 RPC 服务台账](../docs/逆向/v11-rpc-ledger.md)。

> 策略只是客户端边界，**不等于服务端权限**。`read` 直接调用；`write` 需 `--yes` + 写范围；`deny` 永远拒绝。

| 服务类 | 方法数 | 主要用途 |
| --- | ---: | --- |
| `com.fr.analysis.cloud.solid.SolidRecordExecutor` | 10 |  |
| `com.fr.base.io.FileAssistUtilsOperator` | 1 | 文件移入回收站 |
| `com.fr.base.operator.MarketApiOperator` | 1 |  |
| `com.fr.base.operator.common.CommonOperator` | 20 |  |
| `com.fr.base.operator.org.OrganizationOperator` | 4 |  |
| `com.fr.base.rpc.encrypt.EncryptOperator` | 1 |  |
| `com.fr.cluster.engine.rpc.remote.ClusterOperator` | 1 |  |
| `com.fr.config.dao.CommitHelper` | 1 |  |
| `com.fr.config.dao.DataFetcher` | 1 |  |
| `com.fr.data.operator.DataOperatorProvider` | 20 | 数据集连接测试与预览 |
| `com.fr.esd.core.remote.ESDConfigEventOperator` | 2 |  |
| `com.fr.file.ConnectionOperator` | 2 |  |
| `com.fr.file.TableDataOperator` | 2 |  |
| `com.fr.file.filetree.FileNodes` | 12 |  |
| `com.fr.form.share.ShareComponentOperator` | 4 |  |
| `com.fr.form.share.ShareEmbeddedConverter` | 1 |  |
| `com.fr.general.build.BuildInfoOperator` | 1 |  |
| `com.fr.nx.shadow.metric.proxy.SCRemoteMetricProxy` | 1 |  |
| `com.fr.nx.shadow.runtime.SCRuntimeManager` | 6 |  |
| `com.fr.plugin.cloud.analytics.collect.rpc.RPCDataCollector` | 1 |  |
| `com.fr.plugin.cloud.analytics.collect.rpc.ReuseResourceService` | 1 |  |
| `com.fr.plugin.cloud.analytics.designer.workspace.WorkspaceInfoProvider` | 1 |  |
| `com.fr.plugin.feishu.server.rpc.FeiShuRPCOperator` | 1 |  |
| `com.fr.plugin.weixin.server.rpc.WeiXinRPCOperator` | 1 |  |
| `com.fr.report.lock.LockInfoOperator` | 8 |  |
| `com.fr.security.encryption.storage.StorageTransfer` | 7 |  |
| `com.fr.workspace.engine.client.heartbeart.WorkspaceHeartbeat` | 6 |  |
| `com.fr.workspace.resource.WorkResource` | 15 | 远程工作区文件读写（模板下载/上传） |
| `com.fr.workspace.server.authority.AuthorityOperator` | 7 |  |
| `com.fr.workspace.server.authority.decision.DecisionOperator` | 6 |  |
| `com.fr.workspace.server.authority.user.UserAuthority` | 3 |  |
| `com.fr.workspace.server.check.TemplateChecker` | 1 | 模板检查/字体体检 |
| `com.fr.workspace.server.check.VersionInfoOperator` | 1 |  |
| `com.fr.workspace.server.connection.DBConnectAuth` | 1 |  |
| `com.fr.workspace.server.database.DataBaseTypeOperator` | 2 |  |
| `com.fr.workspace.server.exporter.TemplateExportOperator` | 5 | 服务端导出/图片渲染 |
| `com.fr.workspace.server.lock.TplOperator` | 7 | 模板占锁与回收站删除 |
| `com.fr.workspace.server.lock.editlock.EditLockOperator` | 3 |  |
| `com.fr.workspace.server.socket.SocketInfoOperator` | 2 |  |
| `com.fr.workspace.server.socket.SocketVerifierOperator` | 1 |  |
| `com.fr.workspace.server.theme.ThemedCellBorderFeature` | 1 |  |
| `com.fr.workspace.server.vcs.VcsOperator` | 30 | 模板版本历史 |
| `com.fr.workspace.server.vcs.v2.move.VcsMoveOperator` | 3 |  |
| `com.fr.workspace.server.vcs.v2.scheduler.VcsAutoCleanOperator` | 3 |  |
