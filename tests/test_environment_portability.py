"""环境隔离：FRCLI11_CONFIG / FRCLI11_TOKEN_DIR 必须真正生效。"""
from __future__ import annotations

from pathlib import Path

import yaml

from frcli11 import config as config_mod
from frcli11.models import ServerConfig, token_cache_dir, token_file_for


def test_explicit_config_env_controls_save_and_remove(tmp_path, monkeypatch):
    cfg = tmp_path / "env-config.yaml"
    monkeypatch.setenv("FRCLI11_CONFIG", str(cfg))
    config_mod.save_instance("demo", "http://example.test", "u", "p", workspace="/custom")
    assert cfg.is_file()
    data = yaml.safe_load(cfg.read_text(encoding="utf-8"))
    assert data["instances"]["demo"]["workspace"] == "/custom"
    assert data["default"] == "demo"
    config_mod.set_default_instance("demo")
    config_mod.remove_instance("demo")
    assert yaml.safe_load(cfg.read_text(encoding="utf-8"))["instances"] == {}


def test_token_dir_can_be_isolated_per_environment(tmp_path, monkeypatch):
    monkeypatch.setenv("FRCLI11_TOKEN_DIR", str(tmp_path / "tokens"))
    cfg = ServerConfig(name="env-demo", url="http://example.test", username="u")
    assert token_cache_dir() == tmp_path / "tokens"
    assert cfg.token_file == token_file_for("env-demo") == tmp_path / "tokens" / "env-demo.json"
