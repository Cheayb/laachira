from PIL import Image, ImageDraw
S = 1024
k = S / 512
im = Image.new("RGB", (S, S), "#1f7a6b")
d = ImageDraw.Draw(im)
r = lambda *a: [v * k for v in a]
d.rounded_rectangle(r(130, 100, 370, 400), radius=28 * k, fill="#ffffff")
d.rounded_rectangle(r(130, 100, 370, 160), radius=28 * k, fill="#16302b")
d.rectangle(r(130, 130, 370, 160), fill="#16302b")
for y in (215, 270, 325):
    d.rounded_rectangle(r(165, y, 335, y + 14), radius=7 * k, fill="#bcd9d3")
d.ellipse(r(308, 330, 428, 450), fill="#f2b84b", outline="#ffffff", width=int(10 * k))
d.ellipse(r(332, 354, 404, 426), outline="#b57a12", width=int(8 * k))
im.save("assets/icon-only.png")
