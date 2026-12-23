#!/usr/bin/env python3
"""为 V11 REST 路由生成归类覆盖台账（静态归类，不代表实机权限/插件已启用）。

用法:
  python tools/build_coverage.py docs/逆向/v11-rest-routes.json \
      --json docs/逆向/v11-interface-ledger.json \
      --md docs/逆向/v11-interface-ledger.md
"""
from __future__ import annotations
import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

# (path, allowed HTTP methods) implemented and live-verified on the target V11 instance
INTEGRATED = {
    "/system/version": {"GET", "HEAD"},
    "/system/health": {"GET", "HEAD"},
    "/login": {"POST"},
    "/login/config": {"GET"},
    "/login/password/strategy": {"GET"},
    "/login/password/waring/time": {"GET"},
    "/v10/decision/modules": {"GET"},
    "/v10/templates/all": {"GET"},
    "/v10/report/template/paras": {"GET"},
    "/v10/serverdatasets": {"GET"},
    "/v10/{datasetname}/datasetcolumns": {"GET"},
    "/v10/entries": {"GET"},
    "/v10/entry/roots": {"GET"},
    "/v10/entries/all": {"GET"},
    "/v10/message/unread": {"GET"},
    "/v10/message/list": {"GET"},
    "/v10/users": {"POST"},
    "/v10/user/account": {"GET"},
    "/v10/departments": {"GET"},
    "/v10/posts": {"GET"},
    "/v10/user/roles": {"GET"},
    "/v10/user/language": {"GET"},
    "/v10/favorite/entry/list": {"GET"},
    "/v10/homepages": {"GET"},
    "/v10/log/size": {"GET"},
    "/v10/schedule/task/names": {"GET"},
    "/v10/schedule/task/search": {"POST"},
    "/v10/schedule/task/log/info": {"POST"},
    "/v10/schedule/task/log/details": {"GET"},
    "/v10/schedule/record/search": {"POST"},
    "/v10/schedule/task/{taskName}/exists": {"GET"},
    "/v10/schedule/executing": {"GET"},
    "/v10/schedule/info/executing": {"GET"},
    "/v10/schedule/record/list": {"GET"},
    "/v10/schedule/setting": {"GET"},
    "/remote/design/check": {"POST"},
    "/remote/design/verify": {"POST"},
    "/remote/design/channel": {"POST"},
    "/remote/design/service": {"GET", "POST"},
    "/remote/design/main/version": {"GET", "POST"},
    "/view/report": {"GET", "POST"},
}

# implemented in CLI but target account cannot exercise (permission or empty data)
IMPLEMENTED_UNVERIFIED = {
    "/v10/schedule/task": {"POST", "PUT"},
    "/v10/schedule/task/{taskId}/state": {"POST"},
    "/v10/schedule/task/deletes": {"POST"},
    "/v10/schedule/task/{taskId}/once": {"POST"},
    "/v10/attach/upload": {"POST"},
    "/v10/attach/remove/{attachId}": {"DELETE"},
    "/v10/authority/config": {"GET"},
    "/v10/report/templates/all/authentication": {"GET"},
}

# Optional inspect plugin endpoints are not in server JAR scan; notes mention them separately.


