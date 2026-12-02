#!/usr/bin/env python3
"""월말·월초 종목 스크리닝: 실적 기울기 + "한화솔루션형" 월봉 바닥 템플릿 (SKILL.md 3-11).

사용자 요청 (2026-12-02):
  - 영업이익과 영업이익률의 기울기가 + 인 종목을 고른다.
  - 특히 **마이너스였다가 플러스로 돈 종목(흑자 전환)** 이 가장 좋다 → 최우선 순위.

데이터: 네이버 증권 (사용자 허락 2026-11-27)
  - 시가총액 순위:  m.stock.naver.com/api/stocks/marketValue/{KOSPI|KOSDAQ}
  - 분기 실적:      m.stock.naver.com/api/stock/{code}/finance/quarter (확정치만 사용, 컨센서스 제외)
  - 월봉:           m.stock.naver.com/api/chart/domestic/item/{code}/month

사용 예:
  python3 kr_screen.py                       # KOSPI 200 + KOSDAQ 100, 실적 + 기울기 종목만
  python3 kr_screen.py --kospi 100 --kosdaq 0
  python3 kr_screen.py --codes 009830 005930 # 지정 종목만 (실적 조건과 무관하게 모두 출력)
"""
import argparse
import re
import json
import sys
import time
import urllib.request
from datetime import date

UA = {"User-Agent": "Mozilla/5.0"}
BASE = "https://m.stock.naver.com/api"


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))


def num(s):
    try:
        return float(str(s).replace(",", ""))
    except (TypeError, ValueError):
        return None


def universe(market, n):
    out, page = [], 1
    while len(out) < n:
        d = get(f"{BASE}/stocks/marketValue/{market}?page={page}&pageSize=100")
        stocks = [s for s in d.get("stocks", []) if s.get("stockEndType") == "stock"]
        if not stocks:
            break
        out += [(s["itemCode"], s["stockName"]) for s in stocks]
        page += 1
    return out[:n]


def slope(ys):
    """최소제곱 기울기 (분기당 변화량)."""
    n = len(ys)
    xm, ym = (n - 1) / 2, sum(ys) / n
    den = sum((i - xm) ** 2 for i in range(n))
    return sum((i - xm) * (y - ym) for i, y in enumerate(ys)) / den if den else 0.0


def fundamentals(code, k=4):
    d = get(f"{BASE}/stock/{code}/finance/quarter")["financeInfo"]
    keys = [t["key"] for t in d["trTitleList"] if t.get("isConsensus") == "N"][-k:]
    cons = [t["key"] for t in d["trTitleList"] if t.get("isConsensus") == "Y"]
    rows = {r["title"]: r["columns"] for r in d["rowList"]}

    def series(title, ks):
        cols = rows.get(title, {})
        return [num(cols.get(x, {}).get("value")) for x in ks]

    op, opm = series("영업이익", keys), series("영업이익률", keys)
    if len(keys) < 3 or None in op or None in opm:
        return None
    turn_op = op[-1] > 0 and any(v < 0 for v in op[:-1])          # 영업이익 흑자 전환
    turn_opm = opm[-1] > 0 and any(v < 0 for v in opm[:-1])       # 이익률 플러스 전환
    nxt = series("영업이익", cons[:1]) if cons else []
    recent = slope(op[-3:]) > 0 and slope(opm[-3:]) > 0                # 최근 3분기도 오르는 중
    return {
        "q": keys, "op": op, "opm": opm, "recent_up": recent,
        "op_slope": slope(op), "opm_slope": slope(opm),
        "turnaround": turn_op or turn_opm,
        "cons_next": nxt[0] if nxt else None, "cons_key": cons[0] if cons else None,
    }


def monthly(code, months=48):
    y = date.today().year - months // 12 - 2
    bars = get(f"{BASE}/chart/domestic/item/{code}/month?startDateTime={y}01010000&endDateTime=209912310000")
    return [{"t": b["localDate"], "o": b["openPrice"], "h": b["highPrice"], "l": b["lowPrice"],
             "c": b["closePrice"], "v": b["accumulatedTradingVolume"]} for b in bars]


def ma(xs, n, i):
    return sum(xs[i - n + 1:i + 1]) / n if i >= n - 1 else None


