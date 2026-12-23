"""配置文件管理 - 支持多实例"""

import os
import yaml
from pathlib import Path
from typing import Optional
from .models import ServerConfig, token_file_for
from .exceptions import ConfigError


CONFIG_SEARCH_PATHS = [
    lambda: Path(os.environ.get("FRCLI11_CONFIG", "")) if os.environ.get("FRCLI11_CONFIG") else None,
    lambda: Path.home() / ".frcli11" / "config.yaml",
    lambda: Path.cwd() / ".frcli11.yaml",
]

CONFIG_DIR = Path.home() / ".frcli11"
DEFAULT_CONFIG_PATH = CONFIG_DIR / "config.yaml"

#: `frcli11 -i <实例> ...`（顶层选项）与 `FRCLI11_INSTANCE` 落到这里，
#: 子命令没显式传 `-i` 时作为默认实例。曾经顶层 `-i` 只写进 ctx.obj 没人读，
#: 于是 `frcli11 -i dev report list` 静默跑在默认（可能是生产）实例上。
CLI_INSTANCE: Optional[str] = None


def set_cli_instance(name: Optional[str]):
    global CLI_INSTANCE
    CLI_INSTANCE = name or None


def _config_write_path() -> Path:
    """保存配置时写回当前读取的配置：显式 FRCLI11_CONFIG 优先，其次已有配置，最后默认位置。"""
    explicit = os.environ.get("FRCLI11_CONFIG", "").strip()
    if explicit:
        return Path(explicit).expanduser()
    found = _find_config_file()
    return found or DEFAULT_CONFIG_PATH


def _find_config_file() -> Optional[Path]:
    """查找配置文件。

    显式 FRCLI11_CONFIG 是环境边界：文件不存在时视为空配置，绝不回落到
    本机默认/当前目录的配置，否则换环境配置会混入另一套实例与令牌。
    """
    explicit = os.environ.get("FRCLI11_CONFIG", "").strip()
    if explicit:
        path = Path(explicit).expanduser()
        return path if path.exists() else None
    for path_factory in CONFIG_SEARCH_PATHS:
        path = path_factory()
        if path and path.exists():
            return path
    return None


def load_full_config() -> dict:
    """加载完整配置文件"""
    path = _find_config_file()
    if not path:
        return {"default": None, "instances": {}}
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {"default": None, "instances": {}}


def load_config(name: str = None) -> ServerConfig:
    """加载指定实例的配置。name=None 时使用 default。"""
    config = load_full_config()
    instances = config.get("instances", {})

    if not instances:
        raise ConfigError("未配置任何 FineReport 实例。使用 `frcli11 server add` 添加实例。")

    if name is None:
        explicit = CLI_INSTANCE or os.environ.get("FRCLI11_INSTANCE")
        name = explicit or config.get("default")
        if not name:
            name = next(iter(instances))
        if name not in instances:
            # 显式 -i/FRCLI11_INSTANCE 传了不存在的名字时，别把他说成「默认实例」（真实会话里误导过）
            origin = "指定" if explicit else "默认"
            raise ConfigError(f"{origin}实例 '{name}' 不存在。可用实例: {list(instances.keys())}")

    if name not in instances:
        raise ConfigError(f"实例 '{name}' 不存在。可用实例: {list(instances.keys())}")

    inst = instances[name]
    return ServerConfig(
        name=name,
        url=inst["url"],
        username=inst["username"],
        password=inst.get("password"),
        workspace=inst.get("workspace", "/webroot"),
    )


def list_instances() -> list[str]:
    """列出所有已配置的实例名称。"""
    config = load_full_config()
    return list(config.get("instances", {}).keys())


def get_default_instance() -> Optional[str]:
    """获取默认实例名"""
    config = load_full_config()
    return config.get("default")


def save_instance(name: str, url: str, username: str, password: str = None,
                  workspace: str = "/webroot", set_default: bool = False):
    """保存/更新实例配置"""
    target = _config_write_path()
    target.parent.mkdir(parents=True, exist_ok=True)

    config = load_full_config()
    if "instances" not in config:
        config["instances"] = {}

    config["instances"][name] = {
        "url": url.rstrip("/"),
        "username": username,
        "workspace": workspace,
    }
    if password:
        config["instances"][name]["password"] = password

    if set_default or not config.get("default"):
        config["default"] = name

    with open(target, "w", encoding="utf-8") as f:
        yaml.dump(config, f, allow_unicode=True, default_flow_style=False)


def remove_instance(name: str):
    """删除实例配置"""
    config = load_full_config()
    instances = config.get("instances", {})

    if name not in instances:
        raise ConfigError(f"实例 '{name}' 不存在")

    del instances[name]

    if config.get("default") == name:
        config["default"] = next(iter(instances), None)

    with open(_config_write_path(), "w", encoding="utf-8") as f:
        yaml.dump(config, f, allow_unicode=True, default_flow_style=False)

    # 清理 token 缓存（目录可用 FRCLI11_TOKEN_DIR 覆盖）
    token_file = token_file_for(name)
    if token_file.exists():
        token_file.unlink()


def set_default_instance(name: str):
    """设置默认实例"""
    config = load_full_config()
    instances = config.get("instances", {})

    if name not in instances:
        raise ConfigError(f"实例 '{name}' 不存在")

    config["default"] = name

    target = _config_write_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    with open(target, "w", encoding="utf-8") as f:
        yaml.dump(config, f, allow_unicode=True, default_flow_style=False)
