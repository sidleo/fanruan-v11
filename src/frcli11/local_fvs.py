"""FineReport V11 FVS 看板模板的离线解析与画像。

FVS 是 ZIP 包：`editor.tpl` 里的 `DuchampTemplateAttr/@store` 保存页面、控件、
主题、交互的 JSON；图表配置在 `<id>.chart`，报表块/容器配置在 `<id>.ec`。
本模块只读本地文件，不触发服务端计算；能证明“模板里声明了什么”，
不能证明底图、插件、数据连接或最终渲染可用。
"""

from __future__ import annotations

import json
import os
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import BadZipFile, ZipFile

from .exceptions import ApiError


#: 仅供离线学习的设计提醒；不是渲染或线上可用性的证明。
FVS_LESSONS = {
    "report-block": "用 d-workbook-x 承载单元格报表块（配置在同 id 的 .ec）；先保证报表块自身可读，再嵌入看板，别把它当普通图表改。",
    "chart": "图表类型由 d-chart-* 声明，实际绘图参数在同 configFile 指向的 .chart XML；图表样式、系列和数据绑定要成对检查。",
    "filter": "筛选控件的控件名要与模板参数/数据集参数对应（relatedParams、parameterConfigs）；对不上时往往不报错但筛选不生效。",
    "interaction": "动作集中在 actions、triggers、widgetEvents；widgetLink、jumpStory、webPagePopover、javascript 的目标和传参方式不同，必须预览点击验证。",
    "tabs": "d-tab-pane 是容器，子控件通过 parent 与 id 关联；容器内控件的坐标相对容器，不能按整页坐标理解。",
    "carousel": "轮播看板检查 d-slideshow / DUCHAMP_CAROUSEL_TRIGGER 的停留、速度和数据刷新；截图只能看到一帧。",
    "map": "地图类 d-chart-*MAP 依赖区域编码、GIS 底图或插件；本地能解析 XML 不代表当前实例能出图。",
    "mobile": "窄画布（如 375px）模板要单独看移动端布局、字号与点击热区；绝对定位元素在窄屏容易重叠。",
    "multi-page": "多故事页（stories > 1）需检查页面切换参数与返回路径；首屏正确不代表其它页正确。",
}

_TRAIT_TAGS = {
    "report-block": "report-block",
    "chart": "chart",
    "map": "map",
    "filter": "filter",
    "tabs": "tabs",
    "carousel": "carousel",
    "interaction": "interaction",
    "mobile": "mobile",
    "multi-page": "multi-page",
}


def _candidate_fvs(root: Path, keyword: str | None = None):
    candidates, problems = [], []

    def onerror(exc):
        problems.append({"path": str(exc.filename or root), "error": str(exc)})

    for parent, dirs, files in os.walk(root, followlinks=False, onerror=onerror):
        dirs.sort()
        for name in list(dirs):
            if (Path(parent) / name).is_symlink():
                dirs.remove(name)
        for name in sorted(files):
            if not name.lower().endswith(".fvs"):
                continue
            candidate = Path(parent) / name
            if candidate.is_symlink():
                continue
            relative = candidate.relative_to(root).as_posix()
            if keyword and keyword.casefold() not in relative.casefold():
                continue
            candidates.append((relative, candidate))
    return sorted(candidates), problems


def _store_from_zip(z: ZipFile):
    try:
        raw = z.read("editor.tpl")
    except KeyError:
        raise ApiError("FVS 缺少 editor.tpl，无法读取页面与控件配置")
    if len(raw) > 32 * 1024 * 1024:
        raise ApiError("FVS 的 editor.tpl 超过 32MB，拒绝在离线画像中展开")
    try:
        root = ET.fromstring(raw)
    except ET.ParseError as exc:
        raise ApiError(f"FVS editor.tpl 不是合法 XML: {exc}")
    attr = root.find("DuchampTemplateAttr")
    if attr is None or not attr.get("store"):
        raise ApiError("FVS editor.tpl 缺少 DuchampTemplateAttr/@store")
    try:
        store = json.loads(attr.get("store"))
    except ValueError as exc:
        raise ApiError(f"FVS 的 store 不是合法 JSON: {exc}")
    datasets = []
    for td in root.findall(".//TableData"):
        datasets.append({
            "name": td.get("name"),
            "class": (td.get("class") or "").split(".")[-1] or None,
        })
    return root, store, datasets


