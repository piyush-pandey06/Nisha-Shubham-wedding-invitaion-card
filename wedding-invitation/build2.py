import base64, sys
S = sys.argv[1]
html = open(f"{S}/template2.html", encoding="utf-8").read()
b64 = lambda p, m: f"data:{m};base64," + base64.b64encode(open(p, "rb").read()).decode()
for i in range(1, 12):
    html = html.replace(f'"__P{i}__"', '"' + b64(f"{S}/assets/p{i}.jpg", "image/jpeg") + '"')
html = html.replace("__GROOM__", b64(f"{S}/assets/groom.jpg","image/jpeg")).replace("__BRIDE__", b64(f"{S}/assets/bride.jpg","image/jpeg"))
html = html.replace("__AUDIO__", b64(f"{S}/assets/song.mp3", "audio/mpeg"))
html = html.replace("__FILM__", b64(f"{S}/assets/film.mp4","video/mp4")).replace("__FPOSTER__", b64(f"{S}/assets/film_poster.jpg","image/jpeg"))
assert "__FILM__" not in html and "__GROOM__" not in html and "__P" not in html and "__AUDIO__" not in html
open(f"{S}/invite.html", "w", encoding="utf-8").write(html)
print(len(html) / 1e6, "MB")