def template(bars):
    """한화솔루션형 월봉 단계 (SKILL.md 3-11) 간이 판정."""
    if len(bars) < 26:
        return {"stage": "-", "note": "월봉 부족"}
    c = [b["c"] for b in bars]
    i = len(bars) - 1
    m5, m20 = ma(c, 5, i), ma(c, 20, i)
    m20_prev = ma(c, 20, i - 3)
    std = (sum((x - m20) ** 2 for x in c[i - 19:i + 1]) / 20) ** 0.5
    bb_lo = m20 - 2 * std
    last6 = bars[-6:]
    big_red = any((b["c"] / b["o"] - 1) <= -0.15 for b in last6)                     # ① 장대음봉
    bb_touch = any(b["l"] <= (ma(c, 20, k) - 2 * (sum((x - ma(c, 20, k)) ** 2 for x in c[k - 19:k + 1]) / 20) ** 0.5) * 1.02
                   for k, b in zip(range(i - 5, i + 1), last6))                       # ② 아래꼬리가 볼린저 하단 터치
    doji_low = any(abs(b["c"] / b["o"] - 1) <= 0.04 and b["c"] < m20 for b in last6)  # ② 20선 아래 도지
    surge = any((b["c"] / b["o"] - 1) >= 0.20 for b in last6)                          # ③ 급등
    m20_dir = "↑" if m20 > m20_prev * 1.002 else "↓" if m20 < m20_prev * 0.998 else "→"
    if surge and c[-1] > m20:
        stage = "③급등 후 ④완만/⑤상승턴 관찰"
    elif (doji_low or bb_touch) and big_red:
        stage = "②바닥 도지(볼린저 하단) → ③급등 대기"
    elif big_red:
        stage = "①장대음봉 → ② 대기"
    else:
        stage = "템플릿 밖"
    return {"stage": stage, "price": c[-1], "m5": m5, "m20": m20, "m20_dir": m20_dir,
            "bb_lo": bb_lo, "bb_touch": bb_touch, "above20": c[-1] > m20}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--kospi", type=int, default=200)
    p.add_argument("--kosdaq", type=int, default=100)
    p.add_argument("--codes", nargs="*")
    p.add_argument("--delay", type=float, default=0.3)
    p.add_argument("--json")
    a = p.parse_args()

    if a.codes:
        names = {}
        for code in a.codes:
            try:
                names[code] = get(f"{BASE}/stock/{code}/integration").get("stockName", code)
            except Exception:
                names[code] = code
        uni = list(names.items())
    else:
        uni = universe("KOSPI", a.kospi) + universe("KOSDAQ", a.kosdaq)
        uni = [(c, n) for c, n in uni if not re.search(r"우[A-Z]?$", n)]  # 우선주 제외

    picks = []
    for code, name in uni:
        try:
            f = fundamentals(code)
            time.sleep(a.delay)
            if not f:
                continue
            # 조건: 영업이익·이익률 기울기 + 이고, 최근 분기는 흑자(이익률 +)여야 한다.
            ok = f["op_slope"] > 0 and f["opm_slope"] > 0 and f["op"][-1] > 0 and f["opm"][-1] > 0
            if not ok and not a.codes:
                continue
            t = template(monthly(code))
            time.sleep(a.delay)
            picks.append({"code": code, "name": name, "ok": ok, **f, **t})
        except Exception as e:  # 개별 종목 오류는 건너뛴다
            print(f"skip {code} {name}: {e}", file=sys.stderr)

    # 정렬: ① 흑자 전환 + 최근 3분기도 상승 ② 흑자 전환 ③ 최근 상승 ④ 이익률 기울기 큰 순
    picks.sort(key=lambda r: (not r["ok"], not (r["turnaround"] and r["recent_up"]), not r["turnaround"],
                              not r["recent_up"], -r["opm_slope"]))
    if a.json:
        with open(a.json, "w", encoding="utf-8") as fh:
            json.dump(picks, fh, ensure_ascii=False, indent=1)

    print(f"스크리닝 {date.today()} — 대상 {len(uni)}종목, 영업이익·이익률 기울기 + : {sum(r['ok'] for r in picks)}종목 "
          f"(★ 흑자 전환, ★★ 흑자 전환 + 최근 3분기도 상승, ↗ 최근 3분기 상승)\n")
    for r in picks:
        star = ("★★" if r["recent_up"] else "★ ") if r["turnaround"] else ("↗ " if r["recent_up"] else "  ")
        ops = " → ".join(f"{v:,.0f}" for v in r["op"])
        opms = " → ".join(f"{v:.1f}" for v in r["opm"])
        cons = f" | 다음분기 컨센서스 {r['cons_next']:,.0f}" if r.get("cons_next") is not None else ""
        print(f"{star} {r['name']}({r['code']}) {'' if r['ok'] else '[기울기 조건 미달] '}"
              f"영업이익(억) {ops} | 이익률(%) {opms}{cons}")
        if r.get("price"):
            print(f"    월봉: {r['price']:,.0f}원, 20선 {r['m20']:,.0f}({r['m20_dir']}) {'위' if r['above20'] else '아래'}, "
                  f"볼린저 하단 {r['bb_lo']:,.0f}{' 터치' if r['bb_touch'] else ''} → {r['stage']}")


if __name__ == "__main__":
    main()
