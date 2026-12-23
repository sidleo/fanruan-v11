# FineReport 11 REST 路由静态清单

来源：`$FINEREPORT_HOME` 的 WEB-INF/lib 与 plugins JAR；共 1456 条路径/方法组合，214 个控制器。此文件由 `tools/extract_routes.py` 生成。

本文件是生成时安装包（含当时已安装的插件）的快照；不同 V11 小版本、部署类型和插件组合的
路由数量/路径会不同。换环境请用目标安装包的 JAR 重新生成；静态清单也不等于运行时可达，
服务端权限与启用状态还会过滤接口。

## `com.fanruan.ops.subprocess.crash.server.controller.CMDController`（4 条）

- `GET /intellij/com.fr.plugin.system.operation/jmap` → `dump`
- `GET /intellij/com.fr.plugin.system.operation/jstack` → `getStack`
- `GET /intellij/com.fr.plugin.system.operation/status` → `getOperationStatus`
- `GET /intellij/com.fr.plugin.system.operation/stop` → `stopHandleCrash`

## `com.fanruan.ops.subprocess.crash.server.controller.ConnectController`（11 条）

- `POST /connect/alive` → `checkOperationAlive`
- `GET /connect/checkPid` → `getFrServerPid`
- `POST /connect/config` → `ConfigConnect`
- `POST /connect/config/signKey/update` → `updateFdlSignKey`
- `POST /connect/connectops` → `connectOps`
- `POST /connect/disconnectops` → `disconnectOps`
- `GET /connect/export` → `exportLogs`
- `POST /connect/heartbeat` → `heartbeatConnect`
- `POST /connect/logs` → `getLogs`
- `POST /connect/restart` → `restartFR`
- `POST /connect/stop` → `stopServer`

## `com.fanruan.ops.subprocess.crash.server.controller.DefaultController`（2 条）

- `ANY /*` → `loginHtml`
- `ANY /*/main` → `mainHtml`

## `com.fanruan.ops.subprocess.crash.server.controller.FDLWorkerDaemonController`（1 条）

- `POST /fdl/worker/daemon/kill` → `killWorker`

## `com.fanruan.ops.subprocess.crash.server.controller.LoginController`（2 条）

- `POST /login/auth` → `login`
- `POST /login/logout` → `logout`

## `com.fanruan.ops.subprocess.crash.server.controller.ResourceController`（3 条）

- `ANY /i18n` → `getI18Text`
- `ANY /resource` → `resource`
- `ANY /resources` → `resources`

## `com.finebi.plugin.sentinel.BISentinelResource`（11 条）

- `GET /sentinel/bi/template/metadata` → `getTemplateMetadata`
- `GET /sentinel/bi/template/support/check` → `checkTemplateSupport`
- `POST/PUT /sentinel/bi/template/task/create` → `createTask`
- `GET /sentinel/bi/template/task/create/check` → `checkSupportCreate`
- `GET /sentinel/bi/template/task/new` → `newTask`
- `POST/PUT /sentinel/bi/template/task/update` → `updateTask`
- `GET /sentinel/bi/template/task/{taskID}/delete` → `deleteTemplateTasks`
- `GET /sentinel/bi/template/task/{taskID}/subscribe` → `subscribeTemplateTasks`
- `GET /sentinel/bi/template/task/{taskID}/unsubscribe` → `unsubscribeTemplateTasks`
- `GET /sentinel/bi/template/tasks` → `getTemplateTasks`
- `GET /sentinel/bi/template/user/current` → `getCurrentUser`

## `com.fr.data.sentinel.web.resources.ReportSentinelResource`（12 条）

- `GET /sentinel/template/metadata` → `getTemplateMetadata`
- `POST /sentinel/template/metadata/cells` → `getSiblingCellData`
- `GET /sentinel/template/support/check` → `checkTemplateSupport`
- `POST/PUT /sentinel/template/task/create` → `createTask`
- `GET /sentinel/template/task/create/check` → `checkSupportCreate`
- `GET /sentinel/template/task/new` → `newTask`
- `POST/PUT /sentinel/template/task/update` → `updateTask`
- `GET /sentinel/template/task/{taskID}/delete` → `deleteTemplateTasks`
- `GET /sentinel/template/task/{taskID}/subscribe` → `subscribeTemplateTasks`
- `GET /sentinel/template/task/{taskID}/unsubscribe` → `unsubscribeTemplateTasks`
- `GET /sentinel/template/tasks` → `getTemplateTasks`
- `GET /sentinel/template/user/current` → `getCurrentUser`

## `com.fr.data.sentinel.web.resources.ReportUserResource`（4 条）

- `POST /sentinel/currentUser` → `getCurrentUser`
- `POST /sentinel/departments/posts/tree` → `getPostsTree`
- `POST /sentinel/roles` → `getRoles`
- `POST /sentinel/users` → `getUsers`

## `com.fr.data.sentinel.web.resources.SentinelDebugResource`（11 条）

- `POST /sentinel/debug/api/test` → `testApi`
- `GET /sentinel/debug/api/test/{apiID}` → `testApi`
- `GET /sentinel/debug/apis` → `showCapacities`
- `GET /sentinel/debug/demo/{mode}` → `setDemoMode`
- `GET /sentinel/debug/demos/generate` → `generateDemos`
- `GET /sentinel/debug/generate/history/{taskID}` → `generateHistoryResults`
- `GET /sentinel/debug/generate/todos` → `generateTodos`
- `POST /sentinel/debug/push` → `pushSentinelMessage`
- `GET /sentinel/debug/realtimeCal/{taskID}` → `setRealtimeCalConfig`
- `GET /sentinel/debug/tasks/clear` → `clearAllTasks`
- `GET /sentinel/debug/tasks/repair` → `repairTasks`

## `com.fr.data.sentinel.web.resources.SentinelTaskResource`（44 条）

- `GET /sentinel/apis` → `showCapacities`
- `GET /sentinel/content/parameters` → `getProvidedContentParameters`
- `GET /sentinel/content/parameters/{watchTargetType}` → `getProvidedContentParameters`
- `GET /sentinel/log` → `exportSentinelLog`
- `GET /sentinel/manager` → `gotoManagerTab`
- `GET /sentinel/notifier/check/{notifierType}` → `checkNotifierSettings`
- `GET /sentinel/notify/apis` → `getNotifyApis`
- `GET /sentinel/notify/types` → `getSupportedNotifyTypes`
- `GET /sentinel/settings` → `getSentinelGlobalSettings`
- `POST /sentinel/settings/save` → `setSentinelGlobalSettings`
- `POST /sentinel/task/create` → `createTask`
- `POST /sentinel/task/delete` → `deleteTasks`
- `POST /sentinel/task/history` → `queryHistory`
- `POST /sentinel/task/pause` → `pauseTasks`
- `GET /sentinel/task/pause/all` → `pauseAllTasks`
- `POST /sentinel/task/resume` → `resumeTasks`
- `GET /sentinel/task/resume/all` → `resumeAllTasks`
- `POST /sentinel/task/subscribe` → `subscribeTasks`
- `POST /sentinel/task/unsubscribe` → `unsubscribeTasks`
- `POST /sentinel/task/update` → `updateTask`
- `GET /sentinel/task/{taskID}` → `getTask`
- `GET /sentinel/task/{taskID}/delete` → `deleteTask`
- `GET /sentinel/task/{taskID}/execute` → `executeTask`
- `GET /sentinel/task/{taskID}/pause` → `pauseTask`
- `GET /sentinel/task/{taskID}/resume` → `resumeTask`
- `GET /sentinel/task/{taskID}/subscribe` → `subscribeTask`
- `GET /sentinel/task/{taskID}/unsubscribe` → `unsubscribeTask`
- `POST /sentinel/tasks/created` → `getUserCreatedTasks`
- `GET /sentinel/tasks/created/search` → `searchTasks`
- `GET /sentinel/tasks/export` → `exportTasks`
- `POST /sentinel/tasks/import` → `importTasks`
- `POST /sentinel/tasks/other` → `getOtherTasks`
- `GET /sentinel/tasks/other/search` → `searchOtherUserTasks`
- `POST /sentinel/tasks/received` → `getUserReceivedTasks`
- `GET /sentinel/tasks/received/search` → `searchReceivedTasks`
- `POST /sentinel/tasks/subscribed` → `getUserSubscribedTasks`
- `GET /sentinel/tasks/subscribed/search` → `searchSubscribedTasks`
- `POST /sentinel/tasks/todo` → `getUserTodoTasks`
- `POST /sentinel/tasks/todo/comment` → `commentTodoTask`
- `POST /sentinel/tasks/todo/delay` → `delayTodos`
- `POST /sentinel/tasks/todo/delete` → `deleteTodos`
- `GET /sentinel/tasks/todo/search` → `searchTodoTasks`
- `POST /sentinel/tasks/todo/solve` → `solveTodos`
- `GET /sentinel/tasks/triggered` → `getTriggeredTasks`

## `com.fr.decision.esd.controller.cache.ESDCacheResource`（14 条）

- `GET /esd/caches/{sessionID}` → `getCacheList`
- `GET /esd/clear/all` → `clearAll`
- `GET /esd/clear/{id}` → `clear`
- `GET /esd/invalidate/all` → `invalidateAll`
- `GET /esd/invalidate/template` → `invalidateTemplate`
- `GET /esd/invalidate/{id}` → `invalidate`
- `GET /esd/last/updated` → `getLastUpdateTimestamp`
- `GET /esd/remove/all` → `removeAll`
- `GET /esd/remove/{id}` → `remove`
- `GET /esd/session/update` → `updateSession`
- `GET /esd/terminate/all` → `terminateAll`
- `GET /esd/terminate/{id}` → `terminate`
- `GET /esd/update/all` → `updateAll`
- `GET /esd/update/{id}` → `update`

## `com.fr.decision.esd.controller.management.ESDAssistResource`（1 条）

- `GET /esd/jstack` → `stackDump`

## `com.fr.decision.esd.controller.management.ESDManageResource`（10 条）

- `POST /esd/check/schema` → `checkSchema`
- `GET /esd/config/global` → `getEsdGlobalConfig`
- `POST /esd/config/global` → `saveEsdGlobalConfig`
- `GET /esd/feature` → `featureStatusAll`
- `GET /esd/feature/{flag}` → `featureStatus`
- `GET/POST /esd/feature/{flag}/off` → `featureStatusOff`
- `GET/POST /esd/feature/{flag}/on` → `featureStatusOn`
- `GET /esd/reset` → `resetEsd`
- `GET /esd/working/off` → `closeESD`
- `GET /esd/working/on` → `openESD`

## `com.fr.decision.esd.controller.predict.ESDPredictResource`（4 条）

- `POST /esd/predict/execute/{timeBlock}` → `predictExecuteManually`
- `GET/POST /esd/predict/option` → `predictOption`
- `GET /esd/predict/recommend` → `predictRecommends`
- `GET /esd/predict/result` → `predictResults`

## `com.fr.decision.esd.controller.stat.ESDStatResource`（13 条）

- `GET /esd/bean/{id}` → `entryDetail`
- `GET /esd/eff` → `efficacy`
- `GET /esd/eff/detail` → `efficacyDetail`
- `GET /esd/stat` → `getStatDetail`
- `GET /esd/stat/analyze` → `getStatAnalyzer`
- `GET /esd/stat/config/{id}` → `strategyInstanceConfigDetail`
- `GET /esd/stat/eliminate/{days}` → `eliminate`
- `GET /esd/stat/params/{id}` → `getStrategyParams`
- `GET /esd/stat/pro` → `getStatRawDetail`
- `GET /esd/stat/scheduler` → `getStatSchedulerMeter`
- `GET /esd/stat/sql/{id}` → `getStatSql`
- `GET /esd/stat/strategy/{id}` → `getRealTimeStrategy`
- `GET /esd/stat/template` → `getTemplateEff`

## `com.fr.decision.esd.controller.template.CacheTemplateResource`（6 条）

- `GET /esd/template/all/list` → `getAllTemplate`
- `GET /esd/template/cache/all/list` → `getCacheList`
- `POST /esd/template/cache/manual/save` → `saveManualCacheTemplate`
- `GET /esd/template/cache/recommend/result` → `getRecommendResult`
- `POST /esd/template/cache/runtime/add` → `addRuntimeCacheTemplate`
- `POST /esd/template/cache/system/add` → `addSystemCacheTemplate`

## `com.fr.decision.esd.controller.template.RuntimeRecommendDetailResource`（1 条）

- `GET /esd/template/runtime/detail` → `list`

## `com.fr.decision.esd.controller.template.RuntimeRecommendResource`（1 条）

- `GET /esd/template/runtime/recommend/list` → `getCacheRecommendList`

## `com.fr.decision.esd.controller.template.SystemRecommendDetailResource`（5 条）

- `GET/POST /esd/template/system/recommend/detail/download` → `downloadRecommendDetail`
- `POST /esd/template/system/recommend/detail/explore/attach` → `exploreAttachDetail`
- `GET /esd/template/system/recommend/detail/explore/local` → `exploreLocalDetail`
- `GET /esd/template/system/recommend/detail/explore/result` → `getAllExploreResult`
- `GET /esd/template/system/recommend/detail/explore/template` → `getTemplateExploreResult`

## `com.fr.decision.esd.controller.template.SystemRecommendResource`（6 条）

- `GET /esd/template/system/recommend/execute` → `executeCacheRecommend`
- `GET /esd/template/system/recommend/list` → `getCacheRecommendList`
- `GET /esd/template/system/recommend/more` → `getCacheRecommendMore`
- `GET /esd/template/system/recommend/result` → `getCacheRecommendResult`
- `GET /esd/template/system/recommend/score/reset` → `setRecommendScore`
- `GET /esd/template/system/recommend/time` → `getRecommendTime`

## `com.fr.decision.extension.report.api.check.ReportCheckResource`（1 条）

- `POST /report/check/frontEndException` → `frontEndExceptionPrompt`

## `com.fr.decision.extension.report.api.entry.ReportEntryResource`（1 条）

- `GET /v10/entry/access/ReportServer` → `showObsoletePathEntry`

## `com.fr.decision.extension.report.api.entry.ReportLabelResource`（2 条）

- `PUT /v10/report/label/{labelId}` → `editReportLabel`
- `POST /v10/{directoryId}/report/label` → `addReportLabel`

## `com.fr.decision.extension.report.api.entry.TemplateResource`（3 条）

- `PUT /v10/template/{templateId}` → `editTemplate`
- `POST /v10/templates/batch` → `getBatchTemplateTreeNodes`
- `POST /v10/{directoryId}/templates` → `addTemplates`

## `com.fr.decision.extension.report.api.export.ExportCheckResource`（1 条）

- `POST /export/check/font` → `checkFont`

## `com.fr.decision.extension.report.api.memory.ReportMemoryControlResourceController`（4 条）

- `GET /report/memory/control/config` → `getConfig`
- `PUT /report/memory/control/config` → `setConfig`
- `GET /report/memory/control/detail` → `getMemoryDetail`
- `GET /report/memory/control/state` → `getCurrentState`

