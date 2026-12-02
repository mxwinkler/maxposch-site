"""Shrink the raster map images inside a PDF; leave everything else untouched.

For every RGB image: cap its displayed resolution at CAP ppi (Lanczos resample), reduce it
to a 256-colour palette without dithering, and store it losslessly (Flate, PNG predictors).
Text, fonts, vector graphics, links and metadata are not rewritten. Prints the colour
error introduced per image (mean absolute difference per channel, 0-255 scale, measured
against the resampled RGB image).

usage: pdf_shrink_maps.py IN.pdf OUT.pdf CAP_PPI
"""
import io, struct, subprocess, sys
import pikepdf
from pikepdf import Name, Dictionary, Array, String
from PIL import Image, ImageChops, ImageStat

src, dst, cap = sys.argv[1], sys.argv[2], float(sys.argv[3])

ppi = {}
for line in subprocess.run(["pdfimages", "-list", src], capture_output=True, text=True).stdout.splitlines()[2:]:
    f = line.split()
    ppi[int(f[10])] = min(float(f[12]), float(f[13]))

def png_idat(im):
    buf = io.BytesIO()
    im.save(buf, format="PNG", optimize=True, compress_level=9, bits=8)
    data, out, pos = buf.getvalue(), b"", 8
    while pos < len(data):
        (n,), kind = struct.unpack(">I", data[pos:pos + 4]), data[pos + 4:pos + 8]
        if kind == b"IHDR":
            assert data[pos + 16] == 8 and data[pos + 17] == 3, "expected 8-bit palette PNG"
        if kind == b"IDAT":
            out += data[pos + 8:pos + 8 + n]
        pos += 12 + n
    return out

pdf = pikepdf.open(src)
worst = 0.0
for obj in pdf.objects:
    if not isinstance(obj, pikepdf.Stream) or obj.get("/Subtype") != Name.Image:
        continue
    num = obj.objgen[0]
    res = ppi.get(num)
    if res is None or "/SMask" in obj or "/Mask" in obj:
        print("skipped object", num); continue
    before = len(obj.read_raw_bytes())
    im = pikepdf.PdfImage(obj).as_pil_image().convert("RGB")
    w, h = im.size
    if res > cap * 1.05:
        im = im.resize((round(w * cap / res), round(h * cap / res)), Image.LANCZOS)
    nw, nh = im.size
    pal = im.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    err = sum(ImageStat.Stat(ImageChops.difference(im, pal.convert("RGB"))).mean) / 3
    worst = max(worst, err)
    table = bytes(pal.getpalette()[:768])
    obj.write(png_idat(pal), filter=Name.FlateDecode,
              decode_parms=Dictionary(Predictor=15, Colors=1, BitsPerComponent=8, Columns=nw))
    obj.Width, obj.Height, obj.BitsPerComponent = nw, nh, 8
    obj.ColorSpace = Array([Name.Indexed, Name.DeviceRGB, 255, String(table)])
    after = len(obj.read_raw_bytes())
    print(f"object {num}: {w}x{h} @ {res:.0f} ppi -> {nw}x{nh}; {before//1000}K -> {after//1000}K; colour error {err:.2f}/255")
pdf.save(dst, linearize=True, object_stream_mode=pikepdf.ObjectStreamMode.preserve)
print(f"worst mean colour error: {worst:.2f}/255")
