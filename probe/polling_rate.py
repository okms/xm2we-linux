#!/usr/bin/env python3
"""Measure the actual USB polling rate from HID report timing.

Move the mouse continuously; the modal gap between reports is the polling interval.
1000 Hz -> 1 ms, 500 -> 2 ms, 250 -> 4 ms, 125 -> 8 ms.
"""
import importlib.util, os, select, statistics, struct, sys, time

src = open('/home/okms/.local/bin/xm2we').read().split("def main()")[0]
m = importlib.util.module_from_spec(importlib.util.spec_from_loader('x', None))
exec(src, m.__dict__)

mfd = os.open(m.find_mouse(), os.O_RDONLY | os.O_NONBLOCK)
print('Move the mouse CONTINUOUSLY for ~5 seconds...')
stamps = []
t0 = time.time()
while time.time() - t0 < 8 and len(stamps) < 3000:
    if select.select([mfd], [], [], 0.2)[0]:
        try: d = os.read(mfd, 64)
        except OSError: continue
        if len(d) >= 5:
            dx, dy = struct.unpack_from('<hh', d, 1)
            if dx or dy:
                stamps.append(time.perf_counter())

if len(stamps) < 50:
    sys.exit(f'only {len(stamps)} reports - move the mouse continuously and retry')

gaps = [(b - a) * 1000 for a, b in zip(stamps, stamps[1:])]
gaps = [g for g in gaps if g < 30]                    # drop pauses in movement
gaps.sort()
med = statistics.median(gaps)
rate = 1000.0 / med if med else 0
nearest = min((125, 250, 500, 1000), key=lambda r: abs(r - rate))
print(f'reports: {len(stamps)}   median gap: {med:.2f} ms   -> {rate:.0f} Hz')
print(f'nearest standard rate: {nearest} Hz')