## `com.fr.decision.extension.report.api.prewarning.ReportPrewarningResource`（2 条）

- `GET /v10/warning/preview/global/proposal` → `getGlobalProposal`
- `GET /v10/warning/preview/report/proposal` → `getReportProposal`

## `com.fr.decision.extension.report.api.print.ReportPrintResource`（2 条）

- `GET /v10/config/print` → `getPrintConfig`
- `PUT /v10/config/print` → `setPrintConfig`

## `com.fr.decision.extension.report.api.remote.RemoteDesignResource`（10 条）

- `GET/POST /remote/design/branch` → `getBranch`
- `POST /remote/design/channel` → `onMessage`
- `POST /remote/design/check` → `check`
- `POST /remote/design/logout` → `logout`
- `GET/POST /remote/design/main/version` → `getMainVersion`
- `GET/POST /remote/design/record` → `getRecord`
- `GET/POST /remote/design/service` → `getServiceList`
- `POST /remote/design/verify` → `saferGetRemoteToken`
- `GET/POST /remote/design/version` → `getVersion`
- `GET/POST /remote/design/vt` → `isSupport`

## `com.fr.decision.extension.report.api.session.ReportSessionResource`（2 条）

- `POST /v10/session` → `getReportSession`
- `GET /v10/session/cross/origin` → `getReportSessionCrossOrigin`

## `com.fr.decision.extension.report.api.template.ReportTemplateResource`（5 条）

- `GET /v10/config/appearance/reportlet/style` → `getReportletStyle`
- `POST /v10/config/appearance/reportlet/style` → `setReportletStyle`
- `GET /v10/report/template/paras` → `getReportTemplateParas`
- `GET /v10/report/templates/all/authentication` → `getAuthenticatedTemplateTreeNodes`
- `GET /v10/templates/all` → `getAllTemplateTreeNodes`

## `com.fr.decision.extension.report.api.template.TemplateRestrictionResource`（4 条）

- `GET /v10/config/template/restriction` → `getTemplateRestrictionConfig`
- `PUT /v10/config/template/restriction` → `setTemplateRestrictionConfig`
- `GET /v10/config/template/restriction/relaxation` → `getRelaxationTemplateRestrictionConfig`
- `PUT /v10/config/template/restriction/relaxation` → `setRelaxationTemplateRestrictionConfig`

## `com.fr.decision.extension.report.api.workflow.WorkflowCompatibleResource`（2 条）

- `POST /v10/workflow/compatible` → `compatible`
- `GET /v10/workflow/compatible` → `getCompatible`

## `com.fr.decision.extension.report.api.workflow.WorkflowResource`（5 条）

- `GET /workflow/authority` → `getAuthority`
- `GET /workflow/management` → `getAllWorkflow`
- `GET /workflow/task` → `getTasks`
- `GET /workflow/task/all` → `getAllTasks`
- `GET /workflow/task/status` → `getTaskStatus`

## `com.fr.nx.app.web.controller.NXController`（60 条）

- `GET /nx/cache` → `analyzeCache`
- `GET /nx/details` → `analyzeDownload`
- `GET /nx/execute` → `analyzeExecute`
- `GET /nx/list` → `analyzeList`
- `GET /nx/performance` → `analyzeView`
- `GET /nx/report/v10/attach/image` → `attachImage`
- `GET /nx/report/v10/chart/data` → `chartData`
- `GET /nx/report/v10/chart/pop` → `chartPopIframe`
- `POST /nx/report/v10/consume` → `consume`
- `POST /nx/report/v10/db/commit` → `dbSubmit`
- `POST /nx/report/v10/direct/export` → `directExport`
- `GET /nx/report/v10/email/contacts` → `emailGetContractsName`
- `POST /nx/report/v10/email/send` → `emailSend`
- `GET /nx/report/v10/email/sender` → `getEmailSender`
- `POST /nx/report/v10/export` → `export`
- `POST /nx/report/v10/largedataset/check` → `largedsCheckData`
- `POST /nx/report/v10/largedataset/export/excel` → `largedsExcelExport`
- `GET/POST /nx/report/v10/page/config` → `reportPageConfig`
- `GET /nx/report/v10/page/count` → `reportPageCount`
- `GET /nx/report/v10/page/data` → `reportJson`
- `GET /nx/report/v10/page/num` → `reportPageNum`
- `POST /nx/report/v10/para/submit` → `submitParameter`
- `GET /nx/report/v10/params/query` → `queryFavoriteParams`
- `POST /nx/report/v10/params/save` → `saveFavoriteParams`
- `GET /nx/report/v10/print/ie/pdf` → `pdfPrintForIE`
- `GET/POST /nx/report/v10/print/paper/setting` → `printPaperSetting`
- `GET /nx/report/v10/print/pdf` → `pdfPrint`
- `GET /nx/report/v10/print/preview` → `pdfPreview`
- `POST /nx/report/v10/remote/evaluate` → `remoteEvaluate`
- `GET /nx/report/v10/session/close` → `closeSession`
- `POST /nx/report/v10/widget/data` → `widgetData`
- `POST /nx/report/v10/widget/interact` → `widgetInteract`
- `POST /nx/report/v10/widget/view/value` → `widgetValue`
- `POST /nx/report/v10/widget/view/value/batch` → `widgetValueBatch`
- `GET /nx/report/v9/attach/image` → `attachImageV9`
- `GET /nx/report/v9/chart/data` → `chartDataV9`
- `POST /nx/report/v9/consume` → `consumeV9`
- `POST /nx/report/v9/db/commit` → `dbSubmitV9`
- `GET /nx/report/v9/email/contacts` → `emailGetContractsNameV9`
- `POST /nx/report/v9/email/send` → `emailSendV9`
- `GET /nx/report/v9/email/sender` → `getEmailSenderV9`
- `POST /nx/report/v9/export` → `exportV9`
- `POST /nx/report/v9/largedataset/check` → `largedsCheckDataV9`
- `GET /nx/report/v9/largedataset/export/excel` → `largedsExcelExportV9`
- `GET/POST /nx/report/v9/page/config` → `pageConfV9`
- `GET /nx/report/v9/page/data` → `pageDataV9`
- `GET /nx/report/v9/page/num` → `pageNumV9`
- `POST /nx/report/v9/para/submit` → `submitParameterV9`
- `GET /nx/report/v9/params/query` → `queryFavoriteParamsV9`
- `POST /nx/report/v9/params/save` → `saveFavoriteParamsV9`
- `GET /nx/report/v9/print/ie/pdf` → `pdfPrintForIEV9`
- `GET /nx/report/v9/print/paper/setting` → `printPaperSettingV9`
- `GET /nx/report/v9/print/pdf` → `pdfPrintV9`
- `POST /nx/report/v9/remote/evaluate` → `remoteEvaluateV9`
- `GET /nx/report/v9/session/close` → `closeSessionV9`
- `POST /nx/report/v9/widget/data` → `widgetDataV9`
- `POST /nx/report/v9/widget/interact` → `widgetInteractV9`
- `POST /nx/report/v9/widget/view/value` → `widgetValueV9`
- `POST /nx/report/v9/widget/view/value/batch` → `widgetValueBatchV9`
- `GET /nx/result` → `analyzeFrm`

## `com.fr.plugin.app.reuse.web.controller.AppEncapsulationController`（4 条）

- `GET /app/packaging` → `viewApp`
- `GET /app/packaging/preview` → `preview`
- `GET /app/packaging/server/{appId}` → `getServerAppData`
- `GET /app/packaging/{appId}` → `getAppData`

## `com.fr.plugin.app.reuse.web.controller.ConsanguinityController`（1 条）

- `POST /view/duchamp/consanguinity/template` → `produceTemplate`

## `com.fr.plugin.assistant.web.api.DetectResource`（5 条）

- `GET /detect` → `detect`
- `GET /detect/enable` → `enable`
- `GET /detect/export` → `detectExport`
- `GET /detect/resource` → `resource`
- `POST /detect/toolbar/metric` → `toolbarMetric`

## `com.fr.plugin.cloud.analytics.sid.controller.SidResource`（2 条）

- `POST /v10/cloud/sid/callback` → `handleCallback`
- `GET /v10/cloud/sid/payload` → `getPayload`

## `com.fr.plugin.cloud.analytics.web.controller.ActiveOnlineResource`（2 条）

- `GET /v10/cloud/analytics/active/online/data/status` → `checkDataStatus`
- `GET /v10/cloud/analytics/active/online/project/usage` → `getProjectUsage`

## `com.fr.plugin.cloud.analytics.web.controller.CloudAnalyticsResource`（18 条）

- `GET /v10/cloud/analytics` → `getConfig`
- `PUT /v10/cloud/analytics` → `putConfig`
- `GET /v10/cloud/analytics/agreement` → `getAgreement`
- `GET /v10/cloud/analytics/config/email` → `getConfigEmail`
- `PUT /v10/cloud/analytics/config/email` → `putConfigEmail`
- `POST /v10/cloud/analytics/config/email/dialog/disabled` → `putConfigEmailDialogDisabled`
- `GET /v10/cloud/analytics/config/send/back` → `getSolidFileContent`
- `GET /v10/cloud/analytics/delete/treasure` → `getDeleteTreasure`
- `PUT /v10/cloud/analytics/disk/installation` → `putPluginUpdateFromDisk`
- `GET /v10/cloud/analytics/download` → `getDownload`
- `GET /v10/cloud/analytics/manual` → `getManual`
- `GET /v10/cloud/analytics/manual/upload` → `manualUpload`
- `GET /v10/cloud/analytics/plugin/disabled` → `getPluginDisabled`
- `GET /v10/cloud/analytics/regenerate/appid` → `getRegenerateAppId`
- `PUT /v10/cloud/analytics/store/installation` → `putPluginUpdateFromStore`
- `GET /v10/cloud/analytics/upload` → `getUpload`
- `GET /v10/cloud/analytics/upload/check` → `getUploadCheck`
- `GET /v10/cloud/analytics/verify` → `getVerify`

## `com.fr.plugin.cloud.analytics.web.controller.CloudClusterResource`（2 条）

- `GET /remote/design/cloud/cluster/logdb/size` → `getLogdbSize`
- `GET /remote/design/cloud/cluster/project/identifier` → `getProjectIdentifier`

## `com.fr.plugin.cloud.analytics.web.controller.CloudConsumeResource`（1 条）

- `POST /v10/cloud/consume/mobile` → `postMobile`

## `com.fr.plugin.cloud.analytics.web.controller.CloudFeatureResource`（2 条）

- `GET /v10/cloud/feature/config/{feature}/{status}` → `config`
- `GET /v10/cloud/feature/show` → `show`

## `com.fr.plugin.cloud.analytics.web.controller.CloudFineMarkResource`（2 条）

- `GET /v10/cloud/mark/create/{fpId}/{fpVersion}/{fmVersion}` → `create`
- `GET /v10/cloud/mark/verify` → `verify`

## `com.fr.plugin.cloud.analytics.web.controller.CloudPopupResource`（2 条）

- `GET /market/popup/count` → `clickCount`
- `GET /market/popup/showPopup` → `showPopup`

## `com.fr.plugin.cloud.analytics.web.controller.CloudSolidResource`（12 条）

- `GET /v10/cloud/solid/content` → `config`
- `DELETE /v10/cloud/solid/daily` → `deleteSolidDaily`
- `GET /v10/cloud/solid/daily` → `getSolidDaily`
- `GET /v10/cloud/solid/daily/export` → `triggerExport`
- `POST /v10/cloud/solid/daily/export/plan` → `persistSolidDailyExportPlan`
- `POST /v10/cloud/solid/daily/mcc` → `persistSolidDailyMccPlan`
- `GET /v10/cloud/solid/daily/mcc/sync` → `getSolidDailyMccPlanSync`
- `GET /v10/cloud/solid/daily/pre-export` → `triggerPreExport`
- `GET /v10/cloud/solid/daily/upload` → `triggerUpload`
- `GET /v10/cloud/solid/period/content` → `periodContent`
- `GET /v10/cloud/solid/period/delete` → `periodDelete`
- `GET /v10/cloud/solid/period/manual` → `periodManual`

## `com.fr.plugin.cloud.analytics.web.controller.CloudStaticResource`（1 条）

- `GET /v10/cloud/file` → `getFile`

## `com.fr.plugin.config.visual.web.ConfigVisualController`（3 条）

- `GET /{version}/config/visual` → `getConfig`
- `POST /{version}/config/visual` → `setConfig`
- `GET /{version}/config/visual/hidden` → `getHiddenConfig`

## `com.fr.plugin.data.portal.controller.AnnouncementController`（5 条）

- `POST /data/portal/announcement` → `addAnnouncement`
- `GET /data/portal/announcement/list` → `getAnnouncementList`
- `POST /data/portal/announcement/remove/{id}` → `updateAnnouncement`
- `POST /data/portal/announcement/update/{id}` → `updateAnnouncement`
- `GET /data/portal/announcement/{portalId}` → `getAnnouncementByPortalId`

## `com.fr.plugin.data.portal.controller.AttachmentController`（5 条）

- `GET /data/portal/attach/quick/entry/icons` → `getIconList4QuickEntry`
- `POST /data/portal/attach/remove/quick/entry/{iconId}` → `deleteIcon4QuickEntry`
- `POST /data/portal/attach/remove/{portalId}/{iconId}` → `deleteIcon4Portal`
- `POST /data/portal/attach/upload/quick/entry` → `uploadAttach4QuickEntry`
- `POST /data/portal/attach/upload/{portalId}` → `uploadAttach4Portal`

## `com.fr.plugin.data.portal.controller.BIWidgetController`（5 条）

- `ANY /data/portal/template/bi/env` → `getWidgetEnv`
- `ANY /data/portal/template/bi/report/{reportId}/inner/widgets` → `getInnerWidgetsFromReportId`
- `GET /data/portal/template/bi/{entryId}/inner/widgets` → `getWidgetInnerList`
- `ANY /data/portal/template/bi/{entryId}/subject/report` → `getReportIdFromEntryId`
- `ANY /data/portal/template/bi/{entryId}/widgets` → `getWidgetList`

## `com.fr.plugin.data.portal.controller.CptWidgetParseController`（5 条）

- `GET /data/portal/url/report/chart/data/{entryId}` → `getEmbedChartData`
- `GET /data/portal/url/report/page/data/{entryId}` → `getCptData`
- `GET /data/portal/url/report/page/total/num/{entryId}` → `getTotalPage`
- `POST /data/portal/url/report/para/submit/{entryId}` → `submitParameter`
- `POST /data/portal/url/report/widget/interact/{entryId}` → `widgetInteract`

## `com.fr.plugin.data.portal.controller.CustomPortalController`（4 条）

- `POST /data/portal/custom/save` → `saveCustomPortal`
- `POST /data/portal/custom/{portalId}/close` → `closeCustomPortal`
- `POST /data/portal/custom/{portalId}/open` → `openCustomPortal`
- `POST /data/portal/custom/{portalId}/restore` → `restoreCustomPortal`

## `com.fr.plugin.data.portal.controller.FrmWidgetParseController`（5 条）

