# V11 远程设计 RPC 服务台账

来源：一次目标服务（11.0.28）实时 `/decision/remote/design/service` 返回的 44 个服务，签名由当时的 V11 安装包 JAR 经 `javap -p` 反解。**不同 V11 小版本和插件组合会多/少服务与方法**；换环境以 `frcli11 rpc services` 的实时清单为准，并按目标安装包重新生成签名（见 `docs/逆向/README.md`）。
标注 read/write/deny 的是客户端策略；write 还需写范围与 `--yes`，deny 永不调用。

| 策略 | 方法数 |
| --- | ---: |
| read | 115 |
| write | 19 |
| deny | 74 |

## 服务清单

### `com.fr.analysis.cloud.solid.SolidRecordExecutor`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-core-11.0.jar`；类型：interface；方法数：10
- `deny` `java.lang.String feedBackTask(java.lang.String)`
- `deny` `void saveByManual(java.lang.String)`
- `deny` `void deleteSolidFile()`
- `deny` `void unlockSolidFile()`
- `deny` `void restart()`
- `deny` `void clean()`
- `deny` `void addRecordTask(com.fr.analysis.cloud.solid.SolidRecordTask)`
- `deny` `void removeRecordTask(java.lang.String)`
- `read` `boolean checkRecordTaskExist(java.lang.String)`
- `read` `java.util.Collection<com.fr.analysis.cloud.solid.SolidRecordTask> getRecordTask()`

### `com.fr.base.io.FileAssistUtilsOperator`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-core-11.0.jar`；类型：interface；方法数：1
- `write` `boolean moveToTrash(java.lang.String)`

### `com.fr.base.operator.MarketApiOperator`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-core-11.0.jar`；类型：interface；方法数：1
- `deny` `com.fr.base.top.MarketServiceToken getToken()`

### `com.fr.base.operator.common.CommonOperator`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-core-11.0.jar`；类型：interface；方法数：20
- `deny` `java.lang.String pluginServiceAction(java.lang.String, java.lang.String)`
- `deny` `void pluginServiceStart(java.lang.String)`
- `deny` `com.fr.stable.JavaCompileInfo compile(java.lang.String)`
- `read` `java.lang.String getLicenseName()`
- `read` `boolean hasPluginServiceStarted(java.lang.String)`
- `read` `java.lang.String[] loadREUFile()`
- `deny` `boolean installREUFile(java.io.File)`
- `deny` `boolean removeREUFilesByName(java.lang.String)`
- `read` `java.lang.String getSharePath()`
- `read` `com.fr.json.JSONArray getPluginStatus()`
- `read` `java.lang.String getDefaultSolutionTip()`
- `read` `java.lang.String getWebRootPath()`
- `deny` `boolean writeSvgFile(com.fr.stable.SvgProvider)`
- `read` `java.lang.String[] readPathSvgFiles(java.lang.String)`
- `write` `void unlockTemplate(java.lang.String)`
- `read` `boolean fileLocked(java.lang.String)`
- `read` `java.lang.String getAppName()`
- `read` `java.lang.String getContextName()`
- `read` `java.lang.String getDesignerVersion()`
- `read` `boolean isWarDeploy()`

### `com.fr.base.operator.org.OrganizationOperator`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-core-11.0.jar`；类型：interface；方法数：4
- `read` `java.lang.String[] getRoleGroup()`
- `deny` `java.util.Map<java.lang.String, java.lang.String> getAllRoles4Desensitization()`
- `read` `java.lang.String[] getConnectionGroup()`
- `read` `boolean canAccess(java.lang.String)`

### `com.fr.base.rpc.encrypt.EncryptOperator`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-report-engine-11.0.jar`；类型：interface；方法数：1
- `deny` `java.lang.String readKey()`

### `com.fr.cluster.engine.rpc.remote.ClusterOperator`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-core-11.0.jar`；类型：interface；方法数：1
- `read` `boolean isCluster()`

### `com.fr.config.dao.CommitHelper`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-core-11.0.jar`；类型：interface；方法数：1
- `deny` `boolean commit(java.util.List)`

### `com.fr.config.dao.DataFetcher`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-core-11.0.jar`；类型：interface；方法数：1
- `read` `java.util.List<T> getConfig(java.lang.Class, java.lang.String)`

