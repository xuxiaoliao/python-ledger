#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
懂车帝（dongchedi.com）选车爬虫：找出「预算内落地 + 带城区 NOA」的车型

背景（重要，决定了脚本怎么用）
--------------------------------
懂车帝的车型/价格数据有一个**免登录**接口可以直连：
    /motor/pc/car/rank_data?aid=1839&app_name=auto_web_pc&count=100&offset=0&order=1&tab_id=1
但「参数配置」页（判断有没有城区 NOA 的唯一可靠来源）
    /auto/series/<series_id>/param
对**未登录会话会强制跳转 login-required**，游客 cookie 也会被踢回登录页。
所以本脚本分两档：

  1) 免登录模式（默认）
     拉全部车型 + 指导价，按「落地价 ≤ 预算」筛出候选，输出清单和链接。
     无法判断城区 NOA —— 要判断请用第 2 档。

  2) 带登录 cookie 模式
     python 333.py --cookie "你的cookie"
     逐个打开候选车型的配置页，匹配「城市导航辅助驾驶 / 城区导航辅助驾驶 / 城市NOA」，
     只留下真正带城区 NOA 的车。

怎么拿 cookie（30 秒）：
    浏览器打开 https://www.dongchedi.com 并登录
    → F12 → Network → 刷新页面 → 点第一个请求 → Request Headers → 复制 Cookie 整行
    → python 333.py --cookie "复制的整行"
    也可以用 --cookie-file cookie.txt 从文件读。

用法：
    python 333.py                          # 10 万内落地候选（免登录）
    python 333.py --max-landed 12          # 放宽到 12 万落地
    python 333.py --cookie "..."; --noa-only   # 只输出带城区 NOA 的车
    python 333.py --fuel ice               # 按燃油车 10% 购置税估算
    python 333.py --top 50                 # 控制台多打印一些（默认 30）

输出：
    控制台表格 + 同目录 CSV（UTF-8-SIG，Excel 直接打开）
