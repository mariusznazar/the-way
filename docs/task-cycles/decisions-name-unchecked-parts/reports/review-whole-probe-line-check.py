p="elements/common/foundation_check.py"
b=open(p,"rb").read()
a=b"        self.held.setdefault(token, []).append((path, number))"
assert b.count(a)==1
open(p,"wb").write(b.replace(a,a+b"\n        return"))