### `com.fr.data.operator.DataOperatorProvider`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-core-11.0.jar`；类型：interface；方法数：20
- `read` `boolean testConnection(com.fr.data.impl.Connection)`
- `read` `void validateConnectionSettings(com.fr.data.impl.Connection)`
- `read` `void testConnectionWithException(com.fr.data.impl.Connection)`
- `read` `java.lang.String[] getTableSchema(com.fr.data.impl.Connection)`
- `read` `java.lang.String[] getTableSummary(com.fr.data.impl.Connection, java.lang.String...)`
- `read` `java.util.List<com.fr.data.core.db.TableProcedure[]> getProcedures(com.fr.data.impl.Connection, java.lang.String[], boolean, boolean)`
- `read` `com.fr.data.core.db.TableProcedure[] getTableProcedure(com.fr.data.impl.Connection, java.lang.String, java.lang.String)`
- `read` `com.fr.data.impl.EmbeddedTableData previewTableData(com.fr.base.TableData, java.util.Map, int)`
- `read` `com.fr.base.TableData previewTableData(com.fr.base.TableData, java.util.Map, int, int, java.lang.String[], int[])`
- `read` `com.fr.stable.ParameterProvider[] getTableDataParameters(com.fr.base.TableData)`
- `read` `com.fr.stable.ParameterProvider[][] getTotalTableDataParameters(java.util.List)`
- `read` `com.fr.stable.ParameterProvider[] getStoreProcedureParameters(com.fr.data.impl.storeproc.StoreProcedure)`
- `read` `com.fr.data.impl.EmbeddedTableData previewTableData(com.fr.data.TableDataSource, java.lang.Object, java.util.Map, int)`
- `read` `com.fr.data.impl.EmbeddedTableData previewTableData(com.fr.data.TableDataSource, java.lang.Object, java.util.Map, int, int, java.lang.String[], int[])`
- `read` `java.lang.String[] getColumns(java.lang.String, java.lang.String, java.lang.String)`
- `read` `java.lang.String getProcedureText(java.lang.String, java.lang.String)`
- `read` `com.fr.base.StoreProcedureParameter[] getStoreProcedureDeclarationParameters(java.lang.String, java.lang.String, java.lang.String)`
- `read` `com.fr.data.impl.storeproc.ProcedureDataModel[] previewProcedureDataModel(com.fr.data.impl.storeproc.StoreProcedure, java.util.Map, int)`
- `read` `com.fr.data.impl.NameDataModel[] previewMultiResultTableData(com.fr.data.MultiResultTableData, java.util.Map, int)`
- `read` `com.fr.data.core.db.dialect.base.key.check.DataBaseDetail getDataBaseDetail(com.fr.data.impl.Connection, boolean)`

### `com.fr.esd.core.remote.ESDConfigEventOperator`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-core-11.0.jar`；类型：interface；方法数：2
- `deny` `void fire(java.lang.String, byte[])`
- `deny` `void fire(com.fr.esd.event.StrategyEvent, com.fr.esd.event.DSMapping...)`

### `com.fr.file.ConnectionOperator`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-core-11.0.jar`；类型：interface；方法数：2
- `deny` `boolean saveConnection(java.util.List)`
- `deny` `boolean saveConnection(java.util.List, java.util.List)`

### `com.fr.file.TableDataOperator`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-core-11.0.jar`；类型：interface；方法数：2
- `deny` `boolean saveTableData(java.util.List)`
- `deny` `boolean saveTableData(java.util.List, java.util.List)`

### `com.fr.file.filetree.FileNodes`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-core-11.0.jar`；类型：interface；方法数：12
- `read` `java.lang.String[] getSupportedTypes()`
- `read` `com.fr.file.filetree.FileNode[] list(java.lang.String)`
- `read` `com.fr.file.filetree.FileNode[] list(java.lang.String, boolean)`
- `read` `com.fr.file.filetree.FileNode[] listWebRootFile(java.lang.String)`
- `read` `com.fr.file.filetree.FileNode[] list(java.lang.String, com.fr.base.extension.FileExtension)`
- `read` `com.fr.file.filetree.FileNode[] list(java.lang.String, com.fr.base.extension.FileExtension[])`
- `read` `com.fr.file.filetree.FileNode[] list(java.lang.String, com.fr.base.extension.FileExtension, boolean)`
- `read` `com.fr.file.filetree.FileNode[] list(java.lang.String, com.fr.base.extension.FileExtension[], boolean)`
- `read` `com.fr.file.filetree.FileNode[] list(java.lang.String, com.fr.base.extension.FileExtension[], boolean, boolean)`
- `read` `com.fr.file.filetree.FileNode[] list(java.lang.String, com.fr.base.extension.FileExtension[], boolean, boolean, boolean)`
- `read` `com.fr.file.filetree.FileNode[] filterFiles(java.lang.String, java.lang.String, com.fr.base.extension.FileExtension[], boolean)`
- `read` `com.fr.file.filetree.FileNode[] filterFiles(java.lang.String, java.lang.String, com.fr.base.extension.FileExtension[], boolean, boolean)`

