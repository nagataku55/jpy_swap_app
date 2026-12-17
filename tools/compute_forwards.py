"""Compute forward swap rates for the ForwardRate tab and write them into data.json.

Uses the curve bootstrap and forward_swap_rate() from nagataku55/jpy-swap-bdh
(curves.py / qlutils.py / forward_history._resolve_period), with the same
defaults as forward_history.refresh_missing (TKB / ACT365F / MF / STD / TONAR, spot T+2, payment lag 2).

Usage: python tools/compute_forwards.py <path-to-jpy-swap-bdh> [data.json]
"""
import json
import sys
from pathlib import Path

BDH = Path(sys.argv[1]).resolve()
DATA = Path(sys.argv[2] if len(sys.argv) > 2 else Path(__file__).resolve().parent.parent / "data.json")
sys.path.insert(0, str(BDH))

from curves import build_curve, forward_swap_rate  # noqa: E402
from forward_history import _resolve_period  # noqa: E402

# Forwards to show: (start tenor, forward tenor). Add more here later.
SPECS = [(f"{s}Y", "1Y") for s in range(1, 12)] + [(f"{s}Y", "2Y") for s in range(1, 11)]

CONV = dict(calendar_name="TKB", day_count_code="ACT365F", convention_code="MF",
            eom_code="STD", overnight_index_code="TONAR", payment_lag_days=2)


def iso(d: str) -> str:
    return d.strip().replace("/", "-")


def forwards(valuation_iso: str, instruments: list) -> list:
    curve_id = build_curve(valuation_date_iso=valuation_iso, instruments=instruments,
                           settlement_days=2, **CONV)
    out = []
    for start, fwd in SPECS:
        s, e = _resolve_period(valuation_iso, start, fwd, CONV["calendar_name"],
                               CONV["convention_code"], CONV["eom_code"], 2)
        out.append(forward_swap_rate(curve_id, s, e, fwd, **CONV) * 100)
    return out


def main():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    rt = [{"tenor": t, "rate": r / 100} for t, r, _ in data["rows"]]
    cl = [{"tenor": t, "rate": c / 100} for t, _, c in data["rows"]]
    f_rt = forwards(iso(data["today"]), rt)
    # close curve is valued on the close date
    f_cl = forwards(iso(data.get("close_date") or data["today"]), cl)
    data["forwards"] = [[s + f, round(a, 6), round(b, 6)] for (s, f), a, b in zip(SPECS, f_rt, f_cl)]
    data["forwards_method"] = "QuantLib OIS bootstrap (jpy-swap-bdh curves.forward_swap_rate)"
    text = json.dumps(data, ensure_ascii=False, indent=1)
    import re
    text = re.sub(r'\[\n\s+("[^"]+"),\n\s+([\d.\-e]+),\n\s+([\d.\-e]+)\n\s+\]', r'[\1, \2, \3]', text)
    DATA.write_text(text + "\n", encoding="utf-8")
    for row in data["forwards"]:
        print(*row)


if __name__ == "__main__":
    main()