def classify(r):
    path = r["path"]
    methods = set(r["methods"])
    jar = r.get("jar", "")
    if path in INTEGRATED and methods & INTEGRATED[path]:
        return "integrated", "CLI 已实现，目标 V11 实机只读/受控验证通过（详情见实测记录）"
    if path in IMPLEMENTED_UNVERIFIED and methods & IMPLEMENTED_UNVERIFIED[path]:
        return "implemented_unverified", "CLI 已实现，目标账号无权限或返回空，需高权限账号复核"
    if jar.startswith("plugins/"):
        return "not_integrated_plugin_optional", "插件自带接口，取决于插件版本与是否启用；未进通用命令"
    if path.startswith(("/view/", "/nx/", "/data/portal", "/v10/mobile", "/client/", "/url/", "/plugin/private", "/plugin/public")):
        return "not_integrated_ui_internal", "页面渲染、移动端或内部 UI 通道，不单独封装"
    if path.startswith(("/login/", "/logout", "/v10/register", "/v10/plugin/", "/v10/cloud")):
        return "not_integrated_auth_plugin", "登录/验证码/许可/插件安装等身份或安装流程，只保留登录所需最小调用"
    if "GET" not in methods or methods - {"GET", "HEAD"}:
        return "not_integrated_write_or_unknown", "写操作、删除/清理/集群运维或未验证方法，未开放为固定命令"
    return "not_integrated_read_candidate", "只读管理/配置接口；当前账号无权限或尚未确认请求参数，留作后续接入"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("routes_json")
    ap.add_argument("--json", default="docs/逆向/v11-interface-ledger.json")
    ap.add_argument("--md", default="docs/逆向/v11-interface-ledger.md")
    args = ap.parse_args()
    routes = json.loads(Path(args.routes_json).read_text(encoding="utf-8"))
    ledger = []
    for r in routes:
        status, reason = classify(r)
        ledger.append({**r, "status": status, "reason": reason})
    Path(args.json).write_text(json.dumps(ledger, ensure_ascii=False, indent=2), encoding="utf-8")
    counts = Counter(x["status"] for x in ledger)
    lines = ["# V11 REST 接口覆盖台账", "",
             f"来源：`{args.routes_json}`（{len(routes)} 条路径/方法组合）。由 `tools/build_coverage.py` 生成。",
             "",
             "归类为**静态基线**，对应生成时的安装包和验证环境；其他 V11 小版本、插件清单或部署方式下，",
             "路由、可达性与账号权限可能不同，换环境请重新提取路由、更新台账并按 `system version` 实测。",
             "标为 integrated 的项需结合 `docs/验证/v11实测记录.md`；其他项不代表永远不做，而是当前版本未封装或未获得验证条件。", "",
             "| 状态 | 数量 | 含义 |", "| --- | ---: | --- |"]
    meanings = {
        "integrated": "已实现并在目标 V11 服务验证",
        "implemented_unverified": "已实现，待更高权限/非空数据验证",
        "not_integrated_plugin_optional": "插件专属接口，按安装情况再接入",
        "not_integrated_ui_internal": "页面/UI/内部渲染通道",
        "not_integrated_auth_plugin": "登录、许可、插件安装等流程",
        "not_integrated_write_or_unknown": "写/运维/清理/未验证方法，未开放",
        "not_integrated_read_candidate": "只读管理接口，待权限与参数确认",
    }
    for status, n in counts.most_common():
        lines.append(f"| `{status}` | {n} | {meanings.get(status, '')} |")
    lines += ["", "## 已实现与待验证接口", ""]
    for status in ("integrated", "implemented_unverified"):
        lines.append(f"### {status}")
        lines.append("")
        for x in sorted((r for r in ledger if r["status"] == status), key=lambda r: r["path"]):
            lines.append(f"- `{'/'.join(x['methods'])} {x['path']}` — `{x['controller'].split('.')[-1]}#{x['method']}`")
        lines.append("")
    lines += ["## 按控制器归类", "", "| 控制器 | 总数 | 状态分布 |", "| --- | ---: | --- |"]
    by = defaultdict(list)
    for x in ledger:
        by[x["controller"]].append(x)
    for ctl in sorted(by):
        c = Counter(x["status"] for x in by[ctl])
        lines.append(f"| `{ctl}` | {len(by[ctl])} | " + ", ".join(f"{k}={v}" for k, v in c.most_common()) + " |")
    lines.append("")
    Path(args.md).write_text("\n".join(lines), encoding="utf-8")
    print(dict(counts))

if __name__ == "__main__":
    main()
