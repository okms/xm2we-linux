#!/usr/bin/env python3
"""Write bytes to the XM2we config EEPROM (opcode 0x07). USE WITH CARE.

Frame is the read frame plus data:
    [1]=0x07  [2]=0  [3..4]=addr BE16  [5]=len  [6..]=data  [16]=checksum

Refuses anything outside the known config region, always backs up first, and
verifies by reading back.
"""
import importlib.util, os, sys, time

CONFIG_LO, CONFIG_HI = 0x00, 0xB4          # everything above reads as erased 0xff

src = open('/home/okms/.local/bin/xm2we').read().split("def main()")[0]
m = importlib.util.module_from_spec(importlib.util.spec_from_loader('x', None))
exec(src, m.__dict__)
hx = lambda b: ' '.join(f'{x:02x}' for x in b)

def ee_write(fd, addr, data, wake_timeout=10.0):
    if not (CONFIG_LO <= addr and addr + len(data) - 1 <= CONFIG_HI):
        raise ValueError(f'refusing write outside config region '
                         f'0x{CONFIG_LO:02x}-0x{CONFIG_HI:02x}')
    if len(data) > 10:
        raise ValueError('max 10 data bytes per frame')
    payload = bytes([0x00, (addr >> 8) & 0xFF, addr & 0xFF, len(data)]) + bytes(data)
    print(f'  frame: {hx(m.frame(0x07, payload))}')
    deadline = time.time() + wake_timeout
    while True:
        r = m.query(fd, 0x07, payload, timeout=0.4, retries=1)
        if r is not None:
            return r
        if time.time() >= deadline:
            return None

if __name__ == '__main__':
    if len(sys.argv) < 3:
        sys.exit(f'usage: {sys.argv[0]} <addr-hex> <byte-hex> [byte-hex ...]')
    addr = int(sys.argv[1], 16)
    data = bytes(int(x, 16) for x in sys.argv[2:])
    fd = os.open(m.find_device(), os.O_RDWR | os.O_NONBLOCK)

    before = m.ee_read(fd, addr, len(data), wake_timeout=15)
    if before is None:
        sys.exit('cannot read target before writing - is the mouse awake? move it.')
    print(f'before : 0x{addr:02x}: {hx(before)}')
    print(f'writing: 0x{addr:02x}: {hx(data)}')
    r = ee_write(fd, addr, data)
    print(f'  reply: {hx(r) if r else "(no reply)"}')
    time.sleep(0.3)
    after = m.ee_read(fd, addr, len(data), wake_timeout=15)
    print(f'after  : 0x{addr:02x}: {hx(after) if after else "(read failed)"}')
    if after == data:
        print('VERIFIED: readback matches')
    else:
        print('MISMATCH - value not written as requested')
