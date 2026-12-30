#!/usr/bin/env python3
"""Change the stock X5 auto-sleep threshold from ~30s to ~5m.

This deliberately does not replace the stock sleep call or inject a hook.
It patches the literal 0x1770 used by each stock X5 sleep routine to 0xEA60
(20 * 0x1770), preserving the stock button and wake handling paths.
"""
import argparse
import hashlib
from pathlib import Path

from patch_x5 import X5_BASE, X5_CONFIGS

PAYLOAD_LEN = 0xE1000
TRAILER_LEN = 40
STOCK_THRESHOLD = b"\x70\x17\x00\x00"
SLEEP5_THRESHOLD = b"\x60\xea\x00\x00"


def patch_one(buf: bytearray, cfg: dict) -> int:
    off, size = cfg["file_off"], cfg["size"]
    img = bytearray(buf[off:off + size])
    sleep_rel = cfg["sleep_target"] - X5_BASE
    hits = []
    start = 0
    while True:
        pos = img.find(STOCK_THRESHOLD, start)
        if pos < 0:
            break
        # Literal pools used by the sleep routine are after its entry and close
        # to it. Select the nearest matching literal after sleep_target.
        if pos >= sleep_rel:
            hits.append(pos)
        start = pos + 1
    assert hits, f"{cfg['name']}: stock sleep threshold literal not found"
    literal_off = min(hits, key=lambda p: p - sleep_rel)
    img[literal_off:literal_off + 4] = SLEEP5_THRESHOLD
    buf[off:off + size] = img
    return literal_off


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stock", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()

    original = args.stock.read_bytes()
    assert len(original) == PAYLOAD_LEN + TRAILER_LEN
    assert hashlib.md5(original[:PAYLOAD_LEN]).digest() == original[PAYLOAD_LEN:PAYLOAD_LEN + 16]

    buf = bytearray(original)
    for cfg in X5_CONFIGS:
        rel = patch_one(buf, cfg)
        print(f"{cfg['name']}: threshold literal at X5 offset 0x{rel:04x} -> 0xea60")

    new_md5 = hashlib.md5(buf[:PAYLOAD_LEN]).digest()
    buf[PAYLOAD_LEN:PAYLOAD_LEN + 16] = new_md5
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_bytes(buf)
    print(f"written: {args.out}")
    print(f"md5: {new_md5.hex()}")


if __name__ == "__main__":
    main()
