#!/usr/bin/env python3
"""Compare raw sensor counts per stroke across CPI stages.

Deliberately formula-free: it reports the mouse's own counts, so it tests whether
the stages differ at all without trusting any decode of the stored CPI values.
Do the SAME physical stroke each time (e.g. edge to edge of the mousepad).
"""
import importlib.util, os, select, struct, sys, time

src = open('/home/okms/.local/bin/xm2we').read().split("def main()")[0]
m = importlib.util.module_from_spec(importlib.util.spec_from_loader('x', None))
exec(src, m.__dict__)

fd  = os.open(m.find_device(), os.O_RDWR | os.O_NONBLOCK)
mfd = os.open(m.find_mouse(),  os.O_RDONLY | os.O_NONBLOCK)

def stroke():
    while select.select([mfd], [], [], 0)[0]:
        try: os.read(mfd, 64)
        except OSError: break
    cx = cy = 0; started = False; idle = time.time()
    while True:
        if select.select([mfd], [], [], 0.1)[0]:
            try: d = os.read(mfd, 64)
            except OSError: continue
            if len(d) >= 5:
                dx, dy = struct.unpack_from('<hh', d, 1)
                if dx or dy:
                    cx += dx; cy += dy; started = True; idle = time.time()
        elif started and time.time() - idle > 1.5:
            return cx, cy
        elif not started and time.time() - idle > 60:
            return None

print('Do the SAME physical stroke for each stage (edge to edge of the mousepad).')
print('Change stage with the DPI button between strokes. Ctrl-C when done.\n')
results = []
try:
    while True:
        mem = m.ee_dump(fd, [(0x00, 0x2B)])
        st  = m.cur_stage(mem)
        rec = [mem[0x0C + (st - 1) * 4 + k] for k in range(4)] if st else None
        print(f'  stage {st}  record={" ".join(f"{b:02x}" for b in rec) if rec else "?"}  -> stroke now...', flush=True)
        r = stroke()
        if r is None:
            break
        mag = (r[0] ** 2 + r[1] ** 2) ** 0.5
        print(f'      counts dx={r[0]} dy={r[1]}  magnitude={mag:.0f}\n', flush=True)
        results.append((st, mag))
except KeyboardInterrupt:
    pass

if results:
    print('\nsummary (same stroke each time):')
    base = results[0][1]
    for st, mag in results:
        print(f'  stage {st}: {mag:8.0f} counts   ratio vs first = {mag / base:.2f}x')