- `GET /data/portal/view/fit/form/chart/data/{entryId}` → `getElementCaseEmbedChartData`
- `POST /data/portal/view/fit/form/chart/write/html` → `getChartData`
- `POST /data/portal/view/fit/form/load/content` → `getElementCaseData`
- `POST /data/portal/view/fit/form/para/submit` → `submitParameter`
- `POST /data/portal/view/fit/form/widget/interact` → `getElementCaseEmbedChartConfig`

## `com.fr.plugin.data.portal.controller.NormalContentController`（4 条）

- `GET /data/portal/normal/hot/content` → `getHotContent`
- `GET /data/portal/normal/log/access/rank` → `getRecentTopOrBottomAccess`
- `GET /data/portal/normal/recent/use` → `getRecentUse`
- `GET /data/portal/normal/use/rank` → `getUseRank`

## `com.fr.plugin.data.portal.controller.PortalController`（15 条）

- `POST /data/portal` → `addDataPortal`
- `GET /data/portal/access` → `getEntryAccessData`
- `POST /data/portal/copy/{portalId}` → `copyDataPortal`
- `GET /data/portal/dynamic` → `getDynamicData`
- `GET /data/portal/list` → `listDataPortal`
- `POST /data/portal/remove/{portalId}` → `deleteDataPortal`
- `POST /data/portal/save` → `saveDataPortal`
- `POST /data/portal/{portalId}` → `editDataPortal`
- `GET /data/portal/{portalId}` → `getDataPortal`
- `POST /data/portal/{portalId}/collect` → `collectPortalUseInfo`
- `GET /data/portal/{portalId}/common` → `getDataPortal`
- `GET /data/portal/{portalId}/common/edit` → `enterEditCommonDataPortal`
- `GET /data/portal/{portalId}/common/view` → `previewCommonDataPortal`
- `GET /data/portal/{portalId}/edit` → `enterEditDataPortal`
- `GET /data/portal/{portalId}/view` → `previewDataPortal`

## `com.fr.plugin.data.portal.controller.PortalMobileController`（5 条）

- `POST /data/portal/mobile/address/save` → `saveMobileServerAddress`
- `GET /data/portal/mobile/entry/list` → `searchEntryListNodes`
- `GET /data/portal/mobile/{portalId}/common/edit` → `enterEditCommonDataPortal`
- `GET /data/portal/mobile/{portalId}/common/view` → `previewCommonDataPortal`
- `GET /data/portal/mobile/{portalId}/view` → `previewDataPortal`

## `com.fr.plugin.data.portal.controller.PortalSessionController`（2 条）

- `GET /data/portal/session/{portalId}/generate` → `generateSession`
- `GET/POST /data/portal/session/{sessionId}/close` → `closeSession`

## `com.fr.plugin.data.portal.controller.SearchController`（2 条）

- `POST /data/portal/search/mobile/history` → `addHistory`
- `GET /data/portal/search/mobile/history/{portalId}` → `historyList`

## `com.fr.plugin.data.portal.controller.SystemLogController`（3 条）

- `GET /data/portal/log/access/rank` → `getRecentTopOrBottomAccess`
- `POST /data/portal/report/frequency/log` → `searchReportFrequencyLog`
- `POST /data/portal/visit/system/log` → `searchVisitSystemLog`

## `com.fr.plugin.data.portal.controller.WidgetParseController`（3 条）

- `GET /data/portal/template/report/config/{entryId}` → `getWidgetConfigInfo`
- `GET /data/portal/template/report/config/{entryId}/{widgetName}` → `getWidgetConfigInfo`
- `GET /data/portal/template/{entryId}/widgets` → `getWidgetInfo`

## `com.fr.plugin.db.json.controller.JSONParamController`（1 条）

- `POST /{version}/json/param` → `getParams`

## `com.fr.plugin.decision.superuser.controller.SuperUserController`（4 条）

- `POST /{version}/superuser` → `addUser`
- `DELETE /{version}/superuser` → `deleteUsers`
- `PUT /{version}/superuser` → `editUser`
- `GET /{version}/superuser/list` → `getExtraUsers`

## `com.fr.plugin.fontprovider.decision.controller.FontManagerResource`（13 条）

- `POST /attach/font` → `uploadFont`
- `GET /attach/font/{type}/fallback` → `getFallback`
- `POST /attach/font/{type}/fallback/add` → `addFallback`
- `GET /attach/font/{type}/fallback/config` → `getConfig`
- `POST /attach/font/{type}/fallback/config` → `setConfig`
- `POST /attach/font/{type}/fallback/delete` → `deleteFallback`
- `GET /attach/font/{type}/fallback/list` → `getFallbackList`
- `POST /attach/font/{type}/fallback/sort` → `sortFallback`
- `GET /attach/fonts` → `list`
- `POST /attach/online/font` → `uploadOnlineFont`
- `POST /attach/online/font/delete` → `deleteOnlineFont`
- `GET /attach/online/font/{name}` → `onlineFont`
- `GET /attach/online/fonts` → `onlineList`

## `com.fr.plugin.fontprovider.decision.font.server.FontController`（1 条）

- `GET /{version}/platform/font` → `getFontFamily`

## `com.fr.plugin.mobile.web.server.handler.Html5GetConfigsHandler`（1 条）

- `GET /plugin/private/com.fr.plugin.mobile.web.v11/settings` → `handle`

## `com.fr.plugin.mobile.web.server.handler.Html5SetConfigsHandler`（1 条）

- `PUT /plugin/private/com.fr.plugin.mobile.web.v11/settings` → `handle`

## `com.fr.plugin.mobile.web.server.handler.Html5SetJoinProductPlanHandler`（1 条）

- `POST /url/mobile/set/joinplan` → `handle`

## `com.fr.plugin.mobile.web.server.handler.bi.Html5BIVIewHandler`（2 条）

- `GET /url/mobile/bi/share` → `handle`
- `GET /url/mobile/bi/view` → `handle`

## `com.fr.plugin.mobile.web.server.handler.fs.HTML5GetInfoHandler`（1 条）

- `GET /url/mobile/info` → `handle`

## `com.fr.plugin.mobile.web.server.handler.fs.Html5LoginHandler`（1 条）

- `GET /url/mobile` → `handle`

## `com.fr.plugin.mobile.web.server.handler.light.Html5LightAppHandler`（1 条）

- `GET /url/mobile/light` → `handle`

## `com.fr.plugin.mobile.web.server.handler.packagedApp.Html5CustomAppHandler`（2 条）

- `GET /url/mobile/packagedApp` → `handle`
- `GET /url/mobile/packagedApp/preview` → `preview`

## `com.fr.plugin.mobile.web.server.handler.plugin.Html5PluginCheckHandler`（1 条）

- `POST /url/mobile/checkPlugin` → `handle`

## `com.fr.plugin.mobile.web.server.handler.plugin.Html5PluginEmbResourceHandler`（1 条）

- `GET /url/mobile/plugin/emb` → `handle`

## `com.fr.plugin.mobile.web.server.handler.plugin.PluginCheckHandler`（1 条）

- `GET /url/mobile/check/plugin` → `handle`

## `com.fr.plugin.mobile.web.server.handler.view.Html5ScheduleHandler`（1 条）

- `GET /url/mobile/schedule/result` → `handle`

## `com.fr.plugin.report.system.check.resource.NetworkCheckResource`（19 条）

- `POST /network/component` → `addComponent`
- `DELETE /network/component` → `removeComponent`
- `PUT /network/component` → `updateComponent`
- `POST /network/component/detect` → `detect`
- `GET /network/component/detect/all` → `detectAll`
- `GET /network/component/detect/cancel` → `cancelDetect`
- `GET /network/components` → `getNetComponents`
- `GET /network/components/support` → `getSupportNetComponents`
- `POST /network/config` → `saveNetCheckConfig`
- `GET /network/info` → `getNetInfo`
- `DELETE /network/record` → `removeRecord`
- `POST /network/record` → `saveRecord`
- `GET /network/records` → `getRecords`
- `GET /network/state/clean` → `cleanState`
- `GET /network/test/chain` → `chain`
- `GET /network/test/cluster` → `cluster`
- `GET /network/test/download` → `download`
- `GET /network/test/ping` → `ping`
- `POST /network/test/upload` → `upload`

## `com.fr.plugin.security.enhance.check.fr.resource.SystemCheckResource`（3 条）

- `GET /client/security/schedule/config` → `getConfig`
- `POST /client/security/schedule/config/update` → `updateConfig`
- `POST /client/security/schedule/modify` → `modifyConfigFile`

## `com.fr.plugin.security.enhance.inspection.controller.InspectionController`（9 条）

- `GET /client/security/check/result/download` → `downloadReport`
- `POST /client/security/check/result/download/list` → `downloadReport1`
- `GET /client/security/check/result/list` → `getResultList`
- `GET /client/security/check/result/merge` → `getMergeResult`
- `GET /client/security/check/result/preview/report` → `getPreviewReport`
- `GET /client/security/check/result/status` → `triggerInspection`
- `GET /client/security/check/rules/config` → `getRuleConfig`
- `POST /client/security/check/rules/config` → `saveRuleConfig`
- `GET /client/security/check/rules/list` → `getRuleList`

## `com.fr.plugin.security.enhance.jspmonitor.controller.JspMonitorResource`（18 条）

- `GET /client/plugin/security-enhance/v11/jspmonitor/alert/statistics` → `getAlertStatistics`
- `GET /client/plugin/security-enhance/v11/jspmonitor/config` → `getConfig`
- `POST /client/plugin/security-enhance/v11/jspmonitor/config/update` → `updateConfig`
- `GET /client/plugin/security-enhance/v11/jspmonitor/health` → `healthCheck`
- `GET /client/plugin/security-enhance/v11/jspmonitor/metrics` → `getMetrics`
- `GET /client/plugin/security-enhance/v11/jspmonitor/paths` → `getWatchPaths`
- `GET /client/plugin/security-enhance/v11/jspmonitor/records` → `getRecords`
- `POST /client/plugin/security-enhance/v11/jspmonitor/records/clear` → `clearRecords`
- `POST /client/plugin/security-enhance/v11/jspmonitor/records/delete` → `deleteRecords`
- `GET /client/plugin/security-enhance/v11/jspmonitor/records/statistics` → `getStatistics`
- `GET /client/plugin/security-enhance/v11/jspmonitor/records/{recordId}` → `getRecordDetail`
- `POST /client/plugin/security-enhance/v11/jspmonitor/restart` → `restartMonitor`
- `POST /client/plugin/security-enhance/v11/jspmonitor/scan` → `triggerScan`
- `GET /client/plugin/security-enhance/v11/jspmonitor/scan/progress` → `getScanProgress`
- `POST /client/plugin/security-enhance/v11/jspmonitor/start` → `startMonitor`
- `GET /client/plugin/security-enhance/v11/jspmonitor/status` → `getStatus`
- `POST /client/plugin/security-enhance/v11/jspmonitor/stop` → `stopMonitor`
- `GET /client/plugin/security-enhance/v11/jspmonitor/threadpool/statistics` → `getThreadPoolStatistics`

## `com.fr.plugin.system.operation.check.fr.resource.SystemCheckResource`（3 条）

- `GET /url/systemcheck/config` → `getConfig`
- `PUT /url/systemcheck/config/update` → `updateConfig`
- `PUT /url/systemcheck/modify` → `modifyConfigFile`

## `com.fr.plugin.system.operation.crash.client.controller.FineOperationResource`（22 条）

- `POST /downtime/all/logs` → `getLogs`
- `GET /downtime/analysis` → `getAnalysisResult`
- `GET /downtime/change/port` → `portChangeAble`
- `GET /downtime/check` → `getCheckResult`
- `GET /downtime/config` → `getConfig`
- `PUT /downtime/config/update` → `updateConfig`
- `POST /downtime/dump` → `analyzeDump`
- `DELETE /downtime/dump` → `stopAnalyzeDump`
- `GET /downtime/dump/html` → `ganttHtml`
- `DELETE /downtime/dump/info` → `deleteAnalyzeDumpInfo`
- `GET /downtime/dump/info` → `getAnalyzeDumpInfo`
- `GET /downtime/dump/info/detail` → `getAnalyzeDumpInfoDetail`
- `GET /downtime/dump/info/detail/file` → `getAnalyzeDumpInfoFile`
- `GET /downtime/dump/info/progress` → `getAnalyzeDumpProgress`
- `GET /downtime/dump/record` → `getAnalyzeDumpFailInfo`
- `GET /downtime/dump/xmx` → `getDumpXmx`
- `PUT /downtime/dump/xmx` → `setDumpXmx`
- `POST /downtime/port/test` → `testPort`
- `GET /downtime/record` → `getRecordMetric`
- `GET /downtime/restart` → `restart`
- `GET /downtime/system/check` → `getSystemType`
- `GET /downtime/trigger/manual` → `triggerTodayAnalysis`

## `com.fr.plugin.system.operation.inspection.controller.InspectionController`（8 条）

- `PUT /ops/client/systemCheck/modify` → `modifyConfigFile`
- `GET /ops/client/systemCheck/result/download` → `downloadReport`
- `POST /ops/client/systemCheck/result/download/list` → `downloadReport1`
- `GET /ops/client/systemCheck/result/list` → `getResultList`
- `GET /ops/client/systemCheck/result/merge` → `getMergeResult`
- `GET /ops/client/systemCheck/result/preview/report` → `getPreviewReport`
- `GET /ops/client/systemCheck/result/status` → `triggerInspection`
- `POST /ops/client/systemCheck/trigger` → `trigger`

## `com.fr.plugin.system.operation.inspection.controller.OpsInspectionController`（1 条）

- `POST /ops/client/inspection/trigger` → `getConfig`

## `com.fr.plugin.system.operation.ops.controller.config.AuthConfigController`（6 条）

- `GET ops/client/config/address` → `getOpsAddress`
- `POST ops/client/config/connection` → `dockingOps`
- `GET ops/client/config/ignore/url` → `addAndGetIgnoreUrl`
- `PUT ops/client/config/signKey` → `setSignKey`
- `GET ops/client/config/signkey` → `setSignKey`
- `GET ops/client/config/state` → `getConnectState`

## `com.fr.plugin.system.operation.ops.controller.config.ContainerLogController`（2 条）

- `PUT container/log/config` → `configConsoleLog`
- `GET container/log/config` → `getContainerLogConfig`

## `com.fr.plugin.system.operation.ops.controller.ops.ClusterController`（5 条）

- `GET ops/client/cluster/node` → `getCurrentNodeInfo`
- `GET ops/client/cluster/port/check` → `checkPorts`
- `GET ops/client/cluster/status` → `getClusterStatus`
- `GET ops/client/cluster/url` → `getClusterUrlInfo`
- `GET ops/client/cluster/view` → `allChannelView`

## `com.fr.plugin.system.operation.ops.controller.ops.ConfigVisualController`（3 条）

- `GET /ops/client/config/visual` → `getConfig`
- `POST /ops/client/config/visual` → `setConfig`
- `GET /ops/client/config/visual/hidden` → `getHiddenConfig`

