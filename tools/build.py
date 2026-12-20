"""元の3D.htmlからモデルデータを読み、公開用のページを作る。元のファイルは書き換えない。
使い方: python tools/build.py <元の3D.html> <フォルダ名> <題名> [動画のURL]"""
import io, os, sys

src, slug, title = sys.argv[1:4]
video = sys.argv[4] if len(sys.argv) > 4 else ""
if video:
    video = '<div><a href="%s" target="_blank" rel="noopener">この建築の動画（YouTube）</a></div>' % video
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = os.path.join(root, slug, "index.html")
if os.path.exists(out) and os.path.samefile(src, out):
    sys.exit("元のファイルと出力先が同じです")
html = io.open(src, encoding="utf-8").read()
start = html.index("const DATA=") + len("const DATA=")
data = html[start:html.index("const W=()=>", start)].rstrip().rstrip(";")
tpl = io.open(os.path.join(root, "tools", "template.html"), encoding="utf-8").read()
os.makedirs(os.path.dirname(out), exist_ok=True)
io.open(out, "w", encoding="utf-8", newline="\n").write(tpl.replace("__TITLE__", title).replace("__VIDEO__", video).replace("__DATA__", data))
print(out, os.path.getsize(out) // 1024, "KB")
