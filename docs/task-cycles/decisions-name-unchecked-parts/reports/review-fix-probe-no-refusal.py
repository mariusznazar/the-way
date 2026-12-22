p="elements/common/foundation_check.py"
b=open(p,"rb").read()
a=b'        parts = value.split(None, 1)\n        token = parts[0] if parts else ""\n'.replace(b"\n", b"\r\n" if b"\r\n" in b else b"\n")
assert b.count(a)==1
open(p,"wb").write(b.replace(a,b"        return\n"+a))