## `com.fr.plugin.system.operation.ops.controller.ops.FineOperationController`（6 条）

- `ANY /ops/client/operation/downtime/analysis` → `getCrashDetail`
- `GET /ops/client/operation/downtime/change/port` → `portChangeAble`
- `ANY /ops/client/operation/downtime/config` → `getConfig`
- `ANY /ops/client/operation/downtime/config/update` → `updateConfig`
- `ANY /ops/client/operation/downtime/record` → `getFuncMetric`
- `ANY /ops/client/operation/downtime/test/port` → `testPort`

## `com.fr.plugin.system.operation.ops.controller.ops.OpsController`（6 条）

- `ANY /ops/client/info/async` → `async`
- `GET /ops/client/info/cluster` → `createOpsConnection`
- `DELETE /ops/client/info/cluster` → `removeOpsConnection`
- `POST /ops/client/info/file` → `downloadFile`
- `POST /ops/client/info/file/upload` → `uploadFile`
- `POST /ops/client/info/sync` → `sync`

## `com.fr.plugin.system.operation.prometheus.controller.PromethusExporterResource`（2 条）

- `GET /metrics/once` → `getOnceMetric`
- `GET /metrics/schedule` → `getScheduleMetric`

## `com.fr.plugin.system.operation.skywalking.SkywalkingBrowserTraceController`（1 条）

- `POST /skywalking/browser/perfData` → `commitBrowserPerf`

## `com.fr.plugin.transform.web.controller.DuchampTransformRequestService`（5 条）

- `GET /view/duchamp/transform/details` → `getTransformProcess`
- `GET /view/duchamp/transform/result` → `getTransformResult`
- `GET /view/duchamp/transform/result/details` → `getTransformDetailList`
- `GET /view/duchamp/transform/result/details/export` → `exportTransformDetailList`
- `POST /view/duchamp/transform/start` → `start`

## `com.fr.plugin.weixin.server.controller.WeiXinController`（1 条）

- `ANY /plugin/public/com.fr.plugin.weixin/weixin/single/login` → `com.fr.plugin.weixin.server.controller.WeiXinController`

## `com.fr.plugin.wysiwyg.web.controller.DuchampComputeRequestService`（9 条）

- `GET/POST /view/duchamp/compute` → `computeById`
- `GET/POST /view/duchamp/compute/attribute` → `computeAttribute`
- `GET/POST /view/duchamp/compute/attribute/dependence/ds` → `parseAttributeDsDependence`
- `POST /view/duchamp/compute/attribute/dependence/font` → `parseAttributeFontDependence`
- `GET/POST /view/duchamp/compute/attribute/dependence/para` → `parseAttributeParaDependence`
- `POST /view/duchamp/compute/check/plain/computes` → `checkPlainComputes`
- `GET/POST /view/duchamp/compute/dependence` → `computeDependenceById`
- `POST /view/duchamp/compute/monitor/check` → `computeCheckMonitor`
- `POST /view/duchamp/compute/monitor/register` → `computeRegisterMonitor`

## `com.fr.plugin.wysiwyg.web.controller.DuchampMobileRequestService`（2 条）

- `GET /view/duchamp/mobile/integration/files/v2` → `getMobileInjectFiles`
- `GET /view/duchamp/mobile/qrPreview` → `getMobileQRPreviewDate`

## `com.fr.plugin.wysiwyg.web.controller.DuchampOffScreenRequestService`（10 条）

- `GET /view/duchamp/offScreen/clear` → `clear`
- `GET/POST /view/duchamp/offScreen/getAnswer` → `getAnswer`
- `GET/POST /view/duchamp/offScreen/getLocalIceCandidate` → `getLocalIceCandidate`
- `GET/POST /view/duchamp/offScreen/getOffer` → `getOffer`
- `GET/POST /view/duchamp/offScreen/getRemoteIceCandidate` → `getRemoteIceCandidate`
- `GET /view/duchamp/offScreen/isRemoteJoin` → `isRemoteJoin`
- `GET /view/duchamp/offScreen/joinRoom` → `joinRoom`
- `GET /view/duchamp/offScreen/remote/html` → `offScreen`
- `POST /view/duchamp/offScreen/saveMessage/{messageType}` → `saveMessageOnServer`
- `GET /view/duchamp/offScreen/signalingParameters` → `getOffScreenSignalingParameters`

## `com.fr.plugin.wysiwyg.web.controller.DuchampRequestService`（23 条）

- `GET/POST /view/duchamp/**` → `preview`
- `GET/POST /view/duchamp/chart/export` → `chartExport`
- `GET/POST /view/duchamp/chart/json` → `chartConfig`
- `POST /view/duchamp/check/missing/font/template` → `checkTemplateMissingFont`
- `POST /view/duchamp/check/missing/font/widget` → `checkWidgetMissingFont`
- `GET /view/duchamp/fit/form/attach/image` → `cptAttachImage`
- `GET/POST /view/duchamp/fit/form/chart/calculate/hyperlink` → `cptChartHyperlink`
- `GET/POST /view/duchamp/fit/form/chart/data` → `cptChartData`
- `POST /view/duchamp/focus/point/record` → `recordFocusPoint`
- `GET/POST /view/duchamp/getSessionID` → `getSessionID`
- `GET /view/duchamp/mapbox/blacklist` → `mapboxBlacklist`
- `GET /view/duchamp/parameters/names` → `getTemplateParameterNames`
- `GET /view/duchamp/resource/extra/font` → `getExtraFont`
- `GET/POST /view/duchamp/rpcfromdesigner` → `rpcFromDesigner`
- `POST /view/duchamp/serverInfo` → `getServerInfo`
- `GET /view/duchamp/sessionTimeout/reason` → `sessionTimeoutReason`
- `GET /view/duchamp/store` → `config`
- `POST /view/duchamp/tdt/tokenIndex` → `updateTiandituTokensIndex`
- `GET/POST /view/duchamp/widget/calculation` → `calculateWidget`
- `POST /view/duchamp/widget/create` → `createWidgetFile`
- `POST /view/duchamp/widget/export` → `widgetExport`
- `GET/POST /view/duchamp/widget/init` → `initWidget`
- `GET/POST /view/duchamp/widgets` → `widgets`

## `com.fr.plugin.wysiwyg.web.controller.DuchampResourceRequestService`（9 条）

- `GET /view/duchamp/resource` → `getResource`
- `GET /view/duchamp/resource/JSON43D` → `getJSON43DResource`
- `POST /view/duchamp/resource/delete` → `deleteCustomAssets2`
- `GET /view/duchamp/resource/font` → `getFont`
- `POST /view/duchamp/resource/length` → `resourceLength`
- `GET /view/duchamp/resource/locale` → `getLocale`
- `GET /view/duchamp/resource/preview` → `getResource4Preview`
- `POST /view/duchamp/resource/upload` → `uploadCustomAssets2`
- `GET /view/duchamp/resource/video` → `getVideoResource`

## `com.fr.plugin.wysiwyg.web.controller.DuchampReuseRequestService`（17 条）

- `POST /view/duchamp/reuse/apply/loginCheck` → `applyLoginCheck`
- `POST /view/duchamp/reuse/apply/v2/tpl` → `applyTplV2`
- `POST /view/duchamp/reuse/generate/widget` → `generateReuseWidget`
- `POST /view/duchamp/reuse/group` → `createGroup`
- `DELETE /view/duchamp/reuse/group` → `deleteGroup`
- `GET /view/duchamp/reuse/group` → `listGroups`
- `PUT /view/duchamp/reuse/group` → `renameGroup`
- `POST /view/duchamp/reuse/import/loginCheck` → `importLoginCheck`
- `POST /view/duchamp/reuse/item` → `createReuseResource`
- `DELETE /view/duchamp/reuse/item` → `deleteReuseResource`
- `POST /view/duchamp/reuse/item/cover` → `updateCoverImage`
- `POST /view/duchamp/reuse/item/info` → `updateItemInfo`
- `POST /view/duchamp/reuse/item/list` → `listReuseResource`
- `POST /view/duchamp/reuse/item/move` → `moveReuseResource`
- `GET /view/duchamp/reuse/read` → `readReuse`
- `GET/POST /view/duchamp/reuse/reload` → `reload`
- `GET /view/duchamp/reuse/resource/cover/image` → `getCoverImage`

## `com.fr.plugin.wysiwyg.web.controller.DuchampThemeRequestService`（8 条）

- `POST /view/duchamp/theme/apply/widgetStyle` → `applyTheme2Widget`
- `GET /view/duchamp/theme/chart/colors` → `getChartColors`
- `POST /view/duchamp/theme/chart/compute` → `computeChart`
- `DELETE /view/duchamp/theme/item` → `delete`
- `POST /view/duchamp/theme/item` → `update`
- `POST /view/duchamp/theme/item/copy` → `copy`
- `GET /view/duchamp/theme/list` → `list`
- `GET /view/duchamp/theme/locale` → `locale`

## `com.fr.plugin.wysiwyg.web.monitor.MonitorVideoService`（5 条）

- `GET /view/duchamp/monitor/check` → `checkJarEnv`
- `POST /view/duchamp/monitor/end` → `end`
- `GET/POST /view/duchamp/monitor/init` → `init`
- `GET/POST /view/duchamp/monitor/play` → `play`
- `POST /view/duchamp/monitor/start` → `start`

## `com.fr.swift.http.RealtimeController`（1 条）

- `POST /realtime/{fileKey}/{tableName}` → `insert`

## `com.fr.tolerance.service.AsyncEntryPreviewService`（1 条）

- `GET /{version}/entry/access/{entryId}` → `showEntry`

## `com.fr.tolerance.service.AsyncFormFitIsolationService`（33 条）

- `GET /view/fit/form/attach/download` → `attachmentDownload`
- `GET /view/fit/form/attach/image` → `getAttachImage`
- `GET /view/fit/form/attach/release` → `attachmentRelease`
- `POST /view/fit/form/attachment/upload` → `attachmentUpload`
- `POST /view/fit/form/batch/load/content` → `batchLoadReportContent`
- `POST /view/fit/form/chart/calculate/hyperlink` → `chartCalculateHyperlink`
- `GET /view/fit/form/chart/data` → `chartData`
- `GET /view/fit/form/chart/pop` → `chartPopIframe`
- `POST /view/fit/form/chart/write/html` → `chartWriteHtml`
- `GET /view/fit/form/check/occupancy` → `reportCheckOccupancy`
- `POST /view/fit/form/db/commit` → `dbCommit`
- `GET /view/fit/form/design/config` → `getDesignSize`
- `POST /view/fit/form/dynamic/para/submit` → `submitDynamicParameter`
- `GET /view/fit/form/edit/heartbeat` → `editHeartBeat`
- `POST /view/fit/form/export` → `exportEc`
- `GET /view/fit/form/export` → `exportForm`
- `GET /view/fit/form/fit/config` → `getFormFitConfig`
- `POST /view/fit/form/load/content` → `loadReportContent`
- `GET /view/fit/form/para/config` → `getParameterConfig`
- `POST /view/fit/form/para/submit` → `submitParameter`
- `GET /view/fit/form/params/query` → `queryFavoriteParams`
- `POST /view/fit/form/params/save` → `saveFavoriteParams`
- `POST /view/fit/form/pre/execute/elements` → `preExecuteElements`
- `POST /view/fit/form/recalculate/element/title` → `recalculateRelationWidget`
- `GET /view/fit/form/remote/evaluate` → `remoteEvaluate`
- `POST /view/fit/form/save` → `reportSave`
- `POST /view/fit/form/tab/execute` → `tabExecute`
- `GET /view/fit/form/tab/interact` → `tabsLoad`
- `GET /view/fit/form/tab/sequence/execute` → `tabSequenceExecute`
- `GET /view/fit/form/toolbar/image` → `getToolbarImage`
- `POST /view/fit/form/widget/data` → `getWidgetData`
- `POST /view/fit/form/widget/interact` → `getSourceValue`
- `POST /view/fit/form/widget/view/value` → `getWidgetValue`

## `com.fr.tolerance.service.AsyncReportIsolationService`（3 条）

- `ANY /view/form/**` → `previewForm`
- `ANY /view/report/**` → `previewFormlet`
- `ANY /view/report/**` → `previewReport`

## `com.fr.tolerance.service.CompatibleFormFitService`（2 条）

- `POST /view/fit/form/email/send` → `sendEmail`
- `GET /view/fit/form/session/close` → `closeSession`

## `com.fr.web.controller.AdaptiveController`（31 条）

- `GET /view/fit/form/attach/download` → `attachmentDownload`
- `GET /view/fit/form/attach/image` → `getAttachImage`
- `GET /view/fit/form/attach/release` → `attachmentRelease`
- `POST /view/fit/form/attachment/upload` → `attachmentUpload`
- `POST /view/fit/form/batch/load/content` → `batchLoadReportContent`
- `GET /view/fit/form/check/occupancy` → `reportCheckOccupancy`
- `POST /view/fit/form/db/commit` → `dbCommit`
- `GET /view/fit/form/design/config` → `getDesignSize`
- `POST /view/fit/form/dynamic/para/submit` → `submitDynamicParameter`
- `GET /view/fit/form/edit/heartbeat` → `editHeartBeat`
- `POST /view/fit/form/email/send` → `sendEmail`
- `POST /view/fit/form/export` → `exportEc`
- `GET /view/fit/form/export` → `exportForm`
- `GET /view/fit/form/fit/config` → `getFormFitConfig`
- `POST /view/fit/form/load/content` → `loadReportContent`
- `GET /view/fit/form/para/config` → `getParameterConfig`
- `POST /view/fit/form/para/submit` → `submitParameter`
- `GET /view/fit/form/params/query` → `queryFavoriteParams`
- `POST /view/fit/form/params/save` → `saveFavoriteParams`
- `POST /view/fit/form/pre/execute/elements` → `preExecuteElements`
- `POST /view/fit/form/recalculate/element/title` → `recalculateRelationWidget`
- `GET /view/fit/form/remote/evaluate` → `remoteEvaluate`
- `POST /view/fit/form/save` → `reportSave`
- `GET /view/fit/form/session/close` → `closeSession`
- `POST /view/fit/form/tab/execute` → `tabExecute`
- `GET /view/fit/form/tab/interact` → `tabsLoad`
- `GET /view/fit/form/tab/sequence/execute` → `tabSequenceExecute`
- `GET /view/fit/form/toolbar/image` → `getToolbarImage`
- `POST /view/fit/form/widget/data` → `getWidgetData`
- `POST /view/fit/form/widget/interact` → `getSourceValue`
- `POST /view/fit/form/widget/view/value` → `getWidgetValue`

## `com.fr.web.controller.BatchExecutionControlService`（3 条）

- `POST /parallel/config/minParallelBECount` → `setMinParallelBECount`
- `GET /parallel/log/download` → `download`
- `GET /parallel/log/model/toggle` → `toggle`

## `com.fr.web.controller.ChartAdaptiveRequestController`（4 条）

