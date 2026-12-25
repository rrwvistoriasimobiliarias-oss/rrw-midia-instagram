#!/usr/bin/env python3
"""Renderiza artes SVG armazenadas no GitHub sem precisar enviar JPG manualmente."""
import io
from pathlib import Path
import cairosvg
from PIL import Image, ImageDraw

FONTES = Path("instagram/fontes")
DESTINO = Path("instagram/publicacoes")
LOGO = Path("assets/rrw-logo.png")
W, H = 1080, 1350

def main():
    for src in sorted(FONTES.glob("*.svg")):
        raw = src.read_text(encoding="utf-8")
        if any(token in raw.lower().replace("http://www.w3.org/2000/svg", "") for token in ("http://", "https://", "file://", "<image")):
            raise ValueError(f"SVG deve conter apenas vetores/texto sem referências externas: {src}")
        png = cairosvg.svg2png(bytestring=raw.encode("utf-8"), output_width=W, output_height=H)
        im = Image.open(io.BytesIO(png)).convert("RGB")
        if LOGO.exists():
            logo = Image.open(LOGO).convert("RGBA")
            logo.thumbnail((295, 100), Image.Resampling.LANCZOS)
            bg_w, bg_h = logo.width + 42, logo.height + 30
            x, y = (W - bg_w)//2, H - bg_h - 42
            draw = ImageDraw.Draw(im)
            draw.rounded_rectangle((x, y, x+bg_w, y+bg_h), radius=18, fill=(255,255,255))
            im.paste(logo, (x+21, y+15), logo)
        out = DESTINO / src.stem / "01-arte.jpg"
        out.parent.mkdir(parents=True, exist_ok=True)
        im.save(out, "JPEG", quality=92, subsampling=0, optimize=True)
        print(f"Arte pronta: {out}, {out.stat().st_size} bytes")
if __name__ == "__main__":
    main()