### `com.fr.form.share.ShareComponentOperator`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-report-engine-11.0.jar`；类型：interface；方法数：4
- `write` `java.lang.String[] cacheComponents(com.fr.form.share.Group)`
- `deny` `boolean installComponent(com.fr.form.share.Group, java.lang.String, byte[])`
- `deny` `boolean removeComponent(com.fr.form.share.Group, java.lang.String)`
- `read` `java.lang.String getSharePath()`

### `com.fr.form.share.ShareEmbeddedConverter`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-report-engine-11.0.jar`；类型：interface；方法数：1
- `read` `java.util.Map<java.lang.String, com.fr.base.TableData> convertToEmbeddedTableData(com.fr.data.TableDataSource, java.util.Map)`

### `com.fr.general.build.BuildInfoOperator`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-core-11.0.jar`；类型：interface；方法数：1
- `read` `java.util.List<com.fr.general.build.BuildInfo> getBuildInfos()`

### `com.fr.nx.shadow.metric.proxy.SCRemoteMetricProxy`

- 来源 JAR：`webapps/webroot/WEB-INF/plugins/plugin-com.fr.plugin.assistant-1.3.0/fr-plugin-template-assistant-1.3.0.jar`；类型：interface；方法数：1
- `deny` `void focusPoint(java.lang.String, com.fr.intelli.record.Original, java.lang.String, java.io.Serializable)`

### `com.fr.nx.shadow.runtime.SCRuntimeManager`

- 来源 JAR：`webapps/webroot/WEB-INF/plugins/plugin-com.fr.plugin.assistant-1.3.0/fr-plugin-template-assistant-1.3.0.jar`；类型：interface；方法数：6
- `read` `java.util.List<com.fr.nx.shadow.record.SCRecord> getOptimizeRecords(java.lang.String)`
- `read` `java.util.List<com.fr.nx.shadow.record.SCRecord> getGlobalOptimizeRecords()`
- `deny` `int dispatchAll(java.lang.String, com.fr.nx.shadow.runtime.trigger.event.SCTriggerEvent)`
- `deny` `void dispatchTask(java.lang.Class, com.fr.nx.shadow.runtime.trigger.event.SCTriggerEvent)`
- `read` `java.lang.Object getRuntimeState(java.lang.String, java.lang.String)`
- `read` `java.lang.Object getGlobalRuntimeState(java.lang.String)`

### `com.fr.plugin.cloud.analytics.collect.rpc.RPCDataCollector`

- 来源 JAR：`webapps/webroot/WEB-INF/plugins/plugin-com.fr.plugin.cloud.analytics.v11-3.37.31/fr-plugin-cloud-analytics-3.37.31.jar`；类型：interface；方法数：1
- `deny` `void submit(T)`

### `com.fr.plugin.cloud.analytics.collect.rpc.ReuseResourceService`

- 来源 JAR：`webapps/webroot/WEB-INF/plugins/plugin-com.fr.plugin.cloud.analytics.v11-3.37.31/fr-plugin-cloud-analytics-3.37.31.jar`；类型：interface；方法数：1
- `deny` `com.fr.plugin.cloud.analytics.collect.rpc.ReuseResourceService$ReuseCollectBean collect()`

### `com.fr.plugin.cloud.analytics.designer.workspace.WorkspaceInfoProvider`

- 来源 JAR：`webapps/webroot/WEB-INF/plugins/plugin-com.fr.plugin.cloud.analytics.v11-3.37.31/fr-plugin-cloud-analytics-3.37.31.jar`；类型：interface；方法数：1
- `read` `java.util.Map<java.lang.String, java.lang.String> getWorkspaceInfo()`

### `com.fr.plugin.feishu.server.rpc.FeiShuRPCOperator`