def _chart_plots(z: ZipFile):
    """读 .chart 里声明的主 Plot/VanChartPlot 类名（只取类名，不解析二进制资源）。"""
    plots = Counter()
    for name in z.namelist():
        if not name.lower().endswith(".chart"):
            continue
        try:
            raw = z.read(name)
            root = ET.fromstring(raw)
        except Exception:
            continue
        seen = set()
        for el in root.iter():
            cls = el.get("class") or ""
            if "Plot" in cls and any(x in cls for x in ("VanChart", "PiePlot")):
                short = cls.split(".")[-1]
                if short not in seen:
                    seen.add(short)
                    plots[short] += 1
                break
    return plots


def _iter_actions(items):
    for item in items or []:
        if isinstance(item, dict):
            yield item


def _widget_summary(w: dict):
    states = w.get("states") if isinstance(w.get("states"), dict) else {}
    props = w.get("props") if isinstance(w.get("props"), dict) else {}
    return {
        "name": w.get("name"),
        "id": w.get("id"),
        "type": w.get("type"),
        "widget_type": w.get("widgetType"),
        "display_name": w.get("displayName"),
        "group": w.get("groupName"),
        "parent": w.get("parent") or "",
        "top": states.get("top"),
        "left": states.get("left"),
        "width": states.get("width"),
        "height": states.get("height"),
        "config_file": props.get("configFile") or props.get("workbookName"),
        "hidden": bool(w.get("hide")),
    }


def _extract(path: Path) -> dict:
    raw_bytes = path.stat().st_size
    try:
        z = ZipFile(path)
    except (BadZipFile, OSError) as exc:
        raise ApiError(f"无法读取 FVS ZIP: {exc}")
    with z:
        root, store, datasets = _store_from_zip(z)
        pages = store.get("stories") or []
        widgets = []
        for page in pages:
            if isinstance(page, dict):
                widgets.extend(w for w in (page.get("widgets") or []) if isinstance(w, dict))
        widget_types = Counter(w.get("type") or "?" for w in widgets)
        widget_kinds = Counter(w.get("widgetType") or "?" for w in widgets)
        chart_types = Counter(t for t in widget_types if t.startswith("d-chart-"))
        events, triggers, actions = Counter(), Counter(), Counter()
        for w in widgets:
            for ev in _iter_actions(w.get("events")):
                events[str(ev.get("type") or "?")] += 1
            for tr in _iter_actions(w.get("triggers")):
                value = tr.get("value")
                if value:
                    triggers[str(value)] += 1
            for ac in _iter_actions(w.get("actions")):
                actions[str(ac.get("type") or "?")] += 1
            for we in _iter_actions(w.get("widgetEvents")):
                for ev in _iter_actions(we.get("events")):
                    events[str(ev.get("type") or ev.get("trigger") or "?")] += 1
                    for ac in _iter_actions(ev.get("actions")):
                        actions[str(ac.get("type") or "?")] += 1
        plots = _chart_plots(z)
        names = z.namelist()
        suffix = Counter(Path(n).suffix.lower() for n in names if not n.endswith("/"))
        theme_config = ((store.get("styleConfig") or {}).get("theme_config") or
                        (store.get("styleConfig") or {}).get("themeConfig") or {})
        colors = theme_config.get("colors") or []
        if isinstance(colors, list):
            colors = [c for c in colors if isinstance(c, str)][:8]
        else:
            colors = []
        background = theme_config.get("backgroundColor") or theme_config.get("background")
        canvas = {
            "width": store.get("width"),
            "height": store.get("height"),
            "adaptive_mode": store.get("adaptiveMode"),
            "keep_ratio": store.get("keepRatio"),
        }
        has_mobile_config = bool(store.get("mobileConfig") or store.get("mobile"))
        dataset_classes = Counter(d["class"] or "?" for d in datasets)
        resources = {
            "chart_files": suffix.get(".chart", 0),
            "ec_files": suffix.get(".ec", 0),
            "cpt_files": suffix.get(".cpt", 0),
            "image_files": sum(suffix.get(x, 0) for x in (".png", ".jpg", ".jpeg", ".gif", ".svg")),
            "entries": len(names),
        }
        traits = []
        if any(t.startswith("d-workbook") for t in widget_types) or resources["ec_files"]:
            traits.append("report-block")
        if chart_types or plots:
            traits.append("chart")
        if any("MAP" in t.upper() for t in widget_types) or any("Map" in p for p in plots):
            traits.append("map")
        if any((w.get("widgetType") == "controller") for w in widgets):
            traits.append("filter")
        if widget_types.get("d-tab-pane"):
            traits.append("tabs")
        if widget_types.get("d-slideshow") or triggers.get("DUCHAMP_CAROUSEL_TRIGGER"):
            traits.append("carousel")
        if actions or any(k not in ("MOUNTED",) for k in events):
            traits.append("interaction")
        width = canvas.get("width")
        if isinstance(width, (int, float)) and width <= 480:
            traits.append("mobile")
        if len(pages) > 1:
            traits.append("multi-page")
        return {
            "file": str(path),
            "bytes": raw_bytes,
            "format": "fvs",
            "release_version": root.get("releaseVersion"),
            "name": store.get("name"),
            "canvas": canvas,
            "pages": [
                {"name": p.get("name"), "widget_count": len(p.get("widgets") or [])}
                for p in pages if isinstance(p, dict)
            ],
            "page_count": len(pages),
            "widget_count": len(widgets),
            "widget_types": dict(widget_types.most_common()),
            "widget_kinds": dict(widget_kinds.most_common()),
            "chart_types": dict(chart_types.most_common()),
            "chart_plots": dict(plots.most_common()),
            "theme": {
                "name": (store.get("styleConfig") or {}).get("theme"),
                "background": background,
                "palette": colors,
            },
            "datasets": datasets,
            "dataset_count": len(datasets),
            "dataset_classes": dict(dataset_classes),
            "interactions": {
                "events": dict(events.most_common()),
                "triggers": dict(triggers.most_common()),
                "actions": dict(actions.most_common()),
                "auto_link": bool((store.get("interactive") or {}).get("autoLink")),
            },
            "has_mobile_config": has_mobile_config,
            "resources": resources,
            "traits": traits,
            "widgets": widgets,
        }


