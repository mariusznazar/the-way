import subprocess, sys, pathlib
p = pathlib.Path("installation/install.py"); src = p.read_bytes()
muts = {
 "none": (b"", b""),
 "ci half": (b"in CI where \"\n        \"CI runs on the merge request, and by you where it does not", b"by \"\n        \"you"),
 "local not required": (b"No full run is required on the machine where \"\n        \"the change is made. ", b"\"\n        \""),
 "report no result": (b" and report that CI gave no result in that time", b""),
 "30 minutes": (b"within 30 minutes", b"within 60 minutes"),
 "host": (b"has not ended or the host does not \"\n        \"answer", b"or has not \"\n        \"ended"),
}
for name, (a, b) in muts.items():
    nl = b"\r\n" if b"\r\n" in src else b"\n"
    a = a.replace(b"\n", nl); b = b.replace(b"\n", nl)
    assert a in src, name
    p.write_bytes(src.replace(a, b) if a else src)
    r = subprocess.run([sys.executable, "-B", "-m", "unittest", "test_install.InstallTest.test_guidance_names_no_commit_and_covers_the_product_rules"], cwd="installation", capture_output=True, text=True, encoding="utf-8")
    print(name, r.returncode, r.stderr.strip().splitlines()[-1])
p.write_bytes(src)
