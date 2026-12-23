# V11 本地 Demo 语料学习（CPT + FVS）

适用语料：当前环境 FineReport V11 安装包里的 `reportlets/demo/` 目录；安装器、WAR/Tomcat 解包或自定义部署的路径不同，请先定位实际的 `reportlets` 目录；下面命令用 `D` 表示它（示例的 `$FINEREPORT_HOME/webapps/webroot/WEB-INF/reportlets` 只是一种常见布局，Windows/PowerShell 请按本机路径填写）。

**下面的数字是某次样本（Designer 11.5.18 安装包 / 服务端 11.0.28，2026-12-23 离线解析）的统计，不是所有 V11 环境的常量。**
不同 V11 小版本、安装类型、是否带行业模板、启用组件不同，文件数量、控件/主题/交互分布都会变化；请用下面命令重新统计自己的语料，统计为 0 或数量不同都属正常。

结论只来自本地模板的 XML/JSON/ZIP 结构，不能替代在 V11 实例中的预览、导出和数据验证。

复现命令：

```bash
D="$FINEREPORT_HOME/webapps/webroot/WEB-INF/reportlets/demo"  # 换成你环境里的实际 demo 目录
frcli11 report local-profile "$D" -n 20
frcli11 report local-inspect "$D/basic/基本明细汇总表A.cpt" --design --cells
frcli11 report local-fvs-profile "$D" -n 20
frcli11 report local-fvs-profile "$D" --tag map -n 10
frcli11 report local-fvs-inspect "$D/Industrial template/retail/ABC分析.fvs"
```

## 1. 语料地图（样本）

| 目录 | CPT | FVS | 主要看什么 |
| --- | ---: | ---: | --- |
| `basic` / `NewbieGuide` / `other` | 48 | 0 | 入门表格、分组/汇总、冻结、聚合报表、钻取 |
| `DataReport` | 6 | 0 | 填报审核、录入表、说明页 |
| `form` / `authority` | 20 | 0 | 填报、主从表、权限场景 |
| `chart` | 53 | 3 | 传统 CPT 图表、地图、FVS 地图钻取 |
| `analytics` | 40 | 47 | 业务分析看板（偏 FVS） |
| `Phone` | 49 | 67 | 移动端自适应与手机看板 |
| `Industrial template` / `Newtheme` / `fvs` / `homepage` | 0 | 23 | 行业看板、深色主题、首页 |
| `parameter` / `cloud` | 24 | 4 | 参数联动、云端功能 |

不要用目录名猜类型：同一个目录既有普通 CPT 也有 FVS；版本差异以实际解析结果为准。

## 2. CPT（样本中 240 个）：以表格和图表报表为主

### 2.1 分类分布

| 原型 | 数量 | 典型用途 |
| --- | ---: | --- |
| `grouped-table` 分组表 | 120 | 明细、分组小计、多维经营表 |
| `chart-analysis` 图表分析 | 80 | 图表 + 数据区 |
| `static-layout` 静态版面 | 32 | 说明页、申请表、指标卡片 |
| `form` 填报 | 25 | 录入、主从表、审核 |
| `master-detail` 主从 | 23 | 汇总行到明细的钻取 |
| `dashboard` 驾驶舱式 CPT | 18 | 多组件拼版（新看板优先参考 FVS） |
| `crosstab` 交叉表 | 15 | 行×列动态交叉 |
| `detail-table` 明细表 | 10 | 纯明细网格 |
| `aggregate-layout` 聚合报表 | 1 | `PolyWorkSheet` 多块独立坐标 |

一个文件可以有多个原型标签，所以数量之和大于 240。

### 2.2 反复出现的技术

`group-subtotals` 135、`formula-calculations` 128、`color-coding` 122、`number-formatting` 110、
`conditional-formatting` 82、`chart` 80、`multi-dataset` 73、`absolute-layout` 36、
`form-entry` 25、`linked-report` 24、`chart-linkage` 5、`custom-javascript` 14。

读法：

- **先看数据组织，再看样式**：绝大多数表不是靠复杂样式撑起来的，而是“数据集列 + 分组扩展 + 父格/汇总 + 条件属性”。复制版式前先确认数据粒度、扩展方向和父格关系。
- **数字格式和条件格式是稳定套路**：金额、比例、数量、日期分列格式化；阈值/异常用条件属性而不是静态底色。
- **图表不是孤立控件**：CPT 图表常见柱形 29、饼图 25、折线 21、仪表盘 13、地图 12；先选一个主问题，再考虑联动（chart-linkage 只占少量，交互复杂时应上 FVS）。
- **主从/钻取重在参数**：`linked-report` 24 个；跳转后筛选条件不传会得到错误明细，务必验证返回路径。
- **填报是另一条技术线**：25 个 form 含 `form-entry`，常见多数据集、冻结、绝对布局和多 sheet；离线工具只检查结构，写入/提交行为必须在服务端测试。

