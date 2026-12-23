"""V11 协议与覆盖台账的契约回归。"""
from __future__ import annotations

import json
from pathlib import Path

import pytest

from frcli11 import dataset_preview as D
from frcli11.exceptions import ApiError
from frcli11.models import ServerConfig
from frcli11.remotedesign import RemoteDesignSession, parse_response

ROOT = Path(__file__).resolve().parents[1]


class _Resp:
    status_code = 200
    content = b""

    def __init__(self, payload=None):
        self._payload = payload or {"data": "jwt"}

    def json(self):
        return self._payload


def _session():
    return RemoteDesignSession(
        ServerConfig(name="t", url="http://localhost:8705", username="工号/测试", password="p")
    )


def test_v11_verify_sends_main_version_and_designer_version(monkeypatch):
    s = _session()
    seen = {}
    monkeypatch.setattr(s, "check", lambda: {"transmissionEncryption": 2, "frontSeed": "x"})
    monkeypatch.setattr(s, "ensure_supported", lambda: None)

    def fake_post(path, **kwargs):
        seen.update(path=path, **kwargs)
        return _Resp({"data": "jwt"})

    monkeypatch.setattr(s, "_post", fake_post)
    assert s.login() == "jwt"
    assert seen["path"].endswith("/verify")
    assert seen["data"]["mainVersion"] == "11"
    # 不把本机设计器版本写死进请求；需要时由环境变量显式提供
    assert "designerJarVersion" not in seen["data"]
    assert seen["data"]["username"] and seen["data"]["password"]


def test_v11_designer_version_is_optional_environment_supplied(monkeypatch):
    s = _session()
    seen = {}
    monkeypatch.setattr(s, "check", lambda: {"transmissionEncryption": 2, "frontSeed": "x"})
    monkeypatch.setattr(s, "ensure_supported", lambda: None)
    monkeypatch.setattr("frcli11.remotedesign.DESIGNER_VERSION", "11.5.99")
    monkeypatch.setattr(s, "_post", lambda path, **kw: seen.update(data=kw.get("data")) or _Resp())
    assert s.login() == "jwt"
    assert seen["data"]["designerJarVersion"] == "11.5.99"


def test_v11_main_version_mismatch_is_rejected(monkeypatch):
    s = _session()
    monkeypatch.setattr(s, "_post", lambda *a, **k: _Resp({"data": "10"}))
    with pytest.raises(ApiError) as ei:
        s.ensure_supported()
    assert "主版本不匹配" in str(ei.value)
    assert "11" in str(ei.value)


def test_v11_channel_identity_is_in_urlencoded_headers(monkeypatch):
    s = _session()
    s.token = "jwt+a/b"
    captured = {}

    def fake_post(path, **kwargs):
        captured.update(path=path, **kwargs)
        return _Resp()

    monkeypatch.setattr(s, "_post", fake_post)
    monkeypatch.setattr("frcli11.remotedesign.parse_response", lambda body: object())
    s.call_result("com.fr.workspace.resource.WorkResource", "exist",
                  [("java.lang.String", "reportlets")])
    headers = captured["headers"]
    assert headers["username"] == "%E5%B7%A5%E5%8F%B7%2F%E6%B5%8B%E8%AF%95"
    assert headers["token"] == "jwt%2Ba%2Fb"
    assert headers["Content-Type"] == "application/octet-stream"


def test_v11_dataset_preview_skeleton_has_markers_and_new_shape():
    blob = D.build_table_data_blob("conn-x", "select 1")
    assert b"conn-x" in blob and b"select 1" in blob
    assert b"@@FRCLI_CONN@@" not in blob and b"@@FRCLI_SQL@@" not in blob
    assert blob.startswith(b"\xac\xed\x00\x05")
    # V11 DBTableData 骨架字段布局与旧版不同，必须从目标 V11 类生成
    assert len(D._TABLE_DATA_SKELETON) > 4000


def test_rpc_catalog_output_has_no_machine_path():
    from frcli11 import rpc_catalog as C
    text = C.emit_module(
        {"com.example.Service": {"jar": "webapps/webroot/WEB-INF/lib/fine-core-11.0.jar",
                                 "kind": "interface", "methods": []}},
        Path("/Users/someone/FineReport_v11"),
    )
    assert "/Users/someone" not in text
    assert "FINEREPORT_HOME" in text
    assert "GENERATED_AT" in text
    assert C.DEFAULT_SERVICES  # 随包基线，不是旧版写死的 28 个服务


def test_v11_route_coverage_ledger_is_complete():
    routes = json.loads((ROOT / "docs/逆向/v11-rest-routes.json").read_text(encoding="utf-8"))
    ledger = json.loads((ROOT / "docs/逆向/v11-interface-ledger.json").read_text(encoding="utf-8"))
    assert len(routes) == len(ledger) > 1000
    valid = {
        "integrated", "implemented_unverified", "not_integrated_plugin_optional",
        "not_integrated_ui_internal", "not_integrated_auth_plugin",
        "not_integrated_write_or_unknown", "not_integrated_read_candidate",
    }
    assert {r["status"] for r in ledger} <= valid
    assert all(r.get("reason") for r in ledger)
    integrated = {r["path"] for r in ledger if r["status"] == "integrated"}
    assert "/remote/design/main/version" in integrated
    assert "/v10/favorite/entry/list" in integrated
    assert "/v10/schedule/task" not in integrated   # 写接口未在目标实例实机验证
