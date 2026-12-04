"""Bitcoin Price Call: One Number, One Case — make.fun entry (v2).

Writes one BTC/USD forecast for 21:00 WIB (14:00 UTC) on
5 December 2026 to /output/entry.txt.

Pivot from v1 ($54,192, round 1 rank 1209/2200): BTC undercut
v1's $50,730 invalidation low and trades under the $52,884
realized price, so that level flips from support to overhead
cap. The v2 call is the exact midpoint of the second flush
low and the realized price, (50,100 + 52,884) / 2 = 51,492 —
spot checked $50,784.51 at 2026-12-04 16:40:44 UTC with the
$50,100 day low intact, so the call sits +1.39% over spot,
mid-range. $3.66B of liquidations leaves forced selling
spent, thin Saturday books pin price mid-range, and only a
break under the $50,100 flush low reopens the slide.
"""

from pathlib import Path

TEXT = (
    "$51,492 at 21:00 WIB on 5 Dec 2026 — (50,100+52,884)/2, "
    "midpoint of the second flush low and realized price, now "
    "overhead after BTC undercut $50,730. Spot $50,785; $3.66B "
    "liquidated, forced selling spent, thin Saturday books pin "
    "BTC mid-range. Under $50,100, slide reopens."
)


def main() -> None:
    # Gate self-check: UTF-8 text of 1-280 characters, not only
    # whitespace, one line, target hour named, exact midpoint,
    # invalidation level and risk line present.
    assert 1 <= len(TEXT) <= 280
    assert TEXT.strip() and "\n" not in TEXT and "\r" not in TEXT
    assert TEXT.encode("utf-8").decode("utf-8") == TEXT
    assert "21:00 WIB on 5 Dec 2026" in TEXT
    assert (50100 + 52884) // 2 == 51492 and "$51,492" in TEXT
    assert "(50,100+52,884)/2" in TEXT
    assert "Under $50,100, slide reopens." in TEXT
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
