# V11 REST 接口覆盖台账

来源：`docs/逆向/v11-rest-routes.json`（1456 条路径/方法组合）。由 `tools/build_coverage.py` 生成。

归类为**静态基线**，对应生成时的安装包和验证环境；其他 V11 小版本、插件清单或部署方式下，
路由、可达性与账号权限可能不同，换环境请重新提取路由、更新台账并按 `system version` 实测。
标为 integrated 的项需结合 `docs/验证/v11实测记录.md`；其他项不代表永远不做，而是当前版本未封装或未获得验证条件。

| 状态 | 数量 | 含义 |
| --- | ---: | --- |
| `not_integrated_plugin_optional` | 461 | 插件专属接口，按安装情况再接入 |
| `not_integrated_write_or_unknown` | 364 | 写/运维/清理/未验证方法，未开放 |
| `not_integrated_read_candidate` | 284 | 只读管理接口，待权限与参数确认 |
| `not_integrated_ui_internal` | 209 | 页面/UI/内部渲染通道 |
| `not_integrated_auth_plugin` | 89 | 登录、许可、插件安装等流程 |
| `integrated` | 40 | 已实现并在目标 V11 服务验证 |
| `implemented_unverified` | 9 | 已实现，待更高权限/非空数据验证 |

## 已实现与待验证接口

### integrated

- `POST /login` — `LoginResource#login`
- `GET /login/config` — `LoginResource#getLoginConfig`
- `GET /login/password/strategy` — `LoginResource#getLoginPasswordStrategy`
- `GET /login/password/waring/time` — `LoginResource#getPasswordWaringTime`
- `POST /remote/design/channel` — `RemoteDesignResource#onMessage`
- `POST /remote/design/check` — `RemoteDesignResource#check`
- `GET/POST /remote/design/main/version` — `RemoteDesignResource#getMainVersion`
- `GET/POST /remote/design/service` — `RemoteDesignResource#getServiceList`
- `POST /remote/design/verify` — `RemoteDesignResource#saferGetRemoteToken`
- `GET/HEAD /system/health` — `SystemResource#getSystemHealthStatus`
- `GET /system/version` — `SystemResource#getVersionInfo`
- `GET /v10/decision/modules` — `DecisionMgrResource#getDecisionMgrModule`
- `GET /v10/departments` — `DepartmentResource#searchDepartment`
- `GET /v10/entries` — `EntryResource#getEntries`
- `GET /v10/entries/all` — `EntryResource#getAllEntries`
- `GET /v10/entry/roots` — `EntryResource#getEntryRootNodes`
- `GET /v10/favorite/entry/list` — `FavoriteResource#showFavoriteEntry`
- `GET /v10/homepages` — `HomePageResource#getHomePages`
- `GET /v10/log/size` — `LogResource#refreshLogSize`
- `GET /v10/message/list` — `MessageResource#getMessages`
- `GET /v10/message/unread` — `MessageResource#getUnreadMessages`
- `GET /v10/posts` — `PositionResource#getPositions`
- `GET /v10/report/template/paras` — `ReportTemplateResource#getReportTemplateParas`
- `GET /v10/schedule/executing` — `ScheduleTaskResource#getExecutingTask`
- `GET /v10/schedule/info/executing` — `ScheduleTaskResource#getExecutingJobInfo`
- `GET /v10/schedule/record/list` — `ScheduleRecordResource#getScheduleRecord`
- `POST /v10/schedule/record/search` — `ScheduleRecordResource#searchScheduleRecord`
- `GET /v10/schedule/setting` — `ScheduleSettingsResource#getSettings`
- `GET /v10/schedule/task/log/details` — `ScheduleTaskLogResource#getDetailsById`
- `POST /v10/schedule/task/log/info` — `ScheduleTaskLogResource#getTaskLogInfo`
- `GET /v10/schedule/task/names` — `ScheduleTaskResource#changeScheduleState`
- `POST /v10/schedule/task/search` — `ScheduleTaskResource#searchScheduleTasks`
- `GET /v10/schedule/task/{taskName}/exists` — `ScheduleTaskResource#checkTaskExits`
- `GET /v10/serverdatasets` — `DataSetResource#getServerDataSets`
- `GET /v10/templates/all` — `ReportTemplateResource#getAllTemplateTreeNodes`
- `GET /v10/user/account` — `UserResource#getUserAccount`
- `GET /v10/user/language` — `UserResource#getUserLanguage`
- `GET /v10/user/roles` — `UserResource#getUserRoles`
- `POST /v10/users` — `UserResource#getAllUsers`
- `GET /v10/{datasetname}/datasetcolumns` — `DataSetResource#getDataSetColumns`

