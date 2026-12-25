#!/usr/bin/env python3
"""RRW: importa mídias de URLs HTTPS aprovadas para o GitHub/Cloudflare Pages.

Crie um JSON em instagram/entrada/*.json. Este script apenas hospeda os arquivos:
nunca publica no Instagram automaticamente.
"""
import io
import json
import re
import sys
import urllib.request
from pathlib import Path
from urllib.parse import urlparse
from PIL import Image, ImageOps

ROOT = Path("instagram")
INPUTS = ROOT / "entrada"
OUTPUTS = ROOT / "publicacoes"
MAX_BYTES = 25 * 1024 * 1024
MAX_TOTAL = 150 * 1024 * 1024
NAMES = re.compile(r"^[a-z0-9][a-z0-9-]{0,70}$")

def fetch(url):
    parsed = urlparse(url)
    if parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password:
        raise ValueError("Somente URLs HTTPS públicas são aceitas")
    req = urllib.request.Request(url, headers={"User-Agent":"RRW-Midia-Importador/1.0"})
    with urllib.request.urlopen(req, timeout=45) as res:
        actual = urlparse(res.url)
        if actual.scheme != "https":
            raise ValueError("Redirecionamento para endereço não HTTPS")
        data = res.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("Arquivo excede 25 MB")
    return data

def main():
    OUTPUTS.mkdir(parents=True, exist_ok=True)
    total = 0
    found = 0
    for manifest in sorted(INPUTS.glob("*.json")):
        spec = json.loads(manifest.read_text(encoding="utf-8"))
        slug = spec["slug"]
        if not NAMES.fullmatch(slug):
            raise ValueError("Identificador de publicação inválido: " + slug)
        assets = spec["assets"]
        if not isinstance(assets, list) or not (1 <= len(assets) <= 10):
            raise ValueError("São necessárias de 1 a 10 mídias")
        folder = OUTPUTS / slug
        folder.mkdir(parents=True, exist_ok=True)
        for idx, item in enumerate(assets, start=1):
            name = item["name"]
            if not NAMES.fullmatch(name):
                raise ValueError("Nome de mídia inválido: " + name)
            kind = item.get("type", "image")
            target = folder / (name + (".mp4" if kind == "video" else ".jpg"))
            if target.exists() and target.stat().st_size > 0:
                print("Já hospedado, preservado:", target)
                continue
            raw = fetch(item["url"])
            total += len(raw)
            if total > MAX_TOTAL:
                raise ValueError("Importação excede limite total de 150 MB")
            if kind == "image":
                with Image.open(io.BytesIO(raw)) as original:
                    original.verify()
                with Image.open(io.BytesIO(raw)) as original:
                    im = ImageOps.exif_transpose(original).convert("RGB")
                    im = ImageOps.pad(im, (1080, 1350), method=Image.Resampling.LANCZOS, color="#091b31")
                    im.save(target, "JPEG", quality=91, optimize=True, subsampling=0)
            elif kind == "video":
                if not (len(raw) > 100 and raw[4:8] == b"ftyp"):
                    raise ValueError("O vídeo recebido não parece ser MP4 válido")
                target.write_bytes(raw)
            else:
                raise ValueError("Tipo inválido: " + kind)
            found += 1
            print("Importado:", target, target.stat().st_size, "bytes")
    print(f"Concluído: {found} novos arquivos; {total} bytes baixados.")
if __name__ == "__main__":
    main()
