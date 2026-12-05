import html, re, sys
raw = open(sys.argv[1], encoding="utf-8", errors="replace").read()
raw = re.sub(r"<script.*?</script>", " ", raw, flags=re.S)
raw = re.sub(r"<style.*?</style>", " ", raw, flags=re.S)
blocks = re.split(r"</?(?:p|li|td|th|div|h[1-6]|tr|section|table|ul|ol)\b[^>]*>", raw)
texts = []
for b in blocks:
    t = html.unescape(re.sub(r"<[^>]+>", "", b))
    t = re.sub(r"\s+", " ", t).strip()
    if t:
        texts.append(t)
out = open(sys.argv[2], "w", encoding="utf-8")
for i, t in enumerate(texts):
    if t.startswith("The time that the check run began") or t.startswith("The current status of the check run"):
        out.write("---\n" + "\n".join(texts[max(0, i-4):i+3]) + "\n")
out.close()