- `POST /view/fit/form/chart/calculate/hyperlink` → `chartCalculateHyperlink`
- `GET /view/fit/form/chart/data` → `chartData`
- `GET /view/fit/form/chart/pop` → `chartPopIframe`
- `POST /view/fit/form/chart/write/html` → `chartWriteHtml`

## `com.fr.web.controller.ChartCalculateHyperlinkService`（1 条）

- `POST /view/chart/calculate/hyperlink` → `getHyperlinkGroup`

## `com.fr.web.controller.ChartRefreshRelateDataService`（1 条）

- `POST /view/chart/relate/date` → `refreshRelateData`

## `com.fr.web.controller.ChartRequestService`（1 条）

- `POST /chart/chartAttr` → `config`

## `com.fr.web.controller.ChartWriteHtmlService`（1 条）

- `POST /view/chart/write/html` → `writeHtml`

## `com.fr.web.controller.DBCommitService`（1 条）

- `POST /view/report/dbCommit` → `dbCommit`

## `com.fr.web.controller.EmailSendService`（1 条）

- `POST report/email/send` → `sendEmail`

## `com.fr.web.controller.FormGetSourceValueService`（1 条）

- `POST /view/form/widget/interact` → `getSourceValue`

## `com.fr.web.controller.FormPreExecuteElementsService`（1 条）

- `POST /view/form/pre/execute/elements` → `preExecuteElements`

## `com.fr.web.controller.FormRecalculateRelationWidgetService`（1 条）

- `POST /view/form/recalculate/element/title` → `recalculateECTitle`

## `com.fr.web.controller.FormRequestService`（1 条）

- `ANY /view/form/**` → `preview`

## `com.fr.web.controller.PageRequestService`（3 条）

- `GET /view/report/v10/page/conf` → `getPageConfig`
- `GET /view/report/v10/page/data` → `getPageContent`
- `GET /view/report/v10/page/num` → `getPageNum`

## `com.fr.web.controller.PreviewInfoCollectResource`（1 条）

- `POST /preview/info/collect` → `collectPreviewInfo`

## `com.fr.web.controller.ReportRequestCompatibleService`（1 条）

- `ANY /view/ReportServer/**` → `preview`

## `com.fr.web.controller.ReportRequestService`（1 条）

- `ANY /view/report/**` → `preview`

## `com.fr.web.controller.ResultWorkBookOptimizationResource`（2 条）

- `GET /v10/result/workbook/optimization` → `getOptimizationConfig`
- `POST /v10/result/workbook/optimization` → `setOptimizationConfig`

## `com.fr.web.controller.ToolbarEmailSendService`（1 条）

- `POST /url/report/v9/email/sendmax` → `sendEmail`

## `com.fr.web.controller.WidgetRequestService`（1 条）

- `POST /view/widget/v10/data` → `getWidgetData`

## `com.fr.web.controller.cloud.CloudOperationResource`（4 条）

- `POST /v10/cloud/plugin/disk/installation` → `installPluginFromDisk`
- `GET /v10/cloud/plugin/installation` → `getInstalledPlugin`
- `PUT /v10/cloud/plugin/installation/status` → `changePluginStatus`
- `POST /v10/cloud/plugin/store/installation` → `installPlugin`

## `com.fr.web.controller.common.FileRequestService`（1 条）

- `GET /file` → `getFile`

## `com.fr.web.controller.common.ResourcesRequestService`（1 条）

- `GET /resources` → `getResources`

## `com.fr.web.controller.common.ShortURLService`（1 条）

- `ANY /url/**` → `handleShortURL`

## `com.fr.web.controller.decision.api.attach.AttachmentResource`（7 条）

- `POST /v10/attach/certificate/upload` → `uploadSecretKey`
- `POST /v10/attach/copy/{attachId}` → `copyImageAttach`
- `POST /v10/attach/download` → `downloadAttach`
- `GET /v10/attach/image/cache/{attachId}` → `showImageWithCache`
- `GET /v10/attach/image/{attachId}` → `showImage`
- `DELETE /v10/attach/remove/{attachId}` → `removeAttach`
- `POST /v10/attach/upload` → `uploadAttach`

## `com.fr.web.controller.decision.api.auth.AuthorityResource`（11 条）

- `POST /v10/authority/carrier` → `getAuthorityEntityByCarrier`
- `PUT /v10/authority/carrier/{carrierType}` → `updateAuthorityEntityByCarrier`
- `GET /v10/authority/config` → `getAuthorityConfig`
- `PUT /v10/authority/config` → `setAuthorityConfig`
- `GET /v10/authority/config/post` → `isPostAuthority`
- `POST /v10/authority/entity` → `getAuthorityCarrierByEntity`
- `POST /v10/authority/entity/open` → `getCarriersByEntity`
- `PUT /v10/authority/entity/{carrierType}` → `updateCarrierAuthorityByEntity`
- `POST /v10/authority/recovery` → `authorityRecovery`
- `POST /v10/authority/recovery/preview` → `authorityPreviewIfRecovery`
- `PUT /v10/authority/reuse` → `setAuthorityReuse`

## `com.fr.web.controller.decision.api.auth.LoginResource`（35 条）

- `POST /login` → `login`
- `GET /login` → `page`
- `POST /login/admin` → `addAdminUser`
- `PUT /login/captcha` → `checkLoginCaptcha`
- `POST /login/captcha` → `login`
- `GET /login/captcha` → `sendLoginCaptchaUnsafe`
- `POST /login/captcha/gain` → `sendLoginCaptchaUnsafe2`
- `POST /login/captcha/send` → `sendCaptchaWithTokenVerify`
- `POST /login/captcha/send/slider` → `sendCaptchaWithSliderVerify`
- `GET /login/config` → `getLoginConfig`
- `GET /login/cross/domain` → `crossDomainLogin`
- `POST /login/cross/domain` → `crossDomainLogin`
- `GET /login/image/base64/{attachId}` → `getImageBase64`
- `GET /login/image/{attachId}` → `showImage`
- `GET /login/info` → `getLastLoginInfo`
- `POST /login/info` → `saveLastLoginInfo`
- `GET /login/initialization` → `addAdminPage`
- `GET /login/password/strategy` → `getLoginPasswordStrategy`
- `GET /login/password/waring/time` → `getPasswordWaringTime`
- `POST /login/pwd/change` → `changePassword`
- `POST /login/pwd/change/current` → `changeCurrentUserPassword`
- `PUT /login/pwd/resetting` → `resetPasswordByToken`
- `GET /login/sessions` → `getLoginSessions`
- `GET /login/slider/info` → `createVerificationInfo`
- `POST /login/slider/verification` → `checkSliderVerification`
- `POST /login/third/auth` → `thirdAuthLogin`
- `GET /login/token/check` → `checkToken`
- `POST /login/usernames` → `getLoginUserNamesFromMobile`
- `GET /login/validation/tool` → `getLoginValidationTool`
- `POST /login/validation/tool` → `getLoginValidationToolSafe`
- `POST /logout` → `logout`
- `GET /logout/cross/domain` → `logout`
- `POST /logout/sessions` → `logoutSession`
- `GET /refresh/token` → `refreshToken`
- `POST /token/refresh` → `tokenRefresh`

## `com.fr.web.controller.decision.api.backup.BackupResource`（11 条）

- `POST /v10/backup/column/config` → `addCustomBackupLengthConfig`
- `GET /v10/backup/column/config` → `getCustomBackupLengthConfig`
- `GET /v10/backup/config` → `getBackupConfig`
- `PUT /v10/backup/config` → `setBackupConfig`
- `PUT /v10/backup/{moduleName}/auto/{open}` → `setAutoBackup`
- `DELETE /v10/backup/{moduleName}/delete` → `deleteBackupNodes`
- `GET /v10/backup/{moduleName}/info` → `getModuleBackupConfig`
- `POST /v10/backup/{moduleName}/manual` → `manualBackup`
- `PUT /v10/backup/{moduleName}/rename` → `renameBackupNode`
- `POST /v10/backup/{moduleName}/rollback/{id}` → `rollback`
- `GET /v10/backup/{moduleName}/status` → `getBackupNodeStatus`

## `com.fr.web.controller.decision.api.bbs.BBSResource`（2 条）

- `POST /v10/bbs/default/login` → `defaultLogin`
- `GET /v10/bbs/default/login` → `getLoginInfo`

## `com.fr.web.controller.decision.api.cluster.ClusterResource`（39 条）

- `POST /v10/cluster/close` → `closeCluster`
- `GET /v10/cluster/connection/protocol` → `getProtocol`
- `POST /v10/cluster/connection/{protocol}` → `setProtocol`
- `GET /v10/cluster/debug/locks` → `getLocks`
- `GET /v10/cluster/debug/locks/release` → `releaseLocks`
- `GET /v10/cluster/exception/config` → `getClusterExceptionWarningConfig`
- `PUT /v10/cluster/exception/config` → `setClusterExceptionWarningConfig`
- `GET /v10/cluster/file/arch/status` → `getFileArchStatus`
- `GET /v10/cluster/file/cache/mode` → `getCacheMode`
- `PUT /v10/cluster/file/cache/refresh` → `syncResourceCache`
- `PUT /v10/cluster/file/cache/{mode}` → `setCacheMode`
- `GET /v10/cluster/file/mode` → `getFileConsistenceMode`
- `GET /v10/cluster/file/service` → `getFileService`
- `POST /v10/cluster/file/service` → `setFileService`
- `POST /v10/cluster/file/service/test` → `testFileService`
- `PUT /v10/cluster/file/sync` → `syncResourceCache`
- `PUT /v10/cluster/file/sync/{nodeID}` → `setFileSyncCalibrationNode`
- `GET /v10/cluster/flush/all` → `flushAll`
- `GET /v10/cluster/flush/dirt` → `flushDirt`
- `GET /v10/cluster/flush/{key}` → `flushKey`
- `GET /v10/cluster/info` → `getClusterInfo`
- `GET /v10/cluster/mq/service` → `getMqService`
- `POST /v10/cluster/mq/service` → `testMqService`
- `POST /v10/cluster/mq/service/test` → `testMqService`
- `GET /v10/cluster/network/card/strategy` → `getNCSelectionStrategy`
- `POST /v10/cluster/network/card/{strategy}` → `setNCSelectionStrategy`
- `POST /v10/cluster/node` → `setClusterNode`
- `GET /v10/cluster/node/ip` → `setClusterNodeIp`
- `GET /v10/cluster/node/list` → `getAllClusterNodes`
- `GET /v10/cluster/nodes/refresh` → `nodesRefresh`
- `POST /v10/cluster/open` → `openCluster`
- `GET /v10/cluster/redirect/config` → `getClusterRedirectConfig`
- `PUT /v10/cluster/redirect/config` → `setClusterRedirectConfig`
- `GET /v10/cluster/redis/config` → `getRedisNameSpaceConfig`
- `PUT /v10/cluster/redis/config` → `setRedisNameSpaceConfig`
- `GET /v10/cluster/status` → `getClusterStatus`
- `GET /v10/cluster/status/service` → `getStatusService`
- `POST /v10/cluster/status/service` → `setStatusService`
- `POST /v10/cluster/status/service/test` → `testStatusService`

## `com.fr.web.controller.decision.api.config.AppearanceResource`（15 条）

- `POST /v10/config/appearance/entry` → `addCustomCoverIcon`
- `DELETE /v10/config/appearance/entry` → `deleteCustomCoverIcon`
- `GET /v10/config/appearance/entry` → `getCustomCoverIcon`
- `PUT /v10/config/appearance/entry/expansion` → `entryExpansion`
- `GET /v10/config/appearance/entry/expansion` → `getDirectoryExpansion`
- `PUT /v10/config/appearance/entry/style` → `editEntryCoverIcon`
- `GET /v10/config/appearance/entry/{entryId}` → `getEntrys`
- `GET /v10/config/appearance/login` → `getLoginConfig`
- `PUT /v10/config/appearance/login` → `setLoginConfig`
- `GET /v10/config/appearance/style` → `getStyleConfig`
- `PUT /v10/config/appearance/style` → `setStyleConfig`
- `PUT /v10/config/appearance/theme` → `setCurrentTheme`
- `PUT /v10/config/appearance/theme/subConfig` → `setThemeSubConfigById`
- `GET /v10/config/appearance/theme/subConfig/{themeId}` → `getThemeSubConfigById`
- `GET /v10/config/appearance/themes` → `getAllThemes`

## `com.fr.web.controller.decision.api.config.BasicParamResource`（4 条）

- `GET /v10/config/basic/param` → `getBasicParam`
- `PUT /v10/config/basic/param` → `setBasicParam`
- `GET /v10/config/visualization/param` → `getVisualizationParam`
- `PUT /v10/config/visualization/param/{category}` → `setVisualizationParam`

## `com.fr.web.controller.decision.api.config.CacheResource`（4 条）

- `GET /v10/config/cache` → `getCacheConfig`
- `PUT /v10/config/cache` → `setCacheConfig`
- `GET /v10/config/cache/template` → `getCacheReloadTemplate`
- `PUT /v10/config/cache/template/{reload}` → `setCacheReloadTemplate`

## `com.fr.web.controller.decision.api.config.ConnectionCatalogNodeResource`（19 条）

- `GET /connection/catalog/auth/tree` → `getAuthTree`
- `GET /connection/catalog/datasource/type/list` → `getDatasourceTypeList`
- `POST /connection/catalog/entity/copy` → `copyEntity`
- `POST /connection/catalog/entity/create` → `createEntity`
- `POST /connection/catalog/entity/delete` → `deleteEntity`
- `POST /connection/catalog/entity/move` → `moveEntity`
- `POST /connection/catalog/entity/name` → `nameEntity`
- `POST /connection/catalog/entity/rename` → `renameEntity`
- `POST /connection/catalog/entity/save` → `saveEntity`
- `GET /connection/catalog/favorites` → `getFavorites`
- `GET /connection/catalog/name/list` → `getAllConnectionName`
- `GET /connection/catalog/node` → `getNode`
- `POST /connection/catalog/package/create` → `createPackage`
- `POST /connection/catalog/package/delete` → `deletePackage`
- `POST /connection/catalog/package/rename` → `renamePackage`
- `POST /connection/catalog/package/save` → `savePackage`
- `GET /connection/catalog/pool/list` → `getPoolList`
- `GET /connection/catalog/tree` → `getTree`
- `POST /connection/catalog/view/list` → `getViewList`

## `com.fr.web.controller.decision.api.config.ConnectionFunctionResource`（1 条）

- `GET /connection/function/info` → `getInfo`

## `com.fr.web.controller.decision.api.config.ConnectionGpLoadResource`（2 条）

- `GET /connection/gpload/node/ip` → `getIp`
- `GET /connection/gpload/node/list` → `getNodes`

## `com.fr.web.controller.decision.api.config.ConnectionPolarsEngineResource`（2 条）

- `GET /connection/polars/engine/node/ip` → `getIp`
- `GET /connection/polars/engine/node/list` → `getNodes`

## `com.fr.web.controller.decision.api.config.ConnectionsResource`（26 条）