- 来源 JAR：`plugins/plugin-com.fr.plugin.feishu.v11-11.5.05/fr-plugin-feishu-11.5.05.jar`；类型：interface；方法数：1
- `read` `java.util.List<? extends com.fr.plugin.mobile.base.oa.bean.BaseAgent<?>> getAgents()`

### `com.fr.plugin.weixin.server.rpc.WeiXinRPCOperator`

- 来源 JAR：`plugins/plugin-com.fr.plugin.weixin.v11-11.0.97/fr-plugin-weixin-11.0.97.jar`；类型：interface；方法数：1
- `read` `java.util.List<? extends com.fr.plugin.mobile.base.oa.bean.BaseAgent<?>> getAgents()`

### `com.fr.report.lock.LockInfoOperator`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-report-engine-11.0.jar`；类型：interface；方法数：8
- `read` `boolean isTplLocked(java.lang.String)`
- `read` `boolean isTplUnLocked(java.lang.String)`
- `read` `boolean isUnLockable()`
- `deny` `java.lang.String[] lockTemplates(java.lang.String[])`
- `deny` `boolean unLockTpl(java.lang.String)`
- `read` `boolean isConsistentLock(java.lang.String)`
- `deny` `boolean consistentCheckAndLockIfNecessary(java.lang.String)`
- `read` `com.fr.workspace.base.UserInfo getUserInfo(java.lang.String)`

### `com.fr.security.encryption.storage.StorageTransfer`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-cbb-11.0.jar`；类型：interface；方法数：7
- `deny` `java.lang.String encrypt(java.lang.String)`
- `deny` `java.lang.String decrypt(java.lang.String)`
- `deny` `java.lang.String encrypt(java.lang.String, java.lang.String)`
- `deny` `java.lang.String decrypt(java.lang.String, java.lang.String)`
- `deny` `void setCurrentEncryptionMode(com.fr.security.encryption.mode.EncryptionMode)`
- `read` `com.fr.security.encryption.mode.EncryptionMode getCurrentEncryptionMode()`
- `deny` `com.fr.security.encryption.SecurityKeys getCurrentSecurityKeys()`

### `com.fr.workspace.engine.client.heartbeart.WorkspaceHeartbeat`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-core-11.0.jar`；类型：interface；方法数：6
- `deny` `void start()`
- `deny` `void stop()`
- `read` `int getInterval()`
- `deny` `void beat(com.fr.workspace.connect.WorkspaceConnection)`
- `deny` `com.fr.workspace.engine.client.heartbeart.WorkSpaceHeartbeatStatus statefulBeat(com.fr.workspace.connect.WorkspaceConnection)`
- `deny` `void close(com.fr.workspace.connect.WorkspaceConnection)`

### `com.fr.workspace.resource.WorkResource`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-core-11.0.jar`；类型：interface；方法数：15
- `read` `byte[] readFully(java.lang.String)`
- `read` `java.io.InputStream openStream(java.lang.String)`
- `write` `void write(java.lang.String, byte[])`
- `write` `void writeOrThrow(java.lang.String, byte[])`
- `write` `boolean createFile(java.lang.String)`
- `write` `boolean createDirectory(java.lang.String)`
- `write` `boolean delete(java.lang.String)`
- `write` `boolean rename(java.lang.String, java.lang.String)`
- `read` `boolean exist(java.lang.String)`
- `read` `java.lang.String[] list(java.lang.String)`
- `read` `java.lang.String[] list(java.lang.String, com.fr.stable.Filter)`
- `read` `boolean isDirectory(java.lang.String)`
- `read` `long lastModified(java.lang.String)`
- `read` `long length(java.lang.String)`
- `write` `void save(java.lang.String, java.lang.String, byte[])`

### `com.fr.workspace.server.authority.AuthorityOperator`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-report-engine-11.0.jar`；类型：interface；方法数：7
- `read` `com.fr.report.DesignAuthority[] getAuthorities(java.lang.String)`
- `read` `com.fr.report.DesignAuthority[] getCustomRoleAuthorities()`
- `read` `com.fr.report.DesignAuthority[] getUserAuthorities()`
- `read` `boolean hasAuthority(java.lang.String)`
- `read` `com.fr.report.DesignAuthority[] getAuthorities()`
- `deny` `boolean updateAuthorities(com.fr.report.DesignAuthority[])`
- `read` `com.fr.stable.query.data.DataList<com.fr.report.data.RemoteDesignAuthority> findWithTotalCount(com.fr.stable.query.condition.QueryCondition)`