只依赖标准库。
"""

import argparse
import csv
import json
import sys
import time
import unicodedata
import urllib.error
import urllib.request
from pathlib import Path

BASE = "https://www.dongchedi.com"
# 免登录可用的车型榜接口
RANK_API = BASE + "/motor/pc/car/rank_data?aid=1839&app_name=auto_web_pc&count=100&offset={offset}&order=1&tab_id=1"
SERIES_PARAM = BASE + "/auto/series/{series_id}/param"

DEFAULT_UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)
# 配置页里出现的城区 NOA 相关字样，命中任一即视为支持
NOA_KEYS = ("城市导航辅助驾驶", "城区导航辅助驾驶", "城市NOA", "城区NOA", "城市领航辅助")

# 终端里中文占两列，表格才不歪
for _stream in (sys.stdout, sys.stderr):
    try:
        if _stream.encoding and _stream.encoding.lower().replace("-", "") != "utf8":
            _stream.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass


def display_width(text):
    return sum(2 if unicodedata.east_asian_width(ch) in "WF" else 1 for ch in str(text))


def pad(text, width):
    text = str(text)
    if display_width(text) > width:
        kept, used = [], 0
        for ch in text:
            w = 2 if unicodedata.east_asian_width(ch) in "WF" else 1
            if used + w > width - 1:
                break
            kept.append(ch)
            used += w
        text = "".join(kept) + "…"
    return text + " " * max(0, width - display_width(text))


def http_get(url, cookie=None, timeout=25, retries=1):
    """GET 文本；返回 (状态码, 解码后的文本)。"""
    headers = {"User-Agent": DEFAULT_UA, "Referer": BASE + "/", "Accept": "*/*"}
    if cookie:
        headers["Cookie"] = cookie
    last_error = None
    for attempt in range(retries + 1):
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.status, resp.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as exc:
            return exc.code, exc.read().decode("utf-8", errors="replace")
        except urllib.error.URLError as exc:
            last_error = exc
            if attempt < retries:
                time.sleep(1.5)
    raise RuntimeError(f"请求失败 {url}: {last_error}")


def fetch_all_series(cookie=None, max_pages=40, quiet=False):
    """分页拿全部在售车型（含指导价区间）。"""
    series, offset, pages = [], 0, 0
    while pages < max_pages:
        status, text = http_get(RANK_API.format(offset=offset), cookie)
        if status != 200 or not text.strip():
            if not quiet:
                print(f"  [警告] offset={offset} 返回 {status}/空，停止分页")
            break
        payload = json.loads(text)
        data = payload.get("data") or {}
        chunk = data.get("list") or []
        series.extend(chunk)
        pages += 1
        if not quiet:
            print(f"  第 {pages} 页：累计 {len(series)} 款", end="\r")
        if not (data.get("paging") or {}).get("has_more"):
            break
        offset += 100
        time.sleep(0.2)
    if not quiet:
        print()
    return series


def landed_cost(price_wan, tax_rate):
    """指导价(万元) -> 落地价(元)：裸车 + 购置税 + 保险 + 上牌。"""
    price = float(price_wan) * 10000
    purchase_tax = price / 1.13 * tax_rate   # 购置税按不含增值税价计
    insurance = max(3500.0, price * 0.045)   # 交强+商业，粗估
    plate = 500.0
    return price + purchase_tax + insurance + plate


def check_noa(series_id, cookie):
    """打开配置页判断是否带城区 NOA。返回 True/False/None(无法判断)。"""
    status, html = http_get(SERIES_PARAM.format(series_id=series_id), cookie, timeout=25)
    if status != 200 or not html:
        return None
    if "login-required" in html:
        return None                      # 登录墙
    return any(key in html for key in NOA_KEYS)


def build_candidates(series, budget, tax_rate, sort_desc=True):
    """按顶配落地价筛候选：只有顶配都在预算内，才保证「带 NOA 的版型」也买得起。"""
    rows = []
    for item in series:
        max_price = item.get("max_price") or 0
        min_price = item.get("min_price") or 0
        if not max_price or max_price <= 0:
            continue
        landed = landed_cost(max_price, tax_rate)
        if landed > budget:
            continue
        rows.append({
            "series_id": item.get("series_id"),
            "name": item.get("series_name") or "",
            "brand": item.get("brand_name") or "",
            "price": item.get("price") or f"{min_price}-{max_price}万",
            "min_price": min_price,
            "max_price": max_price,
            "landed_top": landed,
            "link": f"{BASE}/auto/series/{item.get('series_id')}",
            "noa": None,
        })
    # 默认从预算上限往下排：带城区 NOA 的车基本都在高价段，便宜的微型车/货车没参考价值
    rows.sort(key=lambda r: r["landed_top"], reverse=sort_desc)
    return rows


def print_table(rows, top, show_noa):
    if not rows:
        print("没有符合条件的车型，试着放宽 --max-landed。")
        return
    cols = ["车型", "品牌", "指导价", "顶配落地(万)", "城区NOA"]
    widths = [22, 12, 20, 14, 10]
    if not show_noa:
        cols.pop()
        widths.pop()

    header = "".join(pad(c, w) for c, w in zip(cols, widths))
    print()
    print(header)
    print("-" * sum(widths))
    for r in rows[:top]:
        cells = [
            r["name"],
            r["brand"],
            r["price"],
            f'{r["landed_top"] / 10000:.2f}',
        ]
        if show_noa:
            mark = {True: "有", False: "无", None: "待验证"}.get(r["noa"], "待验证")
            cells.append(mark)
        print("".join(pad(c, w) for c, w in zip(cells, widths)))
    if len(rows) > top:
        print(f"... 共 {len(rows)} 款，控制台只显示前 {top} 条，完整清单见 CSV")
    print()


def save_csv(rows, path, show_noa):
    with path.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.writer(fh)
        header = ["车型", "品牌", "指导价", "最低配指导价(万)", "顶配指导价(万)",
                  "顶配落地(万元)", "懂车帝链接"]
        if show_noa:
            header.append("城区NOA")
        writer.writerow(header)
        for r in rows:
            line = [r["name"], r["brand"], r["price"], r["min_price"], r["max_price"],
                    f'{r["landed_top"] / 10000:.2f}', r["link"]]
            if show_noa:
                line.append({True: "有", False: "无", None: "待验证"}.get(r["noa"], "待验证"))
            writer.writerow(line)


def main():
    parser = argparse.ArgumentParser(description="懂车帝选车：预算内落地 + 城区 NOA")
    parser.add_argument("--max-landed", type=float, default=10, help="落地预算（万元），默认 10")
    parser.add_argument("--fuel", choices=["ev", "ice"], default="ev",
                        help="ev=新能源(购置税减半 5%%)，ice=燃油(10%%)，默认 ev")
    parser.add_argument("--cookie", default=None, help="懂车帝登录 Cookie（判断 NOA 必需）")
    parser.add_argument("--cookie-file", default=None, help="从文件读取 Cookie")
    parser.add_argument("--noa-only", action="store_true", help="只输出带城区 NOA 的车")
    parser.add_argument("--top", type=int, default=30, help="控制台显示条数，默认 30")
    parser.add_argument("--sort", choices=["desc", "asc"], default="desc",
                        help="desc=从预算上限往下（默认，优先看高价段车型），asc=便宜优先")
    parser.add_argument("--max-pages", type=int, default=40, help="最多抓多少页车型")
    parser.add_argument("--series", type=str, default=None,
                        help="只检查指定车型（series_id，逗号分隔），调试用")
    args = parser.parse_args()

    cookie = args.cookie
    if args.cookie_file:
        cookie = Path(args.cookie_file).read_text(encoding="utf-8").strip()

    budget = args.max_landed * 10000
    tax_rate = 0.05 if args.fuel == "ev" else 0.10
    print(f"预算：落地 ≤ {args.max_landed} 万  计税：{'新能源 5%' if args.fuel == 'ev' else '燃油 10%'}")
    print(f"Cookie：{'已提供（可判断 NOA）' if cookie else '未提供（只筛价格，无法判断 NOA）'}")

    print("正在拉取懂车帝车型列表 ...")
    series = fetch_all_series(cookie, max_pages=args.max_pages)
    print(f"共 {len(series)} 款在售车型")

    rows = build_candidates(series, budget, tax_rate, sort_desc=(args.sort == "desc"))
    if args.series:
        wanted = {int(x) for x in args.series.split(",") if x.strip()}
        rows = [r for r in rows if r["series_id"] in wanted]
    print(f"顶配落地 ≤ {args.max_landed} 万的候选：{len(rows)} 款")

    show_noa = bool(cookie)
    if cookie and rows:
        print("正在逐个打开配置页判断城区 NOA（会慢一些）...")
        unable = 0
        for index, row in enumerate(rows, 1):
            result = check_noa(row["series_id"], cookie)
            row["noa"] = result
            if result is None:
                unable += 1
            print(f"  [{index}/{len(rows)}] {row['name']:<20} -> "
                  f"{ {True: '有城区NOA', False: '无', None: '无法判断(登录墙)'}.get(result) }", end="\r")
            time.sleep(0.6)
        print()
        if unable:
            print(f"注意：{unable} 款被登录墙挡住，cookie 可能已失效。")
        if args.noa_only:
            rows = [r for r in rows if r["noa"] is True]
            print(f"过滤后带城区 NOA：{len(rows)} 款")

    print_table(rows, args.top, show_noa)
    out = Path(__file__).with_name("懂车帝_10万内候选.csv" if not args.noa_only else "懂车帝_10万内带城区NOA.csv")
    save_csv(rows, out, show_noa)
    print(f"已保存：{out}")


if __name__ == "__main__":
    main()