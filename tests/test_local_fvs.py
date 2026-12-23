"""V11 FVS 本地画像/检查的离线回归。"""
from __future__ import annotations

import json
from zipfile import ZipFile
from xml.etree import ElementTree as ET

import pytest

from frcli11.exceptions import ApiError
from frcli11.local_fvs import inspect_fvs, profile_fvs


def _store():
    return {
        "name": "demo-fvs",
        "width": 960,
        "height": 540,
        "adaptiveMode": "WIDTH_HEIGHT_FILL",
        "keepRatio": False,
        "styleConfig": {"theme": "blue", "theme_config": {"colors": ["#111111", "#222222"],
                                                          "backgroundColor": "#F4F5F7"}},
        "stories": [{
            "name": "页面1",
            "widgets": [
                {"type": "d-text-title", "widgetType": "text", "name": "标题",
                 "states": {"top": 0, "left": 0, "width": 200, "height": 30}},
                {"type": "d-chart-PIE", "widgetType": "chart", "name": "图表",
                 "states": {"top": 40, "left": 0, "width": 300, "height": 200},
                 "triggers": [
                     {"text": "", "value": "", "fields": [{"text": "分类", "value": "CATEGORY"}]},
                     {"text": "饼图", "value": "column"},
                 ]},
                {"type": "d-controller-combo", "widgetType": "controller", "name": "筛选",
                 "actions": [{"type": "widgetLink"}], "states": {}},
                {"type": "d-workbook-x", "widgetType": "text", "name": "报表块",
                 "widgetEvents": [{"target": "", "events": [
                     {"trigger": "CLICK", "actions": [{"type": "jumpStory"}]}]}],
                 "states": {}},
            ],
        }],
    }


def _make_fvs(path, store=None):
    path.parent.mkdir(parents=True, exist_ok=True)
    root = ET.Element("Duchamp", {"xmlVersion": "20211223", "releaseVersion": "11.0.0"})
    ET.SubElement(root, "TableData", {"name": "ds1", "class": "com.fr.data.impl.DBTableData"})
    attr = ET.SubElement(root, "DuchampTemplateAttr")
    attr.set("store", json.dumps(store or _store(), ensure_ascii=False))
    tpl = ET.tostring(root, encoding="unicode")
    chart = '<?xml version="1.0"?><CC><Plot class="com.fr.plugin.chart.column.VanChartColumnPlot"/></CC>'
    with ZipFile(path, "w") as z:
        z.writestr("editor.tpl", tpl)
        z.writestr("a.chart", chart)
        z.writestr("b.ec", "<DuchampElementCaseWidget/>")
        z.writestr("c.png", b"\x89PNG\r\n\x1a\n")
        z.writestr("info.json", "{}")
    return path


def test_inspect_fvs_extracts_layout_and_nested_interactions(tmp_path):
    p = _make_fvs(tmp_path / "demo.fvs")
    d = inspect_fvs(str(p))
    assert d["format"] == "fvs"
    assert d["name"] == "demo-fvs"
    assert d["canvas"]["width"] == 960 and d["page_count"] == 1
    assert d["widget_count"] == 4
    assert d["widget_types"]["d-chart-PIE"] == 1
    assert d["chart_types"] == {"d-chart-PIE": 1}
    assert d["chart_plots"].get("VanChartColumnPlot") == 1
    assert d["theme"]["name"] == "blue" and d["theme"]["palette"] == ["#111111", "#222222"]
    assert d["datasets"] == [{"name": "ds1", "class": "DBTableData"}]
    assert d["resources"]["chart_files"] == 1 and d["resources"]["ec_files"] == 1
    # 嵌套在 widgetEvents/events 里的 CLICK + jumpStory 要被计入；字段定义型 trigger 不计
    assert d["interactions"]["events"].get("CLICK") == 1
    assert d["interactions"]["actions"].get("jumpStory") == 1
    assert d["interactions"]["triggers"] == {"column": 1}
    assert "report-block" in d["traits"] and "filter" in d["traits"]
    assert "interaction" in d["traits"] and "chart" in d["traits"]
    assert d["widgets"][0]["type"] == "d-text-title"
    assert any("widgetLink" in n or "联动" in n for n in d["design_notes"])


def test_profile_fvs_scans_only_fvs_and_supports_tag(tmp_path):
    _make_fvs(tmp_path / "a.fvs")
    _make_fvs(tmp_path / "sub" / "b.fvs")
    (tmp_path / "ignored.cpt").write_text("<WorkBook/>", encoding="utf-8")
    res = profile_fvs(str(tmp_path), limit=10)
    assert res["scanned"] == 2 and res["valid"] == 2
    assert res["pages"] == 2 and res["widgets"] == 8
    assert res["themes"] == {"blue": 2}
    assert res["canvas_sizes"] == {"960x540": 2}
    assert "chart" in res["traits"] and res["representatives"]["chart"]["file"] in ("a.fvs", "sub/b.fvs")
    filtered = profile_fvs(str(tmp_path), tag="map")
    assert filtered["scanned"] == 2 and filtered["valid"] == 0 and filtered["matched"] == 0


def test_inspect_fvs_rejects_bad_archive(tmp_path):
    p = tmp_path / "bad.fvs"
    p.write_text("not a zip", encoding="utf-8")
    with pytest.raises(ApiError) as ei:
        inspect_fvs(str(p))
    assert "FVS" in str(ei.value)

    q = tmp_path / "missing.fvs"
    with ZipFile(q, "w") as z:
        z.writestr("info.json", "{}")
    with pytest.raises(ApiError) as ei:
        inspect_fvs(str(q))
    assert "editor.tpl" in str(ei.value)