### `com.fr.workspace.server.authority.decision.DecisionOperator`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-report-engine-11.0.jar`；类型：interface；方法数：6
- `read` `java.util.Collection<com.fr.workspace.server.authority.RemoteDesignMember> getMembers(java.lang.String, java.lang.String)`
- `read` `java.util.Collection<com.fr.workspace.server.authority.RemoteDesignMember> getMembers(java.lang.String, java.lang.String, int, int)`
- `read` `java.util.Collection<com.fr.workspace.server.authority.RemoteDesignMember> getCustoms(java.lang.String, java.lang.String)`
- `read` `java.util.Collection<com.fr.workspace.server.authority.RemoteDesignMember> getCustoms(java.lang.String, java.lang.String, int, int)`
- `read` `java.lang.String getUserIdByName(java.lang.String)`
- `read` `boolean isRoot(java.lang.String)`

### `com.fr.workspace.server.authority.user.UserAuthority`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-report-engine-11.0.jar`；类型：interface；方法数：3
- `read` `java.util.Set<java.lang.String> getAuthServerDataSetNames()`
- `read` `java.util.Set<java.lang.String> getAuthConnectionNames()`
- `read` `java.util.Map<java.lang.String, java.util.Set<java.lang.String>> getAuthServerDataSetAndConnectionNames()`

### `com.fr.workspace.server.check.TemplateChecker`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-report-engine-11.0.jar`；类型：interface；方法数：1
- `read` `java.util.Set<java.lang.String> checkFont(java.lang.String)`

### `com.fr.workspace.server.check.VersionInfoOperator`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-report-engine-11.0.jar`；类型：interface；方法数：1
- `read` `java.lang.String getFullBuildNO()`

### `com.fr.workspace.server.connection.DBConnectAuth`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-report-engine-11.0.jar`；类型：interface；方法数：1
- `read` `java.util.Collection<java.lang.String> getNoAuthConnections()`

### `com.fr.workspace.server.database.DataBaseTypeOperator`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-report-engine-11.0.jar`；类型：interface；方法数：2
- `deny` `boolean limitDatabaseType()`
- `read` `java.util.List<java.lang.String> getSupportedDatabaseTypes()`

### `com.fr.workspace.server.exporter.TemplateExportOperator`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-report-engine-11.0.jar`；类型：interface；方法数：5
- `read` `byte[] export(com.fr.io.exporter.ExporterKey, com.fr.io.exporter.DesignExportType, java.io.OutputStream, java.lang.String, java.util.Map)`
- `read` `byte[] exportFormAsImageData(java.lang.String)`
- `read` `byte[] exportWorkBookAsImageData(java.lang.String)`
- `read` `byte[] imageToByteData(java.awt.image.BufferedImage)`
- `read` `java.awt.image.BufferedImage byteDataToImage(byte[])`

### `com.fr.workspace.server.lock.TplOperator`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-report-engine-11.0.jar`；类型：interface；方法数：7
- `write` `byte[] readAndLockFile(java.lang.String)`
- `write` `boolean closeAndFreeFile(java.lang.String)`
- `write` `boolean rename(java.lang.String, java.lang.String)`
- `write` `boolean saveAs(java.lang.String)`
- `write` `boolean delete(java.lang.String)`
- `write` `boolean userOut(java.lang.String)`
- `write` `boolean userIn(java.lang.String)`

### `com.fr.workspace.server.lock.editlock.EditLockOperator`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-report-engine-11.0.jar`；类型：interface；方法数：3
- `write` `boolean lock(com.fr.report.LockItem)`
- `write` `boolean unlock(com.fr.report.LockItem)`
- `read` `boolean isLocked(com.fr.report.LockItem)`

### `com.fr.workspace.server.socket.SocketInfoOperator`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-report-engine-11.0.jar`；类型：interface；方法数：2
- `read` `java.lang.Integer[] getPort()`
- `read` `boolean isUseJavaxWebsocket()`

### `com.fr.workspace.server.socket.SocketVerifierOperator`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-report-engine-11.0.jar`；类型：interface；方法数：1
- `deny` `com.fr.workspace.server.socket.SocketIOVerifier getVerifier(java.lang.String)`

