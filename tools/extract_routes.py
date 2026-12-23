#!/usr/bin/env python3
"""从 FineReport V11 安装包提取 REST 控制器路由（只读、离线）。

用法:
    python tools/extract_routes.py --home "$FINEREPORT_HOME" \
        --json docs/逆向/v11-rest-routes.json

扫描 WEB-INF/lib 与 plugins 下包含 Spring 映射注解的 class，调用 javap -v -p，
解析类级 RequestMapping 前缀和方法级 value/method。结果是静态清单，不代表当前
账号或插件已启用；可达性另行验证。
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

ANNOTATIONS = ("RequestMapping", "GetMapping", "PostMapping", "PutMapping", "DeleteMapping", "PatchMapping")
ANN_RE = "|".join(ANNOTATIONS)
MAP_METHOD = {a: a[:-7].upper() for a in ANNOTATIONS if a != "RequestMapping"}
MAP_METHOD["RequestMapping"] = None


def discover_jars(home: Path):
    """兼容安装器根目录、解包后的 webroot、以及常见 WAR/Tomcat 布局。"""
    jars = []
    if (home / "webapps/webroot/WEB-INF/lib").is_dir():
        # 安装器根：服务端 lib + 安装器根 plugins（不要重复扫 webroot 下的插件副本）
        bases = [home / "webapps/webroot/WEB-INF/lib", home / "plugins"]
    elif (home / "WEB-INF/lib").is_dir():
        # 直接指向解包后的 webroot（Tomcat/WAR 展开）
        bases = [home / "WEB-INF/lib", home / "WEB-INF/plugins", home / "plugins"]
    else:
        # 自定义部署：在给定根目录下找 fine-*.jar / plugin-*.jar，避免强迫使用者猜布局
        bases = []
        for p in home.rglob("*.jar"):
            if "designerbackup" in p.parts or "/backup" in p.as_posix():
                continue
            if p.name.startswith(("fine-", "fr-plugin-", "plugin-")) or "/WEB-INF/lib" in p.as_posix():
                jars.append(p)
    for base in bases:
        if not base.exists():
            continue
        for p in base.rglob("*.jar"):
            if "designerbackup" in p.parts or "/backup" in p.as_posix():
                continue
            jars.append(p)
    return sorted(set(jars))

def candidate_classes(jars):
    classes = {}
    needles = [b"RequestMapping", b"GetMapping", b"PostMapping", b"PutMapping", b"DeleteMapping", b"PatchMapping"]
    for jar in jars:
        try:
            z = zipfile.ZipFile(jar)
        except (zipfile.BadZipFile, OSError):
            continue
        for name in z.namelist():
            if not name.endswith(".class") or "$" in name:
                continue
            try:
                b = z.read(name)
            except Exception:
                continue
            if any(n in b for n in needles):
                classes.setdefault(name[:-6].replace("/", "."), jar)
    return classes


def parse_annotation_block(lines):
    """Return list of (annotation_name, body_text)."""
    out = []
    i = 0
    while i < len(lines):
        m = re.search(r"\.(" + ANN_RE + r")\($", lines[i].strip())
        if m:
            name = m.group(1)
            depth = 1
            body = []
            i += 1
            while i < len(lines) and depth > 0:
                line = lines[i]
                depth += line.count("(") - line.count(")")
                if depth > 0:
                    body.append(line.strip())
                i += 1
            out.append((name, "\n".join(body)))
        else:
            i += 1
    return out


def values(body, key):
    m = re.search(rf"\b{key}=\[(.*?)\]", body, re.S)
    if m:
        return re.findall(r'"([^"]*)"', m.group(1))
    m = re.search(rf'\b{key}="([^"]*)"', body)
    return [m.group(1)] if m else []


def parse_javap(text):
    # split method blocks: lines starting with two spaces and a method declaration ending ;
    method_re = re.compile(r"^  (?:public|protected|private|static|final|synchronized|native|abstract|default|strictfp)\b.*\([^;]*\).*;\s*$")
    lines = text.splitlines()
    starts = [i for i, l in enumerate(lines) if method_re.match(l)]
    class_prefixes = []
    methods = []
    # class-level annotations live at indentation 2, usually after all methods
    class_lines = []
    if starts:
        class_lines = [l for l in lines[starts[-1] + 1:] if l.startswith("  RuntimeVisibleAnnotations:") or l.startswith("    0:") or l.startswith("      ") or l.startswith("        ")]
    else:
        class_lines = lines
    # javap prints class-level attributes at indentation 0; method attributes at 4 spaces.
    for i, l in enumerate(lines):
        if l.startswith("RuntimeVisibleAnnotations:"):
            block = []
            j = i + 1
            while j < len(lines) and lines[j].startswith(" "):
                block.append(lines[j])
                j += 1
            class_prefixes.extend(parse_annotation_block(block))
    for n, s in enumerate(starts):
        e = starts[n + 1] if n + 1 < len(starts) else len(lines)
        block = lines[s:e]
        decl = block[0].strip().rstrip(";")
        if "(" not in decl:
            continue
        method_name = decl.split("(")[0].split()[-1]
        anns = []
        i = 0
        while i < len(block):
            if block[i].startswith("    RuntimeVisibleAnnotations:"):
                sub = []
                j = i + 1
                while j < len(block) and (block[j].startswith("      ") or block[j].startswith("        ")):
                    sub.append(block[j].strip())
                    j += 1
                anns.extend(parse_annotation_block(sub))
                i = j
            else:
                i += 1
        methods.append((method_name, anns))
    return class_prefixes, methods


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--home", default=os.environ.get("FINEREPORT_HOME", ""))
    ap.add_argument("--json", default="docs/逆向/v11-rest-routes.json")
    ap.add_argument("--md", default="")
    args = ap.parse_args()
    if not args.home:
        ap.error("必须设置 $FINEREPORT_HOME 或用 --home 指定 FineReport 安装目录")
    home = Path(args.home)
    if not home.is_dir():
        ap.error(f"找不到 FineReport 安装目录: {home}")
    jars = discover_jars(home)
    candidates = candidate_classes(jars)
    print(f"jars={len(jars)} candidate classes={len(candidates)}")
    cp = os.pathsep.join(str(j) for j in jars)
    routes = []
    failures = []
    # javap accepts many classes at once; chunk to keep output manageable.
    items = sorted(candidates.items())
    for off in range(0, len(items), 80):
        chunk = items[off:off + 80]
        proc = subprocess.run(["javap", "-v", "-p", "-classpath", cp] + [c for c, _ in chunk],
                              capture_output=True, text=True, timeout=300)
        if proc.returncode != 0 and not proc.stdout:
            failures.append({"classes": [c for c, _ in chunk], "error": proc.stderr[:500]})
            continue
        blocks = re.split(r"(?m)^Classfile ", proc.stdout)
        by_class = {}
        for b in blocks[1:]:
            m = re.search(r"this_class: #\d+\s+//\s+([\w/$]+)", b)
            if m:
                by_class[m.group(1).replace("/", ".")] = "Classfile " + b
        for cls, jar in chunk:
            text = by_class.get(cls)
            if text is None:
                continue
            try:
                class_anns, methods = parse_javap(text)
            except Exception as exc:
                failures.append({"class": cls, "error": str(exc)})
                continue
            prefixes = [v for name, body in class_anns if name == "RequestMapping" for v in values(body, "value") + values(body, "path")]
            if not prefixes:
                prefixes = [""]
            for prefix in prefixes:
                # class-level method restriction is rare; only use method annotations for HTTP verbs.
                for mname, anns in methods:
                    for aname, abody in anns:
                        if aname not in ANNOTATIONS:
                            continue
                        paths = values(abody, "value") + values(abody, "path")
                        if not paths:
                            paths = [""]
                        methods_spec = re.findall(r"RequestMethod;\.([A-Z]+)", abody)
                        if methods_spec:
                            verbs = methods_spec
                        elif MAP_METHOD[aname]:
                            verbs = [MAP_METHOD[aname]]
                        else:
                            verbs = ["ANY"]
                        for p in paths:
                            full = (prefix.rstrip("/") + "/" + p.lstrip("/")).rstrip("/") or "/"
                            routes.append({
                                "path": full,
                                "methods": sorted(set(verbs)),
                                "controller": cls,
                                "method": mname,
                                "jar": jar.relative_to(home).as_posix(),
                            })
    # de-duplicate identical path/method/controller/method
    uniq = {}
    for r in routes:
        uniq[(r["path"], tuple(r["methods"]), r["controller"], r["method"], r["jar"])] = r
    routes = sorted(uniq.values(), key=lambda r: (r["path"], r["controller"], r["method"]))
    out = Path(args.json)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(routes, ensure_ascii=False, indent=2), encoding="utf-8")
    get_only = [r for r in routes if r["methods"] == ["GET"]]
    print(f"routes={len(routes)} GET={len(get_only)} controllers={len({r['controller'] for r in routes})} failures={len(failures)}")
    if args.md:
        by_ctl = defaultdict(list)
        for r in routes:
            by_ctl[r["controller"]].append(r)
        lines = ["# FineReport 11 REST 路由静态清单", "",
                 f"来源：`$FINEREPORT_HOME` 的 WEB-INF/lib 与 plugins JAR；共 {len(routes)} 条路径/方法组合，"
                 f"{len(by_ctl)} 个控制器。此文件由 `tools/extract_routes.py` 生成。", "",
                 "本文件是生成时安装包（含当时已安装的插件）的快照；不同 V11 小版本、部署类型和插件组合的",
                 "路由数量/路径会不同。换环境请用目标安装包的 JAR 重新生成；静态清单也不等于运行时可达，",
                 "服务端权限与启用状态还会过滤接口。", ""]
        for ctl in sorted(by_ctl):
            rs = by_ctl[ctl]
            lines.append(f"## `{ctl}`（{len(rs)} 条）")
            lines.append("")
            for r in rs:
                lines.append(f"- `{'/'.join(r['methods'])} {r['path']}` → `{r['method']}`")
            lines.append("")
        Path(args.md).write_text("\n".join(lines), encoding="utf-8")
    if failures:
        Path(str(out) + ".failures.json").write_text(json.dumps(failures, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"warnings={len(failures)} see {out}.failures.json")


if __name__ == "__main__":
    main()