### 2.3 建议先读的 CPT 样板

| 学习点 | 样板 |
| --- | --- |
| 最小分组汇总表 / 入门 | `NewbieGuide/第一张报表.cpt`、`basic/基本明细汇总表A.cpt` |
| 分组小计与明细密度 | `analytics/hr/员工培训明细.cpt`（178 格、3 数据集） |
| 交叉表 + 填报审核 | `DataReport/各地区销售数据审核.cpt` |
| 多 sheet / 说明文档页 | `DataReport/使用说明.cpt` |
| 多数据集图表分析 | `analytics/financial2/资金分析.cpt`（60 格、6 数据集） |
| 复杂综合驾驶舱 CPT | `chart/DataVisualization/数据可视化.cpt`、`cloud/demo.cpt`（体量大，只学结构） |
| 主从填报 | `form/主从表多源填报.cpt` |
| 多数据集填报 | `authority/联合填报.cpt` |
| 聚合报表多块 | `basic/聚合报表.cpt` |
| 基础图表类型 | `chart/basic/折线图.cpt`、`chart/basic/饼图.cpt`、`chart/extend/水球图.cpt` |

`local-profile` 的 `study_score` 只是检索排序分，不是设计质量分；大而全的样例（如 `cloud/demo.cpt`）不应作为唯一模板，优先从体量小、目标技术集中的样板学起。

## 3. FVS（样本中 144 个）：看板组装、图表与交互为主

### 3.1 规模与页面

- 该样本 144 个文件全部可解压解析；共 **154 个故事页**，绝大多数单页，只有 5 个含多页。
- 共 **2242 个控件**，平均每文件约 15.6 个。
- 画布以 16:9 为主：`960x540` 24 个、`1280x720` 19 个；移动端多为 `375x*` 窄画布（合计 60 个 `mobile` 标签文件）。
- 主题高度集中：`blue` 118 个、`dark-blue` 18 个、未知/无主题 8 个。示例常用 8 个主色，背景多为 `#F4F5F7`，深色移动看板用 `#00142E`。

### 3.2 控件构成

| 控件类型字段 | 数量 | 说明 |
| --- | ---: | --- |
| `text` | 1224 | 标题、文本、指标说明；其中 `d-text-title` 654、`d-text` 180 |
| `chart` | 560 | 各类 FVS 图表 |
| `multiMedia` | 186 | 图片为主，`d-image` 184 |
| `tabPane` | 82 | Tab 容器 |
| `container` | 47 | 分组容器 |
| `controller` | 32 | 下拉/日期/文本等筛选（`d-controller-combo` 21 等） |
| `?` / 其他 | 111 | 含 `d-workbook-x` 报表块、`d-reserve-canvas`、`d-tab-pane` 在模型里的归类差异 |

最常出现的具体控件：`d-text-title` 654、`d-workbook-x` 387、`d-image` 184、`d-text` 180、`d-group` 107、`d-chart-PIE` 87、`d-tab-pane` 82、`d-chart-COLUMN` 75、`d-chart-GAUGE_SLOT` 55、`d-chart-COLUMN_LINE` 38、`d-chart-BAR` 38、`d-chart-LINE` 37、`d-chart-AREA` 31、`d-slideshow` 28。

这说明 FVS 不是“只有图表”：**图表 + 报表块（CPT 嵌入）+ 文本/图片 + 筛选/容器** 组合起来才构成看板。`d-workbook-x` 对应同 id 的 `.ec` 报表块；图表对应 `.chart` 配置；不要只改 `editor.tpl` 中的显示名就以为改了图形。

### 3.3 图表类型与配置文件

`.chart` 内解析到的主 Plot 类：`VanChartColumnPlot` 142、`PiePlot4VanChart` 101、`VanChartGaugePlot` 67、`VanChartCustomPlot` 63、`VanChartAreaPlot` 48、`VanChartLinePlot` 37、`VanChartMapPlot` 35、`VanChartWordCloudPlot` 11、`VanChartRadarPlot` 11、`VanChartBubblePlot` 7、`VanChartDrillMapPlot` 6、`VanChartScatterPlot` 6、`VanChartFunnelPlot` 4、`VanChartGanttPlot` 4。

- **控件类型和绘图配置分两处**：`editor.tpl` 的控件 `type`（如 `d-chart-COLUMN_LINE`）决定容器与引用，`configFile` 指向 `.chart` 中的实际 Plot；改图表时先按 id 找到对应两份配置。
- **仪表盘/地图/词云在 V11 占比不低**：这些依赖插件、底图或区域编码；离线能读到配置不等于当前实例能渲染。
- **图片是看板的一部分**：该样本 144 个 FVS 内有 272 个 PNG、6 个 JPEG 等图片资源，部分首页/介绍页单文件 4MB+。复用前要区分品牌素材、装饰图与数据截图。

### 3.4 交互与联动

