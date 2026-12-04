#!/usr/bin/env python3
"""보유 포지션 장중 매도(청산) 신호 감시 — 30분봉 (사용자 요청 2026-12-04).

사용자는 매수 타점은 잘 맞추지만 매도를 놓친다. Plus500(나스닥100 선물 CFD)은 API가 없어
주문은 사용자가 직접 한다. 이 스크립트는 '정리하라' 신호만 판정한다.
판단은 사용자 원칙대로 QQQ 정규장 30분봉으로 하고 NDX 환산값을 함께 쓴다.

매도 신호 (SKILL.md 3-12 처마 끝 고드름, 핵심 매도 기법):
  A. 쌍봉: 최근 30분봉 두 고점이 0.35% 이내, 사이 눌림 0.4% 이상.
  B. 고드름 예비: 쌍봉 뒤 5선 아래로 큰 음봉(몸통 ≥ 평균 1.5배) → 다음 봉이 도지/작은 몸통
     → "그 다음 봉은 하락 확률이 높다" = 정리 1순위.
  C. 머리어깨 완성: 쌍봉 뒤 반등(S파동)이 20선을 못 넘고(고가가 20선 근처, 종가는 20선 아래) 음봉.
  D. 이평 수렴 후 피뢰침: 5·20·60선이 0.3% 안에 모인 뒤 위꼬리 긴 음봉.
  E. 중방직고 + 35 꺾임: 직전 전고점 0.3% 안에서 30분봉 5선이 아래로 꺾임.
  F. 진입 근거 이탈: 종가가 30분 20선 아래로 마감.

포지션 파일 (JSON): {"instrument": "NDX", "side": "long", "entry_ndx": 26950, "opened": "2026-12-05 10:10"}
  python3 exit_watch.py --position pos.json          # 신호 판정
  python3 exit_watch.py --position pos.json --eod    # 장 마감 전 당일 청산 알림 포함
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jugajido_scan import fetch, ma_series  # noqa: E402

RATIO = 41.13  # NDX ≈ QQQ × RATIO


def body(b):
    return b["c"] - b["o"]


def evaluate(bars):
    c = [b["c"] for b in bars]
    m5, m20, m60 = ma_series(c, 5), ma_series(c, 20), ma_series(c, 60)
    i = len(bars) - 1
    avg_body = sum(abs(body(b)) for b in bars[-21:-1]) / 20
    sig = []

    # A. 쌍봉 (최근 24봉 안의 두 고점)
    win = bars[-24:]
    highs = [b["h"] for b in win]
    top1 = max(range(len(win)), key=lambda k: highs[k])
    second = None
    for k in range(len(win)):
        if abs(k - top1) >= 3 and abs(highs[k] / highs[top1] - 1) <= 0.0035:
            lo = min(b["l"] for b in win[min(k, top1):max(k, top1) + 1])
            if lo <= highs[top1] * 0.996:
                second = k
    double_top = second is not None
    if double_top:
        sig.append(("A", f"30분봉 쌍봉 (고점 ≈{highs[top1]:.2f}, NDX≈{highs[top1]*RATIO:,.0f})"))

    # B. 고드름 예비: 큰 음봉이 5선 아래로 → 다음 봉 도지/작은 몸통
    if i >= 2:
        big, nxt = bars[i - 1], bars[i]
        if (body(big) < 0 and abs(body(big)) >= 1.5 * avg_body and big["c"] < (m5[i - 1] or 0)
                and abs(body(nxt)) <= 0.35 * avg_body):
            sig.append(("B", "처마 끝 고드름 예비: 5선 아래 큰 음봉 → 도지/작은 몸통. 다음 봉 하락 확률 높음 → 정리 1순위"))

    # C. 머리어깨: 쌍봉 뒤 반등이 20선을 못 넘고 음봉
    b = bars[i]
    if double_top and m20[i] and b["h"] >= m20[i] * 0.998 and b["c"] < m20[i] and body(b) < 0:
        sig.append(("C", "머리어깨 완성: 반등이 30분 20선을 못 넘고 음봉 → 2단 하락 예상"))

    # D. 이평 수렴 후 피뢰침 음봉
    if m60[i] and max(m5[i], m20[i], m60[i]) / min(m5[i], m20[i], m60[i]) - 1 <= 0.003:
        upper = b["h"] - max(b["o"], b["c"])
        if body(b) < 0 and upper >= 1.5 * abs(body(b)):
            sig.append(("D", "5·20·60선 수렴 후 피뢰침 음봉"))

    # E. 중방직고 + 35 꺾임
    prior_high = max(x["h"] for x in bars[-60:-6])
    if m5[i] < m5[i - 1] and m5[i - 1] >= m5[i - 2] and max(x["h"] for x in bars[-4:]) >= prior_high * 0.997:
        sig.append(("E", f"중방직고(전고점 ≈{prior_high:.2f}) 도달 후 35(30분 5선) 하향 꺾임"))

    # F. 진입 근거 이탈
    if m20[i] and b["c"] < m20[i] and bars[i - 1]["c"] >= m20[i - 1]:
        sig.append(("F", "종가가 30분 20선 아래로 이탈"))

    return {"time": b["t"], "price": b["c"], "m5": m5[i], "m20": m20[i], "m60": m60[i],
            "m5_dir": "↑" if m5[i] > m5[i - 1] else "↓", "signals": sig}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--position")
    p.add_argument("--symbol", default="QQQ")
    p.add_argument("--eod", action="store_true")
    a = p.parse_args()

    pos = None
    if a.position and os.path.exists(a.position):
        with open(a.position, encoding="utf-8") as f:
            pos = json.load(f)
    if a.position and not pos:
        print("NO_POSITION")
        return

    r = evaluate(fetch(a.symbol, "30min", 120))
    ndx = r["price"] * RATIO
    print(f"[{r['time']}] QQQ {r['price']:.2f} (≈NDX {ndx:,.0f}) | 5선 {r['m5']:.2f}{r['m5_dir']} 20선 {r['m20']:.2f} 60선 {r['m60']:.2f}")
    if pos:
        diff = ndx - pos["entry_ndx"]
        if pos.get("side", "long") == "short":
            diff = -diff
        print(f"포지션: {pos.get('instrument', 'NDX')} {pos.get('side', 'long')} 진입 ≈{pos['entry_ndx']:,.0f} → 현재 {diff:+,.0f}포인트")
    for code, text in r["signals"]:
        print(f"EXIT {code}: {text}")
    if not r["signals"]:
        print("매도 신호 없음")
    if a.eod and pos:
        print("EOD: 정규장 마감 30분 전 — 당일 매매 원칙에 따라 오늘 정리하세요.")


if __name__ == "__main__":
    main()
