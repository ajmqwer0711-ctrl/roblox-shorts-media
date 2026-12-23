"""Find pictures that cannot be read to the end (cut off by a restart).  badpng.py <story folder> [last n files]"""
import sys, os, zlib, struct
def ok(p):
    b = open(p, "rb").read()
    if b[:8] != b"\x89PNG\r\n\x1a\n": return False
    i = 8; d = b""
    while i + 8 <= len(b):
        n, t = struct.unpack(">I4s", b[i:i + 8])
        if i + 12 + n > len(b): return False
        if t == b"IDAT": d += b[i + 8:i + 8 + n]
        if t == b"IEND":
            try: zlib.decompress(d); return True
            except Exception: return False
        i += 12 + n
    return False
fs = [os.path.join(r, f) for r, _, fl in os.walk(sys.argv[1] + "/renders") for f in fl if f.endswith(".png")]
fs.sort(key=os.path.getmtime); n = int(sys.argv[2]) if len(sys.argv) > 2 else len(fs)
bad = [f for f in fs[-n:] if not ok(f)]; print(len(fs), "files, checked", min(n, len(fs)), "bad:", bad)