| 维度 | 数量 |
| --- | ---: |
| 事件：`MOUNTED` / `CLICK` / `EDIT_FINISH` / `CAROUSEL` | 406 / 134 / 31 / 1 |
| 图表触发器：`column` 30、`line` 28、`LINE` 12、`COLUMN` 10、`AREA` 5、`areaMap` 5 等 | 见上 |
| 动作：`widgetLink` 93、`jumpStory` 74、`webPagePopover` 69、`javascript` 41 | 共 277 |

- **声明式联动是主流**：`widgetLink`、`jumpStory`、`webPagePopover` 合计 236 次，`javascript` 只有 41 次。先尝试内置动作，不要一开始就写脚本。
- `CLICK`（134）说明大部分交互是点击触发；改版后要验证点击、筛选传参、返回/重置状态。
- `jumpStory` 74 与多页/弹层导航有关；`widgetLink` 93 常用于跨控件联动；`webPagePopover` 69 适合详情弹窗。
- 模板级 `interactive.autoLink` 在多数模板中开启；但自动联动仍要实机确认参数和刷新顺序。

### 3.5 数据与资源

FVS ZIP 中 `editor.tpl` 的 `TableData` 元素统计：`EmbeddedTableData` 671、`DBTableData` 163、`ConditionTableData` 1；还有 8 个 `.cpt` 嵌入文件。
- 很多 FVS 自带嵌入式示例数据（`EmbeddedTableData`）和图片，**文件体积大不等于设计复杂**；复用前清理示例数据、图片和外部链接，不要把演示数据带进业务环境。
- 数据连接名、SQL、参数和业务字段都只是占位参考；复制结构后要重新绑定自己的数据集。
- `.ec` 报表块中的坐标和样式与普通 CPT 类似，但它是 FVS 内部资源，当前离线编辑命令只覆盖 `.cpt`，不要用 `report cell` 去改 `.fvs`。

### 3.6 建议先读的 FVS 样板

| 学习点 | 样板 | 特征 |
| --- | --- | --- |
| 综合运营看板 | `analytics/企业智能运营管理平台.fvs` | 960×540，19 控件：报表块 + 4 图表 + 地图 + 筛选 + `widgetLink` 4 |
| Tab/轮播/报表块组合 | `Industrial template/bank/资产负债表.fvs` | 1280×720，3 个 Tab 容器、4 个报表块、`d-slideshow`、6 个图表配置、12 个数据集 |
| 移动端深色看板 | `Phone/analytics/financial/现金流量分析.fvs` | 375×1000，`dark-blue`，#00142E 背景，22 控件 |
| 地图钻取与多页联动 | `chart/special/FVS实现地图钻取与联动.fvs` | 2 页、4 控件、`DRILL_AREA_MAP`、`widgetLink` 4、`areaMap` 触发 |
| 最小地图样板 | `chart/map/商场柜台销售分析.fvs` | 3 控件：地图 + 报表块 + 标题，适合先看懂 `.ec`/`.chart` 关系 |
| 最小筛选样板 | `analytics/产品营收分析.fvs` | 6 控件：下拉筛选 + 2 图表 |
| 最小单图表现 | `Phone/chart/树形图-phone.fvs` | 1 个 `d-chart-TREE_MAP`，41KB |
| 单图表组合分析 | `Phone/analytics/sales/各产品利润分析.fvs` | 11 控件，自定义图表 + 柱线组合 |

## 4. 学习后怎么用（给 Agent 的步骤）

1. 先判断交付物是**表格/填报/打印**还是**交互看板**：前者优先 CPT，后者优先 FVS。不要把所有需求都做成 FVS，也不要把 FVS 当普通单元格网格编辑。
2. 选定 3 个同类样板（基础、交互、移动端各一），先用 `local-inspect` / `local-fvs-inspect` 看数据、控件、页面和交互，再决定复制哪些结构。
3. 只复制结构与手法：分组/汇总/父格、条件属性、图表类型、页面布局、联动动作；不复制数据连接、SQL、业务字段、图片 logo、嵌入示例数据和精确坐标。
4. 需修改时：CPT 用 `report new/table/cell/...` 的 dry-run → `--apply` → 回读/导出；FVS 当前只提供离线解析和画像，**没有 FVS 写入命令**，需在 Designer 中编辑或另行扩展。
5. 任何样板的最终判断都以 V11 实例的预览/导出为准：离线解析只证明声明存在，不证明本机能取数、有底图、有插件或渲染正确。

## 5. 边界

- 本语料属于安装包自带 Demo，不代表当前账号有权限访问或数据连接可用；也不保证每个 V11 安装都自带同一套 Demo（有些部署只带少量示例或被裁剪）。
- `local-fvs-*` 只读取本地 `.fvs`；不会调用服务端、不会修改文件。
- 指标口径不在这里学习；看板中的示例指标只用于观察设计手法。
