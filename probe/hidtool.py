#!/usr/bin/env python3
"""Minimal hidraw feature-report tool (no external deps)."""
import fcntl, sys, os

_IOC_WRITE, _IOC_READ = 1, 2
def _IOC(d, t, nr, size): return (d << 30) | (size << 16) | (ord(t) << 8) | nr
def HIDIOCGFEATURE(n): return _IOC(_IOC_WRITE | _IOC_READ, 'H', 0x07, n)
def HIDIOCSFEATURE(n): return _IOC(_IOC_WRITE | _IOC_READ, 'H', 0x06, n)

def get_feature(fd, rid, size):
    buf = bytearray(size); buf[0] = rid
    n = fcntl.ioctl(fd, HIDIOCGFEATURE(size), buf, True)
    return bytes(buf[:n if n > 0 else size])

def set_feature(fd, data):
    buf = bytearray(data)
    return fcntl.ioctl(fd, HIDIOCSFEATURE(len(buf)), buf, True)

def hx(b): return ' '.join(f'{x:02x}' for x in b)

if __name__ == '__main__':
    dev = sys.argv[1]
    fd = os.open(dev, os.O_RDWR)
    for rid, size in ((0x06, 8), (0x08, 17)):
        try:
            print(f'GET_FEATURE id=0x{rid:02x} len={size}: {hx(get_feature(fd, rid, size))}')
        except OSError as e:
            print(f'GET_FEATURE id=0x{rid:02x} len={size}: ERROR {e}')
