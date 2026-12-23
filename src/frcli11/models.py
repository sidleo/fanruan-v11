"""数据模型"""

from dataclasses import dataclass, field
import os
from typing import Optional
from pathlib import Path


def token_cache_dir() -> Path:
    """实例 token 缓存目录；可用 FRCLI11_TOKEN_DIR 按环境隔离。"""
    configured = os.environ.get("FRCLI11_TOKEN_DIR", "").strip()
    if configured:
        return Path(configured).expanduser()
    return Path.home() / ".frcli11" / "tokens"


def token_file_for(instance_name: str) -> Path:
    return token_cache_dir() / f"{instance_name}.json"


@dataclass
class ServerConfig:
    """FineReport 服务器配置"""
    name: str
    url: str
    username: str
    password: Optional[str] = None
    workspace: str = "/webroot"
    token_file: Optional[Path] = None

    def __post_init__(self):
        if self.token_file is None:
            self.token_file = token_file_for(self.name)


@dataclass
class TokenCache:
    """Token 缓存"""
    instance: str
    token: str
    expires_at: float
    created_at: float
    cookies: dict = field(default_factory=dict)


@dataclass
class ReportInfo:
    """报表文件信息"""
    name: str
    path: str
    is_directory: bool = False
    size: Optional[int] = None
    modified: Optional[str] = None