### implemented_unverified

- `DELETE /v10/attach/remove/{attachId}` — `AttachmentResource#removeAttach`
- `POST /v10/attach/upload` — `AttachmentResource#uploadAttach`
- `GET /v10/authority/config` — `AuthorityResource#getAuthorityConfig`
- `GET /v10/report/templates/all/authentication` — `ReportTemplateResource#getAuthenticatedTemplateTreeNodes`
- `POST /v10/schedule/task` — `ScheduleTaskResource#addTask`
- `PUT /v10/schedule/task` — `ScheduleTaskResource#updateTask`
- `POST /v10/schedule/task/deletes` — `ScheduleTaskResource#deleteTasksByIds`
- `POST /v10/schedule/task/{taskId}/once` — `ScheduleTaskResource#onceStartTask`
- `POST /v10/schedule/task/{taskId}/state` — `ScheduleTaskResource#changeScheduleState`

## 按控制器归类

| 控制器 | 总数 | 状态分布 |
| --- | ---: | --- |
| `com.fanruan.ops.subprocess.crash.server.controller.CMDController` | 4 | not_integrated_plugin_optional=4 |
| `com.fanruan.ops.subprocess.crash.server.controller.ConnectController` | 11 | not_integrated_plugin_optional=11 |
| `com.fanruan.ops.subprocess.crash.server.controller.DefaultController` | 2 | not_integrated_plugin_optional=2 |
| `com.fanruan.ops.subprocess.crash.server.controller.FDLWorkerDaemonController` | 1 | not_integrated_plugin_optional=1 |
| `com.fanruan.ops.subprocess.crash.server.controller.LoginController` | 2 | not_integrated_plugin_optional=2 |
| `com.fanruan.ops.subprocess.crash.server.controller.ResourceController` | 3 | not_integrated_plugin_optional=3 |
| `com.finebi.plugin.sentinel.BISentinelResource` | 11 | not_integrated_plugin_optional=11 |
| `com.fr.data.sentinel.web.resources.ReportSentinelResource` | 12 | not_integrated_plugin_optional=12 |
| `com.fr.data.sentinel.web.resources.ReportUserResource` | 4 | not_integrated_plugin_optional=4 |
| `com.fr.data.sentinel.web.resources.SentinelDebugResource` | 11 | not_integrated_plugin_optional=11 |
| `com.fr.data.sentinel.web.resources.SentinelTaskResource` | 44 | not_integrated_plugin_optional=44 |
| `com.fr.decision.esd.controller.cache.ESDCacheResource` | 14 | not_integrated_read_candidate=14 |
| `com.fr.decision.esd.controller.management.ESDAssistResource` | 1 | not_integrated_read_candidate=1 |
| `com.fr.decision.esd.controller.management.ESDManageResource` | 10 | not_integrated_read_candidate=6, not_integrated_write_or_unknown=4 |
| `com.fr.decision.esd.controller.predict.ESDPredictResource` | 4 | not_integrated_write_or_unknown=2, not_integrated_read_candidate=2 |
| `com.fr.decision.esd.controller.stat.ESDStatResource` | 13 | not_integrated_read_candidate=13 |
| `com.fr.decision.esd.controller.template.CacheTemplateResource` | 6 | not_integrated_read_candidate=3, not_integrated_write_or_unknown=3 |
| `com.fr.decision.esd.controller.template.RuntimeRecommendDetailResource` | 1 | not_integrated_read_candidate=1 |
| `com.fr.decision.esd.controller.template.RuntimeRecommendResource` | 1 | not_integrated_read_candidate=1 |
| `com.fr.decision.esd.controller.template.SystemRecommendDetailResource` | 5 | not_integrated_read_candidate=3, not_integrated_write_or_unknown=2 |
| `com.fr.decision.esd.controller.template.SystemRecommendResource` | 6 | not_integrated_read_candidate=6 |
| `com.fr.decision.extension.report.api.check.ReportCheckResource` | 1 | not_integrated_write_or_unknown=1 |
| `com.fr.decision.extension.report.api.entry.ReportEntryResource` | 1 | not_integrated_read_candidate=1 |
| `com.fr.decision.extension.report.api.entry.ReportLabelResource` | 2 | not_integrated_write_or_unknown=2 |
| `com.fr.decision.extension.report.api.entry.TemplateResource` | 3 | not_integrated_write_or_unknown=3 |
| `com.fr.decision.extension.report.api.export.ExportCheckResource` | 1 | not_integrated_write_or_unknown=1 |
| `com.fr.decision.extension.report.api.memory.ReportMemoryControlResourceController` | 4 | not_integrated_read_candidate=3, not_integrated_write_or_unknown=1 |
| `com.fr.decision.extension.report.api.prewarning.ReportPrewarningResource` | 2 | not_integrated_read_candidate=2 |
| `com.fr.decision.extension.report.api.print.ReportPrintResource` | 2 | not_integrated_read_candidate=1, not_integrated_write_or_unknown=1 |
| `com.fr.decision.extension.report.api.remote.RemoteDesignResource` | 10 | not_integrated_write_or_unknown=5, integrated=5 |
| `com.fr.decision.extension.report.api.session.ReportSessionResource` | 2 | not_integrated_write_or_unknown=1, not_integrated_read_candidate=1 |
| `com.fr.decision.extension.report.api.template.ReportTemplateResource` | 5 | integrated=2, not_integrated_read_candidate=1, not_integrated_write_or_unknown=1, implemented_unverified=1 |
| `com.fr.decision.extension.report.api.template.TemplateRestrictionResource` | 4 | not_integrated_read_candidate=2, not_integrated_write_or_unknown=2 |
| `com.fr.decision.extension.report.api.workflow.WorkflowCompatibleResource` | 2 | not_integrated_write_or_unknown=1, not_integrated_read_candidate=1 |
| `com.fr.decision.extension.report.api.workflow.WorkflowResource` | 5 | not_integrated_read_candidate=5 |
| `com.fr.nx.app.web.controller.NXController` | 60 | not_integrated_ui_internal=60 |
| `com.fr.plugin.app.reuse.web.controller.AppEncapsulationController` | 4 | not_integrated_plugin_optional=4 |
| `com.fr.plugin.app.reuse.web.controller.ConsanguinityController` | 1 | not_integrated_plugin_optional=1 |
| `com.fr.plugin.assistant.web.api.DetectResource` | 5 | not_integrated_plugin_optional=5 |
| `com.fr.plugin.cloud.analytics.sid.controller.SidResource` | 2 | not_integrated_plugin_optional=2 |
| `com.fr.plugin.cloud.analytics.web.controller.ActiveOnlineResource` | 2 | not_integrated_plugin_optional=2 |
| `com.fr.plugin.cloud.analytics.web.controller.CloudAnalyticsResource` | 18 | not_integrated_plugin_optional=18 |
| `com.fr.plugin.cloud.analytics.web.controller.CloudClusterResource` | 2 | not_integrated_plugin_optional=2 |
| `com.fr.plugin.cloud.analytics.web.controller.CloudConsumeResource` | 1 | not_integrated_plugin_optional=1 |
| `com.fr.plugin.cloud.analytics.web.controller.CloudFeatureResource` | 2 | not_integrated_plugin_optional=2 |
| `com.fr.plugin.cloud.analytics.web.controller.CloudFineMarkResource` | 2 | not_integrated_plugin_optional=2 |
| `com.fr.plugin.cloud.analytics.web.controller.CloudPopupResource` | 2 | not_integrated_plugin_optional=2 |
| `com.fr.plugin.cloud.analytics.web.controller.CloudSolidResource` | 12 | not_integrated_plugin_optional=12 |
| `com.fr.plugin.cloud.analytics.web.controller.CloudStaticResource` | 1 | not_integrated_plugin_optional=1 |
| `com.fr.plugin.config.visual.web.ConfigVisualController` | 3 | not_integrated_plugin_optional=3 |
| `com.fr.plugin.data.portal.controller.AnnouncementController` | 5 | not_integrated_plugin_optional=5 |
| `com.fr.plugin.data.portal.controller.AttachmentController` | 5 | not_integrated_plugin_optional=5 |
| `com.fr.plugin.data.portal.controller.BIWidgetController` | 5 | not_integrated_plugin_optional=5 |
| `com.fr.plugin.data.portal.controller.CptWidgetParseController` | 5 | not_integrated_plugin_optional=5 |
| `com.fr.plugin.data.portal.controller.CustomPortalController` | 4 | not_integrated_plugin_optional=4 |
| `com.fr.plugin.data.portal.controller.FrmWidgetParseController` | 5 | not_integrated_plugin_optional=5 |
| `com.fr.plugin.data.portal.controller.NormalContentController` | 4 | not_integrated_plugin_optional=4 |
| `com.fr.plugin.data.portal.controller.PortalController` | 15 | not_integrated_plugin_optional=15 |
| `com.fr.plugin.data.portal.controller.PortalMobileController` | 5 | not_integrated_plugin_optional=5 |
| `com.fr.plugin.data.portal.controller.PortalSessionController` | 2 | not_integrated_plugin_optional=2 |
| `com.fr.plugin.data.portal.controller.SearchController` | 2 | not_integrated_plugin_optional=2 |
| `com.fr.plugin.data.portal.controller.SystemLogController` | 3 | not_integrated_plugin_optional=3 |
| `com.fr.plugin.data.portal.controller.WidgetParseController` | 3 | not_integrated_plugin_optional=3 |
| `com.fr.plugin.db.json.controller.JSONParamController` | 1 | not_integrated_plugin_optional=1 |
| `com.fr.plugin.decision.superuser.controller.SuperUserController` | 4 | not_integrated_plugin_optional=4 |
| `com.fr.plugin.fontprovider.decision.controller.FontManagerResource` | 13 | not_integrated_plugin_optional=13 |
| `com.fr.plugin.fontprovider.decision.font.server.FontController` | 1 | not_integrated_plugin_optional=1 |
| `com.fr.plugin.mobile.web.server.handler.Html5GetConfigsHandler` | 1 | not_integrated_plugin_optional=1 |
| `com.fr.plugin.mobile.web.server.handler.Html5SetConfigsHandler` | 1 | not_integrated_plugin_optional=1 |
| `com.fr.plugin.mobile.web.server.handler.Html5SetJoinProductPlanHandler` | 1 | not_integrated_plugin_optional=1 |
| `com.fr.plugin.mobile.web.server.handler.bi.Html5BIVIewHandler` | 2 | not_integrated_plugin_optional=2 |
| `com.fr.plugin.mobile.web.server.handler.fs.HTML5GetInfoHandler` | 1 | not_integrated_plugin_optional=1 |
| `com.fr.plugin.mobile.web.server.handler.fs.Html5LoginHandler` | 1 | not_integrated_plugin_optional=1 |
| `com.fr.plugin.mobile.web.server.handler.light.Html5LightAppHandler` | 1 | not_integrated_plugin_optional=1 |
| `com.fr.plugin.mobile.web.server.handler.packagedApp.Html5CustomAppHandler` | 2 | not_integrated_plugin_optional=2 |
| `com.fr.plugin.mobile.web.server.handler.plugin.Html5PluginCheckHandler` | 1 | not_integrated_plugin_optional=1 |
| `com.fr.plugin.mobile.web.server.handler.plugin.Html5PluginEmbResourceHandler` | 1 | not_integrated_plugin_optional=1 |
| `com.fr.plugin.mobile.web.server.handler.plugin.PluginCheckHandler` | 1 | not_integrated_plugin_optional=1 |
| `com.fr.plugin.mobile.web.server.handler.view.Html5ScheduleHandler` | 1 | not_integrated_plugin_optional=1 |
| `com.fr.plugin.report.system.check.resource.NetworkCheckResource` | 19 | not_integrated_plugin_optional=19 |
| `com.fr.plugin.security.enhance.check.fr.resource.SystemCheckResource` | 3 | not_integrated_plugin_optional=3 |
| `com.fr.plugin.security.enhance.inspection.controller.InspectionController` | 9 | not_integrated_plugin_optional=9 |
| `com.fr.plugin.security.enhance.jspmonitor.controller.JspMonitorResource` | 18 | not_integrated_plugin_optional=18 |
| `com.fr.plugin.system.operation.check.fr.resource.SystemCheckResource` | 3 | not_integrated_plugin_optional=3 |
| `com.fr.plugin.system.operation.crash.client.controller.FineOperationResource` | 22 | not_integrated_plugin_optional=22 |
| `com.fr.plugin.system.operation.inspection.controller.InspectionController` | 8 | not_integrated_plugin_optional=8 |
| `com.fr.plugin.system.operation.inspection.controller.OpsInspectionController` | 1 | not_integrated_plugin_optional=1 |
| `com.fr.plugin.system.operation.ops.controller.config.AuthConfigController` | 6 | not_integrated_plugin_optional=6 |
| `com.fr.plugin.system.operation.ops.controller.config.ContainerLogController` | 2 | not_integrated_plugin_optional=2 |
| `com.fr.plugin.system.operation.ops.controller.ops.ClusterController` | 5 | not_integrated_plugin_optional=5 |
| `com.fr.plugin.system.operation.ops.controller.ops.ConfigVisualController` | 3 | not_integrated_plugin_optional=3 |
| `com.fr.plugin.system.operation.ops.controller.ops.FineOperationController` | 6 | not_integrated_plugin_optional=6 |
| `com.fr.plugin.system.operation.ops.controller.ops.OpsController` | 6 | not_integrated_plugin_optional=6 |
| `com.fr.plugin.system.operation.prometheus.controller.PromethusExporterResource` | 2 | not_integrated_plugin_optional=2 |
| `com.fr.plugin.system.operation.skywalking.SkywalkingBrowserTraceController` | 1 | not_integrated_plugin_optional=1 |
| `com.fr.plugin.transform.web.controller.DuchampTransformRequestService` | 5 | not_integrated_plugin_optional=5 |
| `com.fr.plugin.weixin.server.controller.WeiXinController` | 1 | not_integrated_plugin_optional=1 |
| `com.fr.plugin.wysiwyg.web.controller.DuchampComputeRequestService` | 9 | not_integrated_plugin_optional=9 |
| `com.fr.plugin.wysiwyg.web.controller.DuchampMobileRequestService` | 2 | not_integrated_plugin_optional=2 |
| `com.fr.plugin.wysiwyg.web.controller.DuchampOffScreenRequestService` | 10 | not_integrated_plugin_optional=10 |
| `com.fr.plugin.wysiwyg.web.controller.DuchampRequestService` | 23 | not_integrated_plugin_optional=23 |
| `com.fr.plugin.wysiwyg.web.controller.DuchampResourceRequestService` | 9 | not_integrated_plugin_optional=9 |
| `com.fr.plugin.wysiwyg.web.controller.DuchampReuseRequestService` | 17 | not_integrated_plugin_optional=17 |
| `com.fr.plugin.wysiwyg.web.controller.DuchampThemeRequestService` | 8 | not_integrated_plugin_optional=8 |
| `com.fr.plugin.wysiwyg.web.monitor.MonitorVideoService` | 5 | not_integrated_plugin_optional=5 |
| `com.fr.swift.http.RealtimeController` | 1 | not_integrated_write_or_unknown=1 |
| `com.fr.tolerance.service.AsyncEntryPreviewService` | 1 | not_integrated_read_candidate=1 |
| `com.fr.tolerance.service.AsyncFormFitIsolationService` | 33 | not_integrated_ui_internal=33 |
| `com.fr.tolerance.service.AsyncReportIsolationService` | 3 | not_integrated_ui_internal=3 |
| `com.fr.tolerance.service.CompatibleFormFitService` | 2 | not_integrated_ui_internal=2 |
| `com.fr.web.controller.AdaptiveController` | 31 | not_integrated_ui_internal=31 |
| `com.fr.web.controller.BatchExecutionControlService` | 3 | not_integrated_read_candidate=2, not_integrated_write_or_unknown=1 |
| `com.fr.web.controller.ChartAdaptiveRequestController` | 4 | not_integrated_ui_internal=4 |
| `com.fr.web.controller.ChartCalculateHyperlinkService` | 1 | not_integrated_ui_internal=1 |
| `com.fr.web.controller.ChartRefreshRelateDataService` | 1 | not_integrated_ui_internal=1 |
| `com.fr.web.controller.ChartRequestService` | 1 | not_integrated_write_or_unknown=1 |
| `com.fr.web.controller.ChartWriteHtmlService` | 1 | not_integrated_ui_internal=1 |
| `com.fr.web.controller.DBCommitService` | 1 | not_integrated_ui_internal=1 |
| `com.fr.web.controller.EmailSendService` | 1 | not_integrated_write_or_unknown=1 |
| `com.fr.web.controller.FormGetSourceValueService` | 1 | not_integrated_ui_internal=1 |
| `com.fr.web.controller.FormPreExecuteElementsService` | 1 | not_integrated_ui_internal=1 |
| `com.fr.web.controller.FormRecalculateRelationWidgetService` | 1 | not_integrated_ui_internal=1 |
| `com.fr.web.controller.FormRequestService` | 1 | not_integrated_ui_internal=1 |
| `com.fr.web.controller.PageRequestService` | 3 | not_integrated_ui_internal=3 |
| `com.fr.web.controller.PreviewInfoCollectResource` | 1 | not_integrated_write_or_unknown=1 |
| `com.fr.web.controller.ReportRequestCompatibleService` | 1 | not_integrated_ui_internal=1 |
| `com.fr.web.controller.ReportRequestService` | 1 | not_integrated_ui_internal=1 |
| `com.fr.web.controller.ResultWorkBookOptimizationResource` | 2 | not_integrated_read_candidate=1, not_integrated_write_or_unknown=1 |
| `com.fr.web.controller.ToolbarEmailSendService` | 1 | not_integrated_ui_internal=1 |
| `com.fr.web.controller.WidgetRequestService` | 1 | not_integrated_ui_internal=1 |
| `com.fr.web.controller.cloud.CloudOperationResource` | 4 | not_integrated_auth_plugin=4 |
| `com.fr.web.controller.common.FileRequestService` | 1 | not_integrated_read_candidate=1 |
| `com.fr.web.controller.common.ResourcesRequestService` | 1 | not_integrated_read_candidate=1 |
| `com.fr.web.controller.common.ShortURLService` | 1 | not_integrated_ui_internal=1 |
| `com.fr.web.controller.decision.api.attach.AttachmentResource` | 7 | not_integrated_write_or_unknown=3, not_integrated_read_candidate=2, implemented_unverified=2 |
| `com.fr.web.controller.decision.api.auth.AuthorityResource` | 11 | not_integrated_write_or_unknown=9, implemented_unverified=1, not_integrated_read_candidate=1 |
| `com.fr.web.controller.decision.api.auth.LoginResource` | 35 | not_integrated_auth_plugin=28, integrated=4, not_integrated_read_candidate=2, not_integrated_write_or_unknown=1 |
| `com.fr.web.controller.decision.api.backup.BackupResource` | 11 | not_integrated_write_or_unknown=7, not_integrated_read_candidate=4 |
| `com.fr.web.controller.decision.api.bbs.BBSResource` | 2 | not_integrated_write_or_unknown=1, not_integrated_read_candidate=1 |
| `com.fr.web.controller.decision.api.cluster.ClusterResource` | 39 | not_integrated_read_candidate=21, not_integrated_write_or_unknown=18 |
| `com.fr.web.controller.decision.api.config.AppearanceResource` | 15 | not_integrated_write_or_unknown=8, not_integrated_read_candidate=7 |
| `com.fr.web.controller.decision.api.config.BasicParamResource` | 4 | not_integrated_read_candidate=2, not_integrated_write_or_unknown=2 |
| `com.fr.web.controller.decision.api.config.CacheResource` | 4 | not_integrated_read_candidate=2, not_integrated_write_or_unknown=2 |
| `com.fr.web.controller.decision.api.config.ConnectionCatalogNodeResource` | 19 | not_integrated_write_or_unknown=12, not_integrated_read_candidate=7 |
| `com.fr.web.controller.decision.api.config.ConnectionFunctionResource` | 1 | not_integrated_read_candidate=1 |
| `com.fr.web.controller.decision.api.config.ConnectionGpLoadResource` | 2 | not_integrated_read_candidate=2 |
| `com.fr.web.controller.decision.api.config.ConnectionPolarsEngineResource` | 2 | not_integrated_read_candidate=2 |
| `com.fr.web.controller.decision.api.config.ConnectionsResource` | 26 | not_integrated_write_or_unknown=16, not_integrated_read_candidate=10 |
| `com.fr.web.controller.decision.api.config.EmailResource` | 7 | not_integrated_write_or_unknown=5, not_integrated_read_candidate=2 |
| `com.fr.web.controller.decision.api.config.EncryptionResource` | 5 | not_integrated_read_candidate=3, not_integrated_write_or_unknown=2 |
| `com.fr.web.controller.decision.api.config.FineAppConnectionsResource` | 10 | not_integrated_read_candidate=8, not_integrated_write_or_unknown=2 |
| `com.fr.web.controller.decision.api.config.IntelliReleaseResource` | 2 | not_integrated_read_candidate=1, not_integrated_write_or_unknown=1 |
| `com.fr.web.controller.decision.api.config.LifecycleResource` | 2 | not_integrated_read_candidate=1, not_integrated_write_or_unknown=1 |
| `com.fr.web.controller.decision.api.config.LoginConfigResource` | 2 | not_integrated_read_candidate=1, not_integrated_write_or_unknown=1 |
| `com.fr.web.controller.decision.api.config.LoginLockResource` | 4 | not_integrated_read_candidate=2, not_integrated_write_or_unknown=2 |
| `com.fr.web.controller.decision.api.config.LoginVerificationResource` | 2 | not_integrated_read_candidate=1, not_integrated_write_or_unknown=1 |
| `com.fr.web.controller.decision.api.config.PSIResource` | 4 | not_integrated_write_or_unknown=3, not_integrated_read_candidate=1 |
| `com.fr.web.controller.decision.api.config.PasswordStrategyResource` | 2 | not_integrated_read_candidate=1, not_integrated_write_or_unknown=1 |
| `com.fr.web.controller.decision.api.config.SMSResource` | 3 | not_integrated_write_or_unknown=2, not_integrated_read_candidate=1 |
| `com.fr.web.controller.decision.api.data.transfer.TransferDataResource` | 8 | not_integrated_read_candidate=5, not_integrated_write_or_unknown=3 |
| `com.fr.web.controller.decision.api.dataset.DataSetResource` | 17 | not_integrated_write_or_unknown=10, not_integrated_read_candidate=5, integrated=2 |
| `com.fr.web.controller.decision.api.deployment.DeploymentResource` | 4 | not_integrated_write_or_unknown=2, not_integrated_read_candidate=2 |
| `com.fr.web.controller.decision.api.disk.DiskOperateResource` | 18 | not_integrated_write_or_unknown=18 |
| `com.fr.web.controller.decision.api.driver.manager.DriverManagerResource` | 8 | not_integrated_write_or_unknown=5, not_integrated_read_candidate=3 |
| `com.fr.web.controller.decision.api.entry.DecisionMgrResource` | 2 | integrated=1, not_integrated_read_candidate=1 |
| `com.fr.web.controller.decision.api.entry.DirectoryResource` | 3 | not_integrated_write_or_unknown=2, not_integrated_read_candidate=1 |
| `com.fr.web.controller.decision.api.entry.EntryResource` | 16 | not_integrated_read_candidate=9, not_integrated_write_or_unknown=4, integrated=3 |
| `com.fr.web.controller.decision.api.entry.FavoriteResource` | 3 | not_integrated_write_or_unknown=2, integrated=1 |
| `com.fr.web.controller.decision.api.entry.FileEntryResource` | 1 | not_integrated_write_or_unknown=1 |
| `com.fr.web.controller.decision.api.entry.HomePageResource` | 5 | not_integrated_write_or_unknown=3, integrated=1, not_integrated_read_candidate=1 |
| `com.fr.web.controller.decision.api.entry.LinkResource` | 2 | not_integrated_write_or_unknown=2 |
| `com.fr.web.controller.decision.api.file.FileNodeResource` | 3 | not_integrated_read_candidate=3 |
| `com.fr.web.controller.decision.api.international.InternationalResource` | 6 | not_integrated_write_or_unknown=4, not_integrated_read_candidate=2 |
| `com.fr.web.controller.decision.api.log.LogDownloadResource` | 6 | not_integrated_write_or_unknown=6 |
| `com.fr.web.controller.decision.api.log.LogResource` | 5 | not_integrated_write_or_unknown=2, not_integrated_read_candidate=2, integrated=1 |
| `com.fr.web.controller.decision.api.map.edit.MapEditResource` | 19 | not_integrated_write_or_unknown=16, not_integrated_read_candidate=3 |
| `com.fr.web.controller.decision.api.message.MessageResource` | 6 | not_integrated_write_or_unknown=4, integrated=2 |
| `com.fr.web.controller.decision.api.migration.MigrationResource` | 11 | not_integrated_read_candidate=6, not_integrated_write_or_unknown=5 |
| `com.fr.web.controller.decision.api.mobile.DeviceResource` | 7 | not_integrated_ui_internal=7 |
| `com.fr.web.controller.decision.api.mobile.MobileResource` | 37 | not_integrated_ui_internal=37 |
| `com.fr.web.controller.decision.api.mobile.OtherResource` | 2 | not_integrated_ui_internal=2 |
| `com.fr.web.controller.decision.api.mobile.config.entry.MobileEntryResource` | 12 | not_integrated_ui_internal=12 |
| `com.fr.web.controller.decision.api.plugin.PluginResource` | 14 | not_integrated_auth_plugin=14 |
| `com.fr.web.controller.decision.api.plugin.PluginStoreResource` | 9 | not_integrated_auth_plugin=9 |
| `com.fr.web.controller.decision.api.prewarning.PrewarningResource` | 10 | not_integrated_read_candidate=7, not_integrated_write_or_unknown=3 |
| `com.fr.web.controller.decision.api.redirect.RedirectReplyResource` | 1 | not_integrated_read_candidate=1 |
| `com.fr.web.controller.decision.api.register.RegisterResource` | 34 | not_integrated_auth_plugin=34 |
| `com.fr.web.controller.decision.api.reminder.ImportantReminderResource` | 1 | not_integrated_read_candidate=1 |
| `com.fr.web.controller.decision.api.security.SecurityResource` | 18 | not_integrated_write_or_unknown=12, not_integrated_read_candidate=6 |
| `com.fr.web.controller.decision.api.system.SystemResource` | 6 | not_integrated_read_candidate=4, integrated=2 |
| `com.fr.web.controller.decision.api.template.TemplateAuthResource` | 6 | not_integrated_write_or_unknown=5, not_integrated_read_candidate=1 |
| `com.fr.web.controller.decision.api.trash.UserTrashResource` | 4 | not_integrated_write_or_unknown=4 |
| `com.fr.web.controller.decision.api.update.UpdateResource` | 9 | not_integrated_read_candidate=5, not_integrated_write_or_unknown=4 |
| `com.fr.web.controller.decision.api.user.CustomRoleResource` | 5 | not_integrated_write_or_unknown=3, not_integrated_read_candidate=2 |
| `com.fr.web.controller.decision.api.user.DepartmentResource` | 11 | not_integrated_write_or_unknown=5, not_integrated_read_candidate=5, integrated=1 |
| `com.fr.web.controller.decision.api.user.PositionResource` | 14 | not_integrated_read_candidate=9, not_integrated_write_or_unknown=4, integrated=1 |
| `com.fr.web.controller.decision.api.user.SynchronizationResource` | 8 | not_integrated_read_candidate=5, not_integrated_write_or_unknown=3 |
| `com.fr.web.controller.decision.api.user.UserConfigResource` | 6 | not_integrated_read_candidate=3, not_integrated_write_or_unknown=3 |
| `com.fr.web.controller.decision.api.user.UserResource` | 44 | not_integrated_write_or_unknown=32, not_integrated_read_candidate=8, integrated=4 |
| `com.fr.web.controller.decision.entrance.Home` | 1 | not_integrated_write_or_unknown=1 |
| `com.fr.web.controller.decision.entrance.SinglePageHome` | 3 | not_integrated_read_candidate=3 |
| `com.fr.web.controller.log.IntelliLogResource` | 45 | not_integrated_write_or_unknown=42, not_integrated_read_candidate=3 |
| `com.fr.web.controller.log.IntelliLogRestore` | 5 | not_integrated_read_candidate=5 |
| `com.fr.web.controller.log.PerformanceTraceResource` | 2 | not_integrated_write_or_unknown=2 |
| `com.fr.web.controller.plugin.PluginPrivateService` | 1 | not_integrated_ui_internal=1 |
| `com.fr.web.controller.plugin.PluginPublicService` | 1 | not_integrated_ui_internal=1 |
| `com.fr.web.controller.report.restriction.TemplateRestrictionRecommendationResource` | 5 | not_integrated_write_or_unknown=3, not_integrated_read_candidate=2 |
| `com.fr.web.controller.schedule.web.api.SchedulePageResource` | 1 | not_integrated_read_candidate=1 |
| `com.fr.web.controller.schedule.web.api.ScheduleRecordResource` | 4 | not_integrated_write_or_unknown=2, integrated=2 |
| `com.fr.web.controller.schedule.web.api.ScheduleResultResource` | 2 | not_integrated_read_candidate=2 |
| `com.fr.web.controller.schedule.web.api.ScheduleSettingsResource` | 2 | integrated=1, not_integrated_write_or_unknown=1 |
| `com.fr.web.controller.schedule.web.api.ScheduleTaskLogResource` | 5 | integrated=2, not_integrated_read_candidate=2, not_integrated_write_or_unknown=1 |
| `com.fr.web.controller.schedule.web.api.ScheduleTaskResource` | 22 | not_integrated_read_candidate=6, not_integrated_write_or_unknown=6, integrated=5, implemented_unverified=5 |
| `com.fr.web.controller.solid.CollectResource` | 4 | not_integrated_write_or_unknown=3, not_integrated_read_candidate=1 |