- `POST /v10/config/connection` → `addConnectionsConfig`
- `DELETE /v10/config/connection` → `deleteConnectionInfo`
- `PUT /v10/config/connection` → `updateConnectionInfo`
- `POST /v10/config/connection/cluster/test` → `testConnection`
- `POST /v10/config/connection/cluster/test/cancel` → `clusterCancelTestConnection`
- `GET /v10/config/connection/databasetype/limit` → `getDatabaseTypeLimited`
- `POST /v10/config/connection/driver/path` → `getDriverLoadPath`
- `POST /v10/config/connection/generic/test` → `testConnectionWithoutValidate`
- `POST /v10/config/connection/jdy/app/all` → `getAllAppList`
- `POST /v10/config/connection/jdy/ssl/cert/upload` → `uploadJDYSSLCertificate`
- `GET /v10/config/connection/kdc/timeout` → `getKdcTimeout`
- `PUT /v10/config/connection/kdc/timeout` → `setKdcTimeout`
- `GET /v10/config/connection/lic/info` → `getConnectionLicInfo`
- `GET /v10/config/connection/list` → `getConnectionsInfos`
- `GET /v10/config/connection/list/{privilegeType}` → `getConnectionsInfos`
- `GET /v10/config/connection/pool/info` → `getConnectionPoolInfo`
- `GET /v10/config/connection/principals` → `getPrincipals`
- `POST /v10/config/connection/switch/principal` → `switchPrincipal`
- `POST /v10/config/connection/test` → `testConnectionData`
- `POST /v10/config/connection/test/cancel` → `cancelTestConnection`
- `POST /v10/config/connection/test/cluster/all` → `testConnectionWithValidate`
- `GET /v10/config/connection/test/driver/conflict` → `testDriverConflict`
- `POST /v10/config/connection/upload/keytab` → `uploadKeytab`
- `POST /v10/config/connection/upload/krb5` → `uploadKrb5`
- `GET /v10/config/connection/useJaas` → `setJaas`
- `GET /v10/config/connection/{connectionId}/status` → `shutdownConnection`

## `com.fr.web.controller.decision.api.config.EmailResource`（7 条）

- `POST /v10/config/email/account` → `addEmailAccount`
- `DELETE /v10/config/email/account` → `removeEmailAccount`
- `PUT /v10/config/email/account` → `updateEmailAccount`
- `GET /v10/config/email/account/all` → `getAllEmailAccount`
- `GET /v10/config/email/account/default` → `getDefaultAccount`
- `POST /v10/config/email/account/default` → `setDefaultAccount`
- `POST /v10/config/email/cmd/test` → `testEmail`

## `com.fr.web.controller.decision.api.config.EncryptionResource`（5 条）

- `PUT /v10/encryption/action` → `changePasswordStrategy`
- `GET /v10/encryption/page` → `page`
- `GET /v10/encryption/seed/status` → `getSeedTransformStatus`
- `PUT /v10/encryption/seed/update` → `updateSeed`
- `GET /v10/encryption/status` → `getStatus`

## `com.fr.web.controller.decision.api.config.FineAppConnectionsResource`（10 条）

- `POST /v10/config/connection/fineapp/buildurl` → `buildFineappUrl`
- `POST /v10/config/connection/fineapp/clear` → `clearFineapp`
- `GET /v10/config/connection/fineapp/credentials/info` → `info`
- `GET /v10/config/connection/fineapp/lic/info` → `licInfo`
- `GET /v10/config/connection/fineapp/list` → `listFineappConnect`
- `GET /v10/config/connection/fineapp/point/url` → `buildPointsUrl`
- `GET /v10/config/connection/fineapp/points` → `getFineappPoints`
- `GET /v10/config/connection/fineapp/points/{connName}` → `getAccountPointsByConn`
- `GET /v10/config/connection/fineapp/refresh` → `refresh`
- `GET /v10/config/connection/fineapp/server/reachable` → `dmServerReachable`

## `com.fr.web.controller.decision.api.config.IntelliReleaseResource`（2 条）

- `GET /v10/config/intelligence/release` → `getIntelligenceReleaseConfig`
- `PUT /v10/config/intelligence/release` → `setIntelligenceReleaseConfig`

## `com.fr.web.controller.decision.api.config.LifecycleResource`（2 条）

- `GET /v10/config/lifecycle` → `getLifecycleConfig`
- `PUT /v10/config/lifecycle` → `setLifecycleConfig`

## `com.fr.web.controller.decision.api.config.LoginConfigResource`（2 条）

- `GET /v10/config/login` → `getLoginConfig`
- `PUT /v10/config/login` → `setLoginConfig`

## `com.fr.web.controller.decision.api.config.LoginLockResource`（4 条）

- `GET /v10/config/login/lock` → `getLoginLockSetting`
- `PUT /v10/config/login/lock` → `setLoginLockSetting`
- `GET /v10/login/lock` → `getLoginLockList`
- `DELETE /v10/login/unlock` → `unlockByIds`

## `com.fr.web.controller.decision.api.config.LoginVerificationResource`（2 条）

- `GET /v10/config/login/verification` → `getLoginVerificationSetting`
- `PUT /v10/config/login/verification` → `setLoginVerificationSetting`

## `com.fr.web.controller.decision.api.config.PSIResource`（4 条）

- `GET /v10/config/psi` → `getPSIConfig`
- `PUT /v10/config/psi` → `setPSIConfig`
- `PUT /v10/config/psi/escapedchars` → `setPSICharacterConfig`
- `PUT /v10/config/psi/keywords` → `setPSIKeywordConfig`

## `com.fr.web.controller.decision.api.config.PasswordStrategyResource`（2 条）

- `GET /v10/config/password/strategy` → `getPasswordStrategy`
- `PUT /v10/config/password/strategy` → `setPasswordStrategy`

## `com.fr.web.controller.decision.api.config.SMSResource`（3 条）

- `GET /v10/config/sms` → `getSMSConfig`
- `PUT /v10/config/sms` → `setSMSConfig`
- `POST /v10/config/sms/test` → `smsTest`

## `com.fr.web.controller.decision.api.data.transfer.TransferDataResource`（8 条）

- `GET /v10/data/transference/connection/list` → `getConnectionList`
- `GET /v10/data/transference/dataset/list` → `getDataSetList`
- `GET /v10/data/transference/entry/tree` → `getEntryTree`
- `POST /v10/data/transference/export` → `exportData`
- `GET /v10/data/transference/export/progress` → `dataExportProgress`
- `POST /v10/data/transference/import` → `importData`
- `GET /v10/data/transference/import/infos` → `getImportDataInformation`
- `POST /v10/data/transference/relation/resources` → `getEntityRelatedResources`

## `com.fr.web.controller.decision.api.dataset.DataSetResource`（17 条）

- `POST /v10/dataset` → `addDataSet`
- `DELETE /v10/dataset` → `deleteDataSet`
- `GET /v10/dataset` → `getAllDataSets`
- `PUT /v10/dataset` → `updateDataSet`
- `GET /v10/dataset/desensitization/config` → `getDesensitizationConfig`
- `POST /v10/dataset/desensitization/config` → `saveDesensitizationConfig`
- `GET /v10/dataset/desensitization/options` → `getDesensitizationOptions`
- `POST /v10/dataset/file/test` → `testFilePath`
- `GET /v10/dataset/file/verification` → `verification`
- `GET /v10/dataset/files` → `getFileList`
- `POST /v10/dataset/param` → `refreshParameters`
- `POST /v10/dataset/preview` → `preview`
- `POST /v10/dataset/preview/exist` → `previewExsitDataSet`
- `POST /v10/dataset/upload` → `upload`
- `POST /v10/dataset/xml/tree` → `xmlPointTree`
- `GET /v10/serverdatasets` → `getServerDataSets`
- `GET /v10/{datasetname}/datasetcolumns` → `getDataSetColumns`

## `com.fr.web.controller.decision.api.deployment.DeploymentResource`（4 条）

- `POST /v10/deployment/check` → `reDetect`
- `DELETE /v10/deployment/component/config` → `removeClusterComponentConfig`
- `GET /v10/deployment/guide` → `collectInfo`
- `GET /v10/deployment/recommendation` → `recommend`

## `com.fr.web.controller.decision.api.disk.DiskOperateResource`（18 条）

- `POST /disk/operate/auto/setting/get` → `getAutoCleanConf`
- `POST /disk/operate/auto/setting/save` → `saveAutoCleanConf`
- `POST /disk/operate/capacity/config/get` → `getDiskCapacityConf`
- `POST /disk/operate/capacity/config/save` → `saveDiskCapacityConf`
- `POST /disk/operate/capacity/result/get` → `getDiskCapacity`
- `POST /disk/operate/clean/result/get` → `getCleanResult`
- `POST /disk/operate/clean/start` → `startClean`
- `POST /disk/operate/clean/status` → `getCleanStatus`
- `POST /disk/operate/clean/stop` → `endClean`
- `POST /disk/operate/scan/dir` → `getScanDir`
- `POST /disk/operate/scan/restart` → `restartScan`
- `POST /disk/operate/scan/result/get` → `getScanResult`
- `POST /disk/operate/scan/result/size` → `getScanOverview`
- `POST /disk/operate/scan/start` → `startScan`
- `POST /disk/operate/scan/status` → `getScanStatus`
- `POST /disk/operate/scan/stop` → `endScan`
- `POST /disk/operate/status/get` → `getStatus`
- `POST /disk/operate/status/init` → `initStatus`

## `com.fr.web.controller.decision.api.driver.manager.DriverManagerResource`（8 条）

- `POST /v10/drivers` → `addDriver`
- `DELETE /v10/drivers` → `deleteDriver`
- `PUT /v10/drivers` → `updateDriver`
- `GET /v10/drivers/list` → `getDrivers`
- `DELETE /v10/drivers/remove/jar` → `removeJarFile`
- `GET /v10/drivers/simple/list` → `getDriverSimpleInfo`
- `GET /v10/drivers/sync` → `syncDriverMap`
- `POST /v10/drivers/upload` → `upload`

## `com.fr.web.controller.decision.api.entry.DecisionMgrResource`（2 条）

- `GET /v10/decision/modules` → `getDecisionMgrModule`
- `GET /v10/decision/modules/{privilegeType}` → `getDecisionMgrModule`

## `com.fr.web.controller.decision.api.entry.DirectoryResource`（3 条）

- `GET /v10/directory` → `searchDirectoryEntryTreeNodes`
- `PUT /v10/directory/{directoryId}` → `editDirectory`
- `POST /v10/{pId}/directory` → `addDirectory`

## `com.fr.web.controller.decision.api.entry.EntryResource`（16 条）

- `DELETE /v10/entries` → `deleteEntries`
- `GET /v10/entries` → `getEntries`
- `PUT /v10/entries` → `moveEntries`
- `GET /v10/entries/all` → `getAllEntries`
- `GET /v10/entry` → `getEntryById`
- `PUT /v10/entry` → `moveEntry`
- `GET /v10/entry/access/{entryId}` → `showEntry`
- `POST /v10/entry/access/{entryId}` → `showEntryPost`
- `GET /v10/entry/list` → `searchEntryListNodes`
- `GET /v10/entry/roots` → `getEntryRootNodes`
- `GET /v10/entry/tree` → `searchEntryTreeNodes`
- `GET /v10/entry/tree/{entryType}` → `getEntryTreeByEntryType`
- `GET /v10/view/entry/tree` → `getEntryTree`
- `GET /v10/{directoryId}/entries` → `getEntryTreeNodes`
- `GET /v10/{directoryId}/entries/{privilegeType}` → `getEntryTreeNodes`
- `GET /v10/{directoryId}/entries/{privilegeType}/{entryType}` → `getChildEntryByAuthorityAndEntryType`

## `com.fr.web.controller.decision.api.entry.FavoriteResource`（3 条）

- `GET /v10/favorite/entry/list` → `showFavoriteEntry`
- `POST /v10/favorite/entry/{entryId}` → `addFavoriteEntry`
- `DELETE /v10/favorite/entry/{entryId}` → `removeFavoriteEntry`

## `com.fr.web.controller.decision.api.entry.FileEntryResource`（1 条）

- `PUT /v10/file/{fileId}` → `editFileEntry`

## `com.fr.web.controller.decision.api.entry.HomePageResource`（5 条）

- `POST /v10/homepage` → `addHomePage`
- `DELETE /v10/homepage/{homepageId}` → `deleteHomePage`
- `PUT /v10/homepage/{homepageId}` → `editHomePage`
- `GET /v10/homepages` → `getHomePages`
- `GET /v10/homepages/{privilegeType}` → `getHomePages`

## `com.fr.web.controller.decision.api.entry.LinkResource`（2 条）

- `PUT /v10/link/{linkId}` → `editLink`
- `POST /v10/{directoryId}/link` → `addLink`

## `com.fr.web.controller.decision.api.file.FileNodeResource`（3 条）

- `GET /v10/certificates/all` → `getResourcesTreeNodes`
- `GET /v10/classes` → `getClassTreeNodes`
- `GET /v10/classes/all` → `getAllClassTreeNodes`

## `com.fr.web.controller.decision.api.international.InternationalResource`（6 条）

- `POST /v10/i18n` → `addInternationalRecords`
- `PUT /v10/i18n` → `editInternationalRecords`
- `DELETE /v10/i18n` → `removeInternationalRecords`
- `DELETE /v10/i18n/all` → `removeAllInternationalRecords`
- `GET /v10/i18n/list` → `getInternationalList`
- `GET /v10/i18n/map` → `getInternationalMap`

## `com.fr.web.controller.decision.api.log.LogDownloadResource`（6 条）

- `POST /v10/compress/fanruanlog` → `compressFanruanLog`
- `POST /v10/download/fanruanlog` → `downloadFanruanLog`
- `POST /v10/download/logtypes` → `getDownloadLogTypes`
- `POST /v10/envinfo/download` → `downloadInformationXML`
- `POST /v10/envinfo/export` → `createInformationXML`
- `POST /v10/logs/path` → `getDownloadLogPath`

## `com.fr.web.controller.decision.api.log.LogResource`（5 条）

- `POST /v10/log/clean/{time}` → `cleanLog`
- `GET /v10/log/config` → `getLogConfig`
- `PUT /v10/log/config` → `setLogConfig`
- `GET /v10/log/size` → `refreshLogSize`
- `GET /v10/log/state` → `getDBInfo`

## `com.fr.web.controller.decision.api.map.edit.MapEditResource`（19 条）

- `GET /map/edit` → `page`
- `POST /map/entry` → `addEntry`
- `DELETE /map/entry` → `deleteEntry`
- `PUT /map/entry` → `renameEntry`
- `POST /map/excelData` → `importExcelData`
- `POST /map/folder` → `getFolder`
- `POST /map/image/v10` → `saveImage`
- `GET /map/json` → `getJSON`
- `POST /map/json` → `saveJSON`
- `POST /map/layer` → `addLayerEntry`
- `DELETE /map/layer` → `deleteLayerEntry`
- `PUT /map/layer` → `renameLayerEntry`
- `POST /map/layer/AMAP` → `saveAMAPLayerEntry`
- `POST /map/layer/GIS` → `saveTileLayerEntry`
- `POST /map/layer/WMS` → `saveWMSLayerEntry`
- `POST /map/layer/WMSLayer` → `getWMSLayerEntry`
- `POST /map/layer/WMTS` → `saveWMTSLayerEntry`
- `GET /map/mapbox/info` → `getMapBoxToken`
- `POST /map/reload` → `reload`

