import sys, os, select, time
sys.path.insert(0,'.')
from hidtool import set_feature, hx

DEV = '/dev/hidraw9'

def frame(opcode, payload=b''):
    b = bytearray(17)
    b[0] = 0x08
    b[1] = opcode
    b[2:2+len(payload)] = payload
    b[16] = (0x55 - sum(b[0:16])) & 0xFF
    return bytes(b)

def check(resp):
    return (sum(resp[0:16]) + resp[16]) & 0xFF == 0x55

def query(fd, opcode, payload=b'', timeout=1.5):
    while select.select([fd],[],[],0)[0]:
        try: os.read(fd, 64)
        except OSError: break
    set_feature(fd, frame(opcode, payload))
    end = time.time() + timeout
    out = []
    while time.time() < end:
        r,_,_ = select.select([fd],[],[], 0.2)
        if r:
            try: d = os.read(fd, 64)
            except OSError: continue
            out.append(d)
    return out

if __name__ == '__main__':
    fd = os.open(DEV, os.O_RDWR | os.O_NONBLOCK)
    for op in (0x03, 0x04, 0x0F):
        print(f'--- opcode 0x{op:02x} ---  tx: {hx(frame(op))}')
        for d in query(fd, op):
            ok = 'ok' if len(d) == 17 and check(d) else '??'
            print(f'    rx[{ok}]: {hx(d)}')
        print()