### `com.fr.workspace.server.theme.ThemedCellBorderFeature`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-report-engine-11.0.jar`；类型：interface；方法数：1
- `read` `boolean isSupport()`

### `com.fr.workspace.server.vcs.VcsOperator`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-report-engine-11.0.jar`；类型：interface；方法数：30
- `read` `java.util.List<com.fr.report.entity.VcsEntity> getVersions(java.lang.String)`
- `read` `java.util.List<com.fr.report.entity.VcsEntity> getFilterVersions(java.lang.String, java.util.Date, java.util.Date, java.lang.String)`
- `read` `com.fr.report.entity.VcsEntity getFileVersionByIndexAndUsername(java.lang.String, java.lang.String, int)`
- `read` `com.fr.report.entity.VcsEntity getFileVersionByIndex(java.lang.String, int)`
- `read` `com.fr.report.entity.VcsEntity getFileVersion(java.lang.String, int)`
- `deny` `void updateVersion(com.fr.report.entity.VcsEntity)`
- `deny` `com.fr.report.entity.VcsEntity saveVersion(java.lang.String, java.lang.String, java.lang.String)`
- `deny` `com.fr.report.entity.VcsEntity saveVersion(java.lang.String, java.lang.String, java.lang.String, int)`
- `deny` `com.fr.report.entity.VcsEntity saveVersion(java.lang.String, java.lang.String, java.lang.String, int, boolean)`
- `deny` `com.fr.report.entity.VcsEntity saveVersionFromCache(java.lang.String, java.lang.String, java.lang.String, int)`
- `deny` `com.fr.report.entity.VcsEntity saveVersionFromCache(java.lang.String, java.lang.String, java.lang.String, int, boolean)`
- `deny` `void cleanVcsEntities(int)`
- `deny` `void cleanRecycleEntities(int)`
- `deny` `com.fr.report.entity.VcsEntity autoSave(java.lang.String, java.lang.String, java.lang.String, int, byte[], boolean)`
- `deny` `void rollbackTo(com.fr.report.entity.VcsEntity)`
- `read` `java.lang.String getFileOfFileVersion(java.lang.String, int)`
- `read` `java.lang.String getFileOfCurrent(java.lang.String)`
- `deny` `void deleteVersion(java.lang.String, int)`
- `deny` `void moveVscFolder()`
- `deny` `boolean gc()`
- `deny` `long immediatelyGc()`
- `deny` `boolean isLegacyMode()`
- `deny` `java.util.List<com.fr.report.entity.VcsEntity> getRecycleEntities()`
- `deny` `void recycleVersion(java.lang.String, java.lang.String)`
- `deny` `com.fr.workspace.server.vcs.v2.VcsTaskResult restoreVersion(java.lang.String)`
- `deny` `com.fr.workspace.server.vcs.v2.VcsTaskResult deleteVersionForRecycle(java.lang.String)`
- `read` `java.lang.String getFileOfFileVersion(java.lang.String, int, java.lang.String)`
- `deny` `java.util.List<com.fr.report.entity.VcsEntity> getEveryVersion()`
- `deny` `com.fr.workspace.server.vcs.v2.VcsTaskResult deleteVersion(java.lang.String, int, com.fr.report.entity.VcsEntity$CommitType)`
- `deny` `com.fr.workspace.server.vcs.v2.VcsTaskResult renameVersion(com.fr.report.entity.VcsEntity, java.lang.String)`

### `com.fr.workspace.server.vcs.v2.move.VcsMoveOperator`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-report-engine-11.0.jar`；类型：interface；方法数：3
- `read` `java.util.List<com.fr.file.filetree.FileNode> getAllFileNodeToMove()`
- `deny` `com.fr.workspace.server.vcs.v2.VcsTaskResult moveEntity(java.lang.String, com.fr.workspace.server.vcs.v2.move.VcsMoveStrategy)`
- `deny` `void updateOperator()`

### `com.fr.workspace.server.vcs.v2.scheduler.VcsAutoCleanOperator`

- 来源 JAR：`webapps/webroot/WEB-INF/lib/fine-report-engine-11.0.jar`；类型：interface；方法数：3
- `deny` `void addOrUpdateVcsAutoCleanJob(java.lang.String, int, java.lang.Class)`
- `deny` `void stopVcsAutoCleanJob(java.lang.String)`
- `read` `boolean isSupport()`