## `com.fr.web.controller.decision.api.message.MessageResource`（6 条）

- `DELETE/POST /v10/message/delete/all/{type}` → `deleteAllMessages`
- `DELETE/POST /v10/message/delete/{type}` → `deleteMessages`
- `GET /v10/message/list` → `getMessages`
- `PUT /v10/message/readed` → `updateReaded`
- `PUT /v10/message/toasted` → `updateToasted`
- `GET /v10/message/unread` → `getUnreadMessages`

## `com.fr.web.controller.decision.api.migration.MigrationResource`（11 条）

- `PUT /v10/migration/action` → `startTransfer`
- `PUT /v10/migration/check` → `checkDataExist`
- `GET /v10/migration/cluster/check` → `checkClusterEnvironment`
- `GET /v10/migration/config/finedb` → `getFineDBConfig`
- `POST /v10/migration/config/finedb` → `updateFineDBConfig`
- `GET /v10/migration/dialect` → `getDialectClasses`
- `GET /v10/migration/page` → `page`
- `GET /v10/migration/schemas` → `getSchemas`
- `GET /v10/migration/status` → `getStatus`
- `POST /v10/migration/switch` → `switchDBConfig`
- `PUT /v10/migration/test` → `testDBConnection`

## `com.fr.web.controller.decision.api.mobile.DeviceResource`（7 条）

- `POST /v10/mobile/device` → `addDevice`
- `DELETE /v10/mobile/device` → `deleteDevice`
- `GET /v10/mobile/device` → `getDeviceUnsafe`
- `PUT /v10/mobile/device` → `updateDevice`
- `GET /v10/mobile/device/config` → `getDeviceConfig`
- `PUT /v10/mobile/device/config` → `setDeviceConfig`
- `POST /v10/mobile/device/list` → `getDevice`

## `com.fr.web.controller.decision.api.mobile.MobileResource`（37 条）

- `GET /v10/mobile/app/login/integrity/check` → `getAppLoginIntegrityCheckConfig`
- `PUT /v10/mobile/app/login/integrity/check` → `setAppLoginIntegrityCheckConfig`
- `GET /v10/mobile/app/msg/proxy` → `getAppMsgProxy`
- `PUT /v10/mobile/app/msg/proxy` → `setAppMsgProxy`
- `GET /v10/mobile/app/upgrade/config` → `getAppUpgradeConfig`
- `PUT /v10/mobile/app/upgrade/config` → `setAppConfig`
- `GET /v10/mobile/bi/component/height` → `getBiComponentHeight`
- `GET /v10/mobile/config/theme` → `getThemeConfig`
- `POST /v10/mobile/config/theme` → `setTheme`
- `GET /v10/mobile/custom/login` → `getCustomLoginConfig`
- `PUT /v10/mobile/custom/login` → `setCustomLoginConfig`
- `GET /v10/mobile/directory/style/settings` → `getSelectedStyleSettings`
- `GET /v10/mobile/entries` → `getAllEntries`
- `GET /v10/mobile/entry/banner` → `getBanner`
- `GET /v10/mobile/entry/icon/{nodeIcon}` → `showNodeIcon`
- `GET /v10/mobile/entry/template` → `getTemplate`
- `GET /v10/mobile/extra/node/config` → `getExtraNodeConfig`
- `GET /v10/mobile/global/config` → `getGlobalConfig`
- `GET /v10/mobile/image/{attachId}` → `getImage`
- `GET /v10/mobile/launch/image` → `getLaunchImg`
- `PUT /v10/mobile/launch/image` → `setLaunchImg`
- `GET /v10/mobile/launch/{device}` → `getLaunchImg`
- `POST /v10/mobile/launch/{device}` → `setLaunchImg`
- `PUT /v10/mobile/modules` → `addModulesConfig`
- `DELETE /v10/mobile/modules` → `deleteModulesConfig`
- `GET /v10/mobile/modules` → `getModulesConfig`
- `POST /v10/mobile/modules` → `setModulesConfig`
- `GET /v10/mobile/modules/available/check` → `checkModulesAvailable`
- `GET /v10/mobile/plugins` → `getAllAvailablePlugins`
- `GET /v10/mobile/plugins/download` → `downloadPluginBundles`
- `GET /v10/mobile/productPlan` → `getProductPlan`
- `PUT /v10/mobile/productPlan` → `setProductPlan`
- `GET /v10/mobile/push/terminals` → `getPushTerminals`
- `GET /v10/mobile/qrcode` → `getQRCodeConfig`
- `PUT /v10/mobile/qrcode` → `setQRCodeConfig`
- `GET /v10/mobile/socket` → `getWebSocketInfo`
- `GET /v10/mobile/theme` → `getActiveThemeInfo`

## `com.fr.web.controller.decision.api.mobile.OtherResource`（2 条）

- `GET /v10/mobile/config/others` → `getSettings`
- `PUT /v10/mobile/config/others` → `setSettings`

## `com.fr.web.controller.decision.api.mobile.config.entry.MobileEntryResource`（12 条）

- `GET /v10/mobile/config/entry` → `getEntryConfig`
- `POST /v10/mobile/config/entry` → `setEntryConfig`
- `POST /v10/mobile/config/entry/banner` → `addBanner`
- `GET /v10/mobile/config/entry/banner` → `getBannerList`
- `DELETE /v10/mobile/config/entry/banner/{bannerId}` → `deleteBanner`
- `PUT /v10/mobile/config/entry/banner/{bannerId}` → `updateBanner`
- `POST /v10/mobile/config/entry/icon` → `addCustomIcon`
- `GET /v10/mobile/config/entry/icon/list/custom` → `getIconList`
- `DELETE /v10/mobile/config/entry/icon/{iconId}` → `deleteCustomIcon`
- `GET /v10/mobile/config/entry/style` → `getStyleList`
- `GET /v10/mobile/config/entry/style/t9/settings` → `getT9StyleSettings`
- `POST /v10/mobile/config/entry/style/t9/settings` → `setT9StyleConfig`

## `com.fr.web.controller.decision.api.plugin.PluginResource`（14 条）

- `POST /v10/plugin/disk/installation` → `installDiskPlugin`
- `PUT /v10/plugin/disk/installation` → `updateDiskPlugin`
- `GET /v10/plugin/installation` → `getInstallationPluginList`
- `DELETE /v10/plugin/installation` → `uninstallPlugin`
- `PUT /v10/plugin/installation/all/status` → `changeAllInstallPluginStatus`
- `PUT /v10/plugin/installation/status` → `changeInstallPluginStatus`
- `GET /v10/plugin/installation/status` → `getInstallPluginStatusList`
- `GET /v10/plugin/installation/update` → `getInstallPluginUpdateList`
- `GET /v10/plugin/store` → `getStorePluginList`
- `GET /v10/plugin/store/category` → `getStorePluginCategory`
- `POST /v10/plugin/store/installation` → `installStorePlugin`
- `PUT /v10/plugin/store/installation` → `updateStorePlugin`
- `GET /v10/plugin/store/search` → `searchStorePlugin`
- `GET /v10/plugin/uninstall` → `getChargeUninstallPluginList`

## `com.fr.web.controller.decision.api.plugin.PluginStoreResource`（9 条）

- `GET /v10/plugin/store/init` → `initPluginStore`
- `DELETE /v10/plugin/store/login` → `clearLoginInfo`
- `GET /v10/plugin/store/login` → `getLoginInfo`
- `POST /v10/plugin/store/login` → `loginPluginStore`
- `GET /v10/plugin/store/login/url` → `getLoginURL`
- `POST /v10/plugin/store/logout` → `postLogout`
- `GET /v10/plugin/store/project` → `getProjectInfo`
- `POST /v10/plugin/store/update` → `updatePluginStore`
- `GET /v10/plugin/store/url` → `getStoreURL`

## `com.fr.web.controller.decision.api.prewarning.PrewarningResource`（10 条）

- `GET /v10/warning/preview` → `getPrewarningConfig`
- `PUT /v10/warning/preview` → `setPrewarningConfig`
- `GET /v10/warning/preview/info/collector` → `getSystemInfoCollector`
- `POST /v10/warning/preview/info/collector` → `setSystemInfoCollector`
- `GET /v10/warning/preview/memory/high` → `isMemoryHighLoad`
- `GET /v10/warning/preview/memory/percent` → `getPercent`
- `GET /v10/warning/preview/session/kill` → `getKillSession`
- `DELETE /v10/warning/preview/session/kill` → `killSessionById`
- `GET /v10/warning/preview/session/live` → `getLiveSession`
- `GET /v10/warning/preview/total/memory` → `getTotalMemory`

## `com.fr.web.controller.decision.api.redirect.RedirectReplyResource`（1 条）

- `GET /v10/redirect/reply/node/id` → `getCurrentClusterNodeId`

## `com.fr.web.controller.decision.api.register.RegisterResource`（34 条）

- `POST /v10/register/attach/upload` → `uploadAttachLic`
- `POST /v10/register/fail/record/add` → `addRegisterFailRecord`
- `GET /v10/register/generate/certificate` → `generateServiceCertificate`
- `GET /v10/register/info` → `getRegisterInfo`
- `POST /v10/register/info/all/exportation` → `exportRegisterInfoAsZip`
- `GET /v10/register/info/concurrency` → `getConcurrencyInfo`
- `GET /v10/register/info/function` → `getFunctionDetailList`
- `GET /v10/register/info/function/plugin` → `getPluginPackages`
- `GET /v10/register/info/license` → `getLicenseInfo`
- `GET /v10/register/info/local` → `getLocalRegisterInfo`
- `GET /v10/register/info/plugins` → `getPluginRegisterInfo`
- `GET /v10/register/info/project/contents` → `getProjectContents`
- `GET /v10/register/lead/container` → `needLeadLocalContainerRegister`
- `POST /v10/register/license/captcha` → `verifyCaptcha`
- `GET /v10/register/license/captcha/refresh` → `refreshCaptcha`
- `PUT /v10/register/license/detect` → `uploadRegisterLic`
- `GET /v10/register/license/dongle/connect` → `connectDongleLicense`
- `GET /v10/register/license/dongle/validate` → `validateDongleLicense`
- `PUT /v10/register/license/upload` → `uploadRegisterLic`
- `GET /v10/register/module/info` → `getAllModuleInfo`
- `POST /v10/register/module/remind` → `moduleRemind`
- `POST /v10/register/module/remind/config` → `setModuleRemindConfig`
- `GET /v10/register/module/remind/tip` → `getModuleRemindTips`
- `POST /v10/register/plugin/attach/upload` → `uploadAttachPluginLic`
- `PUT /v10/register/plugin/license/upload` → `uploadPluginLic`
- `POST /v10/register/private/cloud` → `connectPrivateCloudServer`
- `POST /v10/register/private/cloud/disconnection` → `disconnectPrivateCloudServer`
- `POST /v10/register/public/cloud` → `connectPublicCloudServer`
- `POST /v10/register/public/cloud/disconnection` → `disconnectPublicCloudServer`
- `POST /v10/register/remove` → `removeLicense`
- `GET /v10/register/remove` → `removeLicenseCheck`
- `GET /v10/register/remove/captcha` → `generateRandomCaptcha`
- `GET /v10/register/setting/overdue` → `getOverdue`
- `PUT /v10/register/setting/overdue` → `setOverdue`

## `com.fr.web.controller.decision.api.reminder.ImportantReminderResource`（1 条）

- `GET /v10/important/reminder/tip` → `getTips`

## `com.fr.web.controller.decision.api.security.SecurityResource`（18 条）

- `GET /v10/security/access` → `getAccessControl`
- `PUT /v10/security/access` → `putAccessControl`
- `GET /v10/security/block/ip` → `getBlockIpList`
- `DELETE /v10/security/block/ip/{id}` → `deleteBlockIp`
- `POST /v10/security/desensitization/role` → `addDesensitizationRole`
- `GET /v10/security/desensitization/role` → `getDesensitizationRole`
- `DELETE /v10/security/desensitization/role` → `removeDesensitizationRole`
- `PUT /v10/security/desensitization/role` → `updateDesensitizationRole`
- `PUT /v10/security/desensitization/role/disable` → `disableDesensitizationRole`
- `PUT /v10/security/desensitization/role/enable` → `enableDesensitizationRole`
- `PUT /v10/security/desensitization/role/rename` → `renameDesensitizationRole`
- `GET /v10/security/security` → `getSecurity`
- `PUT /v10/security/security` → `putSecurity`
- `GET /v10/security/upload-whitelist` → `getUploadWhitelist`
- `POST /v10/security/upload-whitelist` → `updateUploadWhitelist`
- `GET /v10/security/watermark` → `getWatermark`
- `PUT /v10/security/watermark` → `setWatermark`
- `POST /v10/security/watermark/preview` → `previewWatermark`

## `com.fr.web.controller.decision.api.system.SystemResource`（6 条）

- `GET/HEAD /system/health` → `getSystemHealthStatus`
- `GET/HEAD /system/info` → `getSystemInfo`
- `GET /system/online/numbers` → `getSystemOnlineNumbers`
- `GET /system/refresh/alias` → `refreshAlias`
- `GET /system/refresh/cache` → `refreshCache`
- `GET /system/version` → `getVersionInfo`

## `com.fr.web.controller.decision.api.template.TemplateAuthResource`（6 条）

- `POST /v10/template/auth` → `getTemplateAuth`
- `GET /v10/template/auth/config` → `getTemplateAuthConfig`
- `PUT /v10/template/auth/config` → `setTemplateAuthConfig`
- `POST /v10/template/auth/recovery` → `authorityRecovery`
- `POST /v10/template/auth/recovery/preview` → `authorityPreviewIfRecovery`
- `PUT /v10/template/auth/{carrierType}` → `updateTemplateAuth`

## `com.fr.web.controller.decision.api.trash.UserTrashResource`（4 条）

- `POST /{version}/{departmentId}/{postId}/users` → `getDepPostUsers`
- `PUT /{version}/{departmentId}/{postId}/users` → `updateDepPostUsers`
- `DELETE /{version}/{departmentId}/{postId}/users/all` → `cleanupDepPostUsers`
- `PUT /{version}/{departmentId}/{postId}/users/all` → `selectAllDepPostUsers`

## `com.fr.web.controller.decision.api.update.UpdateResource`（9 条）

- `DELETE /v10/update` → `deleteBackup`
- `POST /v10/update` → `updateJar`
- `GET /v10/update/backup/info` → `getBackupList`
- `GET /v10/update/config` → `getUpdatePushConfig`
- `PUT /v10/update/config` → `setUpdatePushConfig`
- `GET /v10/update/latest/jar/time` → `getLatestJarTime`
- `GET /v10/update/log` → `getUpdateLog`
- `GET /v10/update/process` → `getUpdateProcess`
- `POST /v10/update/rollback/{id}` → `rollback`

