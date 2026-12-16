import ast, subprocess, sys
def strip(src):
    t = ast.parse(src)
    for n in ast.walk(t):
        if isinstance(n, (ast.Module, ast.FunctionDef, ast.ClassDef, ast.AsyncFunctionDef)):
            b = n.body
            if b and isinstance(b[0], ast.Expr) and isinstance(b[0].value, ast.Constant) and isinstance(b[0].value.value, str):
                n.body = b[1:]
    return ast.dump(t)
files = subprocess.run(["git","diff","--name-only","58f27efd","--","*.py"],capture_output=True,text=True).stdout.split()
for f in files:
    old = subprocess.run(["git","show","58f27efd:"+f],capture_output=True).stdout.decode("utf-8")
    print(f, strip(old) == strip(open(f,encoding="utf-8").read()))
