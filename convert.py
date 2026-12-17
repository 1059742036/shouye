#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""convert.py — 把 TVBox JSON 配置转换为 JS 配置（index.config.js）

用法:
  python3 convert.py                        # 拉上游默认源
  python3 convert.py --src path/to/x.json   # 用本地文件
  python3 convert.py --url https://...      # 指定上游
产物:
  index.config.js        可被 TVBox 客户端直接加载的 JS 配置
  index.config.js.md5    校验值（供客户端判断更新）
"""
import argparse, hashlib, json, os, re, sys, urllib.request

DEFAULT_URL = ("https://raw.githubusercontent.com/wliqi495-create/jaychou123/"
               "refs/heads/main/yingshi/test1.json")
OUT_JS = "index.config.js"
OUT_MD5 = "index.config.js.md5"

HEADER = """\
// index.config.js — TVBox JS 配置
// 由 convert.py 自动生成，不要手改。
// 上游: {url}
// 生成时间: {ts}
// 站点数: {n_sites}  jar: {spider}
"""


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "tvbox-src/1.0"})
    with urllib.request.urlopen(req, timeout=40) as r:
        return r.read().decode("utf-8", "replace")


def load(args):
    if args.src:
        return json.load(open(args.src, encoding="utf-8")), os.path.abspath(args.src)
    raw = fetch(args.url)
    return json.loads(raw), args.url


def jslit(obj, indent=2):
    """把 Python 对象转成 JS 字面量（JSON 是合法 JS 子集，这里做键名不加引号的美化）"""
    s = json.dumps(obj, ensure_ascii=False, indent=indent)
    return s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default="")
    ap.add_argument("--url", default=DEFAULT_URL)
    ap.add_argument("--out", default=OUT_JS)
    a = ap.parse_args()

    cfg, origin = load(a)
    sites = cfg.get("sites") or []
    spider = cfg.get("spider") or ""

    body = {
        "wallpaper": cfg.get("wallpaper", ""),
        "spider": spider,
        "warningText": cfg.get("warningText", ""),
        "sites": sites,
        "parses": cfg.get("parses", []),
        "ads": cfg.get("ads", []),
        "lives": cfg.get("lives", []),
    }
    # 上游若带其它字段，原样保留，避免丢功能
    for k, v in cfg.items():
        if k not in body:
            body[k] = v

    ts = __import__("time").strftime("%Y-%m-%d %H:%M:%S")
    out = HEADER.format(url=origin, ts=ts, n_sites=len(sites), spider=spider[:60])
    out += "\nconst config = " + jslit(body) + ";\n\n"
    # default 用不可枚举属性，兼容 ESM 消费方，同时避免 JSON.stringify 出现循环引用
    out += ("module.exports = config;\n"
            "Object.defineProperty(module.exports, 'default', { value: config, enumerable: false });\n")

    with open(a.out, "w", encoding="utf-8") as f:
        f.write(out)
    md5 = hashlib.md5(out.encode("utf-8")).hexdigest()
    open(OUT_MD5, "w").write(md5 + "\n")

    types = {}
    for s in sites:
        types[s.get("type")] = types.get(s.get("type"), 0) + 1
    print(f"上游: {origin}")
    print(f"站点: {len(sites)}  类型分布: {dict(sorted(types.items(), key=lambda x: str(x[0])))}")
    print(f"parses: {len(body['parses'])}  lives: {len(body['lives'])}  ads: {len(body['ads'])}")
    print(f"输出: {a.out}  {os.path.getsize(a.out)} bytes  md5={md5}")


if __name__ == "__main__":
    main()