## `com.fr.web.controller.decision.api.user.CustomRoleResource`（5 条）

- `POST /v10/role` → `addRole`
- `DELETE /v10/role/{roleId}` → `deleteRole`
- `PUT /v10/role/{roleId}` → `editRole`
- `GET /v10/role/{roleId}` → `getRole`
- `GET /v10/roles` → `getRoleList`

## `com.fr.web.controller.decision.api.user.DepartmentResource`（11 条）

- `POST /v10/department` → `addDepartment`
- `PUT /v10/department` → `editDepartment`
- `GET /v10/department/root` → `getRootDepartment`
- `DELETE /v10/department/{departmentId}` → `deleteDepartment`
- `PUT /v10/department/{departmentId}/{depName}` → `editDepartment`
- `POST /v10/department/{pId}/{depName}` → `addDepartment`
- `GET /v10/departments` → `searchDepartment`
- `GET /v10/departments/list` → `searchDepartments`
- `GET /v10/departments/tree` → `getDepartmentTree`
- `GET /v10/departments/{pId}` → `getDepartmentsUnderParentDepartment`
- `GET /v10/departments/{pId}/page` → `getPagedDepartmentsUnderParentDepartment`

## `com.fr.web.controller.decision.api.user.PositionResource`（14 条）

- `GET /v10/departments/posts` → `searchDepPositions`
- `GET /v10/departments/posts/list` → `searchDepPosttions`
- `GET /v10/departments/posts/tree` → `getDepartmentPostTree`
- `GET /v10/deposts` → `searchDepRoleTreeNodes`
- `GET /v10/deposts/root` → `getDepRoleRoot`
- `DELETE /v10/post/{postId}` → `deletePosition`
- `PUT /v10/post/{postId}` → `updatePosition`
- `POST /v10/post/{postName}` → `addPosition`
- `GET /v10/posts` → `getPositions`
- `GET /v10/{departmentId}/posts` → `getPositionsUnderParentDepartment`
- `PUT /v10/{departmentId}/posts` → `updateDepPositions`
- `GET /v10/{pId}/departments/posts` → `getDepPositionsUnderParentDepartment`
- `GET /v10/{pId}/departments/posts/page` → `getPagedDepPositionsUnderParentDepartment`
- `GET /v10/{pId}/deposts` → `getDepRolesUnderParentDepRole`

## `com.fr.web.controller.decision.api.user.SynchronizationResource`（8 条）

- `PUT /v10/synchronize/close` → `closeSync`
- `GET /v10/synchronize/close/status` → `getSyncCloseStatus`
- `GET /v10/synchronize/dataset` → `getSyncDataSet`
- `PUT /v10/synchronize/dataset` → `setSyncDataSet`
- `PUT /v10/synchronize/once` → `once`
- `GET /v10/synchronize/schedule/time` → `getNextScheduleTime`
- `GET /v10/synchronize/source` → `getSyncSource`
- `GET /v10/synchronize/status` → `getSyncStatus`

## `com.fr.web.controller.decision.api.user.UserConfigResource`（6 条）

- `GET /v10/user/remind` → `getUserRemindConfig`
- `PUT /v10/user/remind` → `setUserRemindConfig`
- `GET /v10/user/sync/fuse` → `getSyncFuseConfig`
- `PUT /v10/user/sync/fuse` → `setSyncFuseConfig`
- `GET /v10/user/sync/remind` → `getSyncRemindConfig`
- `PUT /v10/user/sync/remind` → `setSyncRemindConfig`

## `com.fr.web.controller.decision.api.user.UserResource`（44 条）

- `POST /v10/dataset/users` → `importUser`
- `GET /v10/dataset/users/config` → `getManualDataSetConfig`
- `POST /v10/department/post/users` → `getDepUsers`
- `PUT /v10/department/post/users` → `updateDepUsers`
- `DELETE /v10/department/post/users/all` → `cleanupDepPostUsers`
- `PUT /v10/department/post/users/all` → `selectAllDepPostUsers`
- `POST /v10/user` → `addUser`
- `PUT /v10/user` → `editUser`
- `PUT /v10/user/account` → `changeUserAccount`
- `GET /v10/user/account` → `getUserAccount`
- `POST /v10/user/captcha` → `sendUserCaptcha`
- `GET /v10/user/captcha` → `sendUserCaptchaUnsafe`
- `GET /v10/user/config` → `getUserLoginAuthenticConfig`
- `PUT /v10/user/config` → `setUserLoginAuthenticConfig`
- `PUT /v10/user/department/post` → `updateUserDepRoles`
- `GET /v10/user/departments` → `getUserDepartmentTree`
- `PUT /v10/user/email` → `changeUserEmail`
- `PUT /v10/user/forbid` → `forbidUser`
- `PUT /v10/user/info` → `editUserInfo`
- `GET /v10/user/infos` → `getEachPlatformUserInfos`
- `GET /v10/user/language` → `getUserLanguage`
- `PUT /v10/user/language` → `setUserLanguage`
- `PUT /v10/user/mobile` → `changeUserMobile`
- `POST /v10/user/passport/test` → `testPassport`
- `PUT /v10/user/password` → `resetPassword`
- `GET /v10/user/roles` → `getUserRoles`
- `PUT /v10/user/roles` → `updateUserRoles`
- `GET /v10/user/{userId}` → `getUser`
- `DELETE /v10/users` → `deleteUsers`
- `GET /v10/users` → `getAllUsers`
- `POST /v10/users` → `getAllUsers`
- `DELETE /v10/users/all` → `cleanupUsers`
- `DELETE /v10/users/all/{platformType}` → `cleanupEachPlatformUsers`
- `PUT /v10/users/all/{platformType}` → `selectEachPlatformUsers`
- `POST /v10/users/product` → `getAllUsersByProductTypes`
- `PUT /v10/users/product/edit/open` → `openUserProductEdit`
- `POST /v10/users/{platformType}` → `getEachPlatformUsers`
- `PUT /v10/users/{platformType}` → `updateEachPlatformUsers`
- `POST /v10/{roleId}/users` → `getRoleUsers`
- `PUT /v10/{roleId}/users` → `updateRoleUsers`
- `DELETE /v10/{roleId}/users/all` → `cleanupRoleUsers`
- `PUT /v10/{roleId}/users/all` → `selectAllRoleUsers`
- `PUT /v10/{roleId}/users/batch` → `batchUpdateRoleUsers`
- `GET /v10/{userId}/roles` → `getTargetUserRoles`

## `com.fr.web.controller.decision.entrance.Home`（1 条）

- `ANY /*` → `page`

## `com.fr.web.controller.decision.entrance.SinglePageHome`（3 条）

- `GET /directory` → `entry`
- `GET /privilege` → `authority`
- `GET /user` → `user`

## `com.fr.web.controller.log.IntelliLogResource`（45 条）

- `POST /v10/audit/log` → `searchAuditLog`
- `POST /v10/audit/log/{columnName}/values` → `searchValueByColumnName`
- `POST /v10/drill/user/behavior/log` → `searchDrillUserBehaviorLog`
- `POST /v10/email/log` → `searchVisitReportLog`
- `POST /v10/error/log` → `searchErrorLog`
- `GET /v10/execute/log/type` → `getExecuteTye`
- `POST /v10/execute/log/{columnName}/values` → `searchValueByColumnName`
- `POST /v10/export/audit/excel` → `exportAuditExcel`
- `POST /v10/export/audit/log` → `exportAuditLog`
- `POST /v10/export/drill/user/behavior/excel` → `exportDrillUserBehaviorExcel`
- `POST /v10/export/drill/user/behavior/log` → `exportDrillUserBehaviorLog`
- `POST /v10/export/operate/excel` → `exportOperateExcel`
- `POST /v10/export/operate/log` → `exportOperateLog`
- `POST /v10/export/performance/detail/excel` → `exportPerformanceDetailExcel`
- `POST /v10/export/performance/detail/log` → `exportPerformanceDetailLog`
- `POST /v10/export/performance/excel` → `exportPerformanceExcel`
- `POST /v10/export/performance/log` → `exportPerformanceLog`
- `POST /v10/export/report/frequency/detail/excel` → `exportReportFrequencyDetailExcel`
- `POST /v10/export/report/frequency/detail/log` → `exportReportFrequencyDetailLog`
- `POST /v10/export/report/frequency/excel` → `exportReportFrequencyExcel`
- `POST /v10/export/report/frequency/log` → `exportReportFrequencyLog`
- `POST /v10/export/template/detail/excel` → `exportTemplateErrorExcel`
- `POST /v10/export/template/detail/log` → `exportTemplateErrorLog`
- `POST /v10/export/template/summary/excel` → `exportTemplateErrorSummaryExcel`
- `POST /v10/export/template/summary/log` → `exportTemplateErrorSummaryLog`
- `POST /v10/export/user/behavior/excel` → `exportUserBehaviorExcel`
- `POST /v10/export/user/behavior/log` → `exportUserBehaviorLog`
- `POST /v10/export/visit/report/excel` → `exportVisitReportExcel`
- `POST /v10/export/visit/report/log` → `exportVisitReportLog`
- `POST /v10/operate/log` → `searchOperateLog`
- `POST /v10/operate/log/{columnName}/values` → `searchValueByColumnName`
- `POST /v10/performance/detail/log` → `searchPerformanceDetailLog`
- `POST /v10/performance/log` → `searchPerformanceLog`
- `POST /v10/refresh/pretreat/cache` → `refreshPretreatmentCache`
- `POST /v10/report/frequency/log` → `searchReportFrequencyLog`
- `POST /v10/sms/log` → `getSMSRecord`
- `GET /v10/template/log/config` → `getTemplateErrorSummaryNotifyConfig`
- `PUT /v10/template/log/config` → `setTemplateErrorSummaryNotifyConfig`
- `POST /v10/template/log/detail` → `queryTemplateErrorLog`
- `POST /v10/template/log/summary` → `queryTemplateErrorSummary`
- `POST /v10/template/log/{columnName}/values` → `queryTemplateNameValueByColumnName`
- `GET /v10/template/visit` → `getTemplateVisit`
- `POST /v10/user/behavior/log` → `searchUserBehaviorLog`
- `POST /v10/visit/report/log` → `searchVisitReportLog`
- `POST /v10/visit/system/log` → `searchVisitSystemLog`

## `com.fr.web.controller.log.IntelliLogRestore`（5 条）

- `GET /v10/log/backedUpDate` → `getBackedUpDate`
- `GET /v10/log/backup` → `backUp`
- `GET /v10/log/backupState` → `getBackupState`
- `GET /v10/log/restore` → `restore`
- `GET /v10/log/restoreState` → `getRestoreState`

## `com.fr.web.controller.log.PerformanceTraceResource`（2 条）

- `POST /v10/performance/trace/log` → `search`
- `POST /v10/performance/trace/log/detail` → `detail`

## `com.fr.web.controller.plugin.PluginPrivateService`（1 条）

- `ANY /plugin/private/{pluginId}/**` → `handle`

## `com.fr.web.controller.plugin.PluginPublicService`（1 条）

- `ANY /plugin/public/{pluginId}/**` → `handle`

## `com.fr.web.controller.report.restriction.TemplateRestrictionRecommendationResource`（5 条）

- `GET template/restriction/recommendation` → `getTemplateRestrictionRecommendation`
- `GET template/restriction/relaxation/templates` → `getRelaxationTemplates`
- `POST template/restriction/summary` → `getTempRestrictionSummary`
- `POST template/restriction/template/detail` → `getTempRestrictionDetail`
- `POST template/restriction/templates` → `getTemplateRestrictionsTemps`

## `com.fr.web.controller.schedule.web.api.SchedulePageResource`（1 条）

- `GET /timer` → `page`

## `com.fr.web.controller.schedule.web.api.ScheduleRecordResource`（4 条）

- `POST /v10/schedule/record/deletes` → `deleteTaskRecordByIds`
- `POST /v10/schedule/record/deletes/all` → `deleteTaskRecordByIds`
- `GET /v10/schedule/record/list` → `getScheduleRecord`
- `POST /v10/schedule/record/search` → `searchScheduleRecord`

## `com.fr.web.controller.schedule.web.api.ScheduleResultResource`（2 条）

- `GET /schedule/result` → `getScheduleResult`
- `GET /schedule/result/list` → `getScheduleResultList`

## `com.fr.web.controller.schedule.web.api.ScheduleSettingsResource`（2 条）

- `GET /v10/schedule/setting` → `getSettings`
- `POST /v10/schedule/setting/preservation` → `saveSettings`

## `com.fr.web.controller.schedule.web.api.ScheduleTaskLogResource`（5 条）

- `GET /v10/schedule/task/log/details` → `getDetailsById`
- `POST /v10/schedule/task/log/info` → `getTaskLogInfo`
- `GET /v10/schedule/task/log/manual/clean` → `cleanTaskLog`
- `GET /v10/schedule/task/log/save` → `saveScheduleTaskLog`
- `POST /v10/schedule/task/log/search` → `searchScheduleTaskLog`

## `com.fr.web.controller.schedule.web.api.ScheduleTaskResource`（22 条）

- `GET /v10/schedule/email/account/all` → `getAllEmailAccounts`
- `GET /v10/schedule/email/account/default` → `getDefaultEmailAccount`
- `GET /v10/schedule/executing` → `getExecutingTask`
- `GET /v10/schedule/info/executing` → `getExecutingJobInfo`
- `POST /v10/schedule/task` → `addTask`
- `PUT /v10/schedule/task` → `updateTask`
- `GET /v10/schedule/task/check/status` → `getTaskCheckStatus`
- `POST /v10/schedule/task/deletes` → `deleteTasksByIds`
- `POST /v10/schedule/task/deletes/all` → `deleteTaskRecordByIds`
- `POST /v10/schedule/task/ftp/test` → `testFtp`
- `GET /v10/schedule/task/list/{privilegeType}` → `getScheduleTaskInfo`
- `GET /v10/schedule/task/listAll/{privilegeType}` → `getScheduleTaskInfo`
- `GET /v10/schedule/task/names` → `changeScheduleState`
- `POST /v10/schedule/task/restriction` → `changeScheduleState`
- `POST /v10/schedule/task/search` → `searchScheduleTasks`
- `POST /v10/schedule/task/sftp/test` → `testSFtp`
- `POST /v10/schedule/task/{taskId}/check` → `submitTaskCheck`
- `GET /v10/schedule/task/{taskId}/check/detail` → `getTaskCheckResult`
- `POST /v10/schedule/task/{taskId}/once` → `onceStartTask`
- `POST /v10/schedule/task/{taskId}/state` → `changeScheduleState`
- `GET /v10/schedule/task/{taskName}/exists` → `checkTaskExits`
- `POST /v10/schedule/trigger` → `checkTrigger`

## `com.fr.web.controller.solid.CollectResource`（4 条）

- `GET /v10/collect/solid` → `getSolidFile`
- `POST /v10/collect/solid/delete` → `deleteSolidFile`
- `POST /v10/collect/solid/manual` → `manualGetSolidFile`
- `POST /v10/collect/solid/unlock` → `unlockSolidFile`