def inspect_fvs(path: str, limit: int = 100, include_widgets: bool = True) -> dict:
    p = Path(path).expanduser().resolve()
    if not p.is_file():
        raise ApiError(f"FVS 文件不存在: {p}")
    data = _extract(p)
    data["file"] = str(p)
    widgets = data.pop("widgets")
    if include_widgets:
        data["widgets"] = [_widget_summary(w) for w in widgets[:limit]]
        data["widgets_truncated"] = len(widgets) > limit
    notes = []
    if data["page_count"] > 1:
        notes.append(FVS_LESSONS["multi-page"])
    for trait in ("report-block", "filter", "interaction", "tabs", "carousel", "map", "mobile"):
        if trait in data["traits"]:
            notes.append(FVS_LESSONS[trait])
    if data["chart_types"] or data["chart_plots"]:
        notes.append(FVS_LESSONS["chart"])
    data["design_notes"] = notes
    data["boundary"] = ("离线检查只证明 ZIP/XML/JSON 可解析及声明的控件；底图、插件、数据连接、"
                        "参数联动与最终渲染仍需在 V11 实例预览验收。")
    return data


def _score(item: dict) -> int:
    # 学习样板优先：控件适中、字节较小、交互/图表标签明确；不是设计质量评分。
    w = item["widget_count"]
    score = 100
    score -= abs(w - 18) * 2
    score -= min(item["bytes"] // 200_000, 20)
    if item["page_count"] > 1:
        score += 10
    if item["interactions"]["actions"]:
        score += 30
    if item["interactions"]["triggers"]:
        score += 20
    if item["chart_types"]:
        score += 15
    if item["widget_types"].get("d-controller-combo") or item["widget_types"].get("d-controller-date"):
        score += 10
    if item["traits"]:
        score += 5 * len(item["traits"])
    return score


def _compact(data: dict) -> dict:
    keys = ("file", "bytes", "name", "canvas", "page_count", "widget_count", "widget_types",
            "widget_kinds", "chart_types", "chart_plots", "theme", "dataset_count",
            "dataset_classes", "interactions", "resources", "traits", "has_mobile_config")
    out = {k: data.get(k) for k in keys}
    out.pop("file", None)
    return out


def profile_fvs(directory: str, keyword: str | None = None, tag: str | None = None,
                limit: int = 20) -> dict:
    root = Path(directory).expanduser().resolve()
    if not root.is_dir():
        raise ApiError(f"示例目录不存在或不是目录: {root}")
    candidates, problems = _candidate_fvs(root, keyword)
    profiles, skipped = [], list(problems)
    for relative, candidate in candidates:
        try:
            data = _extract(candidate)
        except (OSError, ApiError, ValueError) as exc:
            skipped.append({"path": relative, "error": str(exc)})
            continue
        tags = data["traits"]
        if tag and tag.casefold() not in [x.casefold() for x in tags]:
            continue
        item = _compact(data)
        item["file"] = relative
        item["_score"] = _score(data)
        item["study_points"] = [FVS_LESSONS[t] for t in tags if t in FVS_LESSONS][:4]
        profiles.append(item)
    widgets_total = sum(x["widget_count"] for x in profiles)
    page_total = sum(x["page_count"] for x in profiles)
    agg_types, agg_kinds, agg_charts, agg_plots = Counter(), Counter(), Counter(), Counter()
    agg_triggers, agg_actions, agg_events, agg_themes = Counter(), Counter(), Counter(), Counter()
    agg_sizes, agg_dataset_classes = Counter(), Counter()
    for x in profiles:
        agg_types.update(x["widget_types"]); agg_kinds.update(x["widget_kinds"])
        agg_charts.update(x["chart_types"]); agg_plots.update(x["chart_plots"])
        agg_triggers.update(x["interactions"]["triggers"])
        agg_actions.update(x["interactions"]["actions"]); agg_events.update(x["interactions"]["events"])
        agg_themes[str(x["theme"].get("name") or "?")] += 1
        canvas = x.get("canvas") or {}
        if canvas.get("width") and canvas.get("height"):
            agg_sizes[f"{canvas['width']}x{canvas['height']}"] += 1
        agg_dataset_classes.update(x.get("dataset_classes") or {})
    trait_counts = Counter(t for x in profiles for t in x["traits"])
    ranked = sorted(profiles, key=lambda x: (-x["_score"], x["bytes"], x["file"]))
    reps = {}
    for t in trait_counts:
        if t in FVS_LESSONS:
            best = next((x for x in ranked if t in x["traits"]), None)
            if best:
                reps[t] = {"file": best["file"], "widget_count": best["widget_count"],
                           "page_count": best["page_count"], "traits": best["traits"]}
    samples = []
    for item in ranked[:limit]:
        item = dict(item)
        item.pop("_score", None)
        samples.append(item)
    return {
        "root": str(root), "scanned": len(candidates), "valid": len(profiles),
        "matched": len(profiles), "returned": len(samples),
        "truncated": len(profiles) > limit, "tag_filter": tag,
        "pages": page_total, "widgets": widgets_total,
        "widget_types": dict(agg_types.most_common()),
        "widget_kinds": dict(agg_kinds.most_common()),
        "chart_types": dict(agg_charts.most_common()),
        "chart_plots": dict(agg_plots.most_common()),
        "themes": dict(agg_themes.most_common()),
        "canvas_sizes": dict(agg_sizes.most_common()),
        "dataset_classes": dict(agg_dataset_classes.most_common()),
        "interactions": {"events": dict(agg_events.most_common()),
                         "triggers": dict(agg_triggers.most_common()),
                         "actions": dict(agg_actions.most_common())},
        "traits": dict(trait_counts.most_common()),
        "design_lessons": [{"trait": k, "examples": trait_counts[k], "guidance": v}
                           for k, v in FVS_LESSONS.items() if trait_counts.get(k)],
        "representatives": reps,
        "samples": samples,
        "skipped_count": len(skipped), "skipped": skipped[:20],
        "boundary": "离线画像只说明本地模板声明的控件/图表/交互；不代表当前实例有对应插件、底图、连接或渲染结果。",
    }
