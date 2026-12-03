#!/usr/bin/env python3
"""ayna_dogrula.py — bu depo URETILMIS bir aynadir; elle duzenlenmemis mi?

Kontroller:
  1. SKILL.md sha256 == URETIM.json:ayna_sha256
  2. frontmatter `name` == klasor adi (agentskills.io spec)
  3. `description` 1-1024 karakter
  4. SKILL.md <= 500 satir (spec onerisi)
  5. MANIFEST.sha256 yayin kumesinin TAMAMINI kapsar ve hash'ler tutar
     (LICENSE, README.md, SKILL.md, URETIM.json, scripts/ayna_dogrula.py,
     scripts/sir_tara.py)

Cikis: 0 = gecti · 1 = uyusmazlik
Bagimsizlik: yalniz python3 standart kitapligi.
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
SKILL = KOK / "SKILL.md"
URETIM = KOK / "URETIM.json"
MANIFEST = KOK / "MANIFEST.sha256"

# Yayin kumesi: manifestte tam olarak bunlar bulunmali, fazlasi da eksigi de
# FAIL'dir (fail-closed). Yeni dosya eklenirse buraya da eklenir.
YAYIN_KUMESI = (
    "LICENSE",
    "README.md",
    "SKILL.md",
    "URETIM.json",
    "scripts/ayna_dogrula.py",
    "scripts/sir_tara.py",
)


def sha(yol: Path) -> str:
    h = hashlib.sha256()
    with yol.open("rb") as f:
        for parca in iter(lambda: f.read(1 << 20), b""):
            h.update(parca)
    return h.hexdigest()


def alan(metin: str, ad: str) -> str:
    m = re.search(rf"^{ad}:\s*(.*)$", metin, re.M)
    return m.group(1).strip().strip('"') if m else ""


def manifest_oku(yol: Path) -> tuple[dict[str, str], list[str]]:
    """`shasum -a 256` bicimi: '<64 hex>  <nispi yol>'."""
    kayit: dict[str, str] = {}
    sorunlar: list[str] = []
    for no, satir in enumerate(yol.read_text(encoding="utf-8").splitlines(), 1):
        satir = satir.strip()
        if not satir:
            continue
        parca = satir.split(None, 1)
        if len(parca) != 2 or len(parca[0]) != 64:
            sorunlar.append(f"satir {no} bicimsiz: {satir[:40]!r}")
            continue
        ozet, ad = parca[0].lower(), parca[1].strip()
        if ad.startswith("*"):
            ad = ad[1:]
        if ad in kayit:
            sorunlar.append(f"yinelenen yol: {ad}")
            continue
        kayit[ad] = ozet
    return kayit, sorunlar


def manifest_kontrol() -> tuple[bool, str]:
    if not MANIFEST.is_file():
        return False, "MANIFEST.sha256 yok"
    kayit, hatalar = manifest_oku(MANIFEST)
    hatalar += [f"kapsam eksik: {p}" for p in YAYIN_KUMESI if p not in kayit]
    hatalar += [f"kapsam disi yol: {p}" for p in kayit if p not in YAYIN_KUMESI]
    uyan = 0
    for ad in YAYIN_KUMESI:
        if ad not in kayit:
            continue
        yol = KOK / ad
        if not yol.is_file():
            hatalar.append(f"dosya yok: {ad}")
            continue
        gercek = sha(yol)
        if gercek != kayit[ad]:
            hatalar.append(f"uyusmazlik: {ad} {gercek[:16]} != {kayit[ad][:16]}")
            continue
        uyan += 1
    for h in hatalar:
        print(f"  FAIL manifest     {h}")
    if hatalar:
        return False, f"{uyan}/{len(YAYIN_KUMESI)} dosya · {len(hatalar)} sorun"
    return True, f"{uyan}/{len(YAYIN_KUMESI)} dosya"


def main() -> int:
    if not SKILL.is_file():
        print(f"FAIL SKILL.md yok: {SKILL}")
        return 1
    if not URETIM.is_file():
        print(f"FAIL URETIM.json yok: {URETIM}")
        return 1

    kayit = json.loads(URETIM.read_text(encoding="utf-8"))
    metin = SKILL.read_text(encoding="utf-8")
    gercek = sha(SKILL)
    beklenen = kayit.get("ayna_sha256", "")

    # `wc -l` ile ayni sayim: satir sonu sayisi (dosya "\n" ile bitiyorsa +0)
    satir_sayi = metin.count("\n") + (0 if metin.endswith("\n") else 1)

    manifest_ok, manifest_ayrinti = manifest_kontrol()

    satirlar = [
        ("sha256", gercek == beklenen,
         f"{gercek[:16]} == {beklenen[:16]}"),
        ("name", alan(metin, "name") == KOK.name,
         f"{alan(metin, 'name')!r} == {KOK.name!r}"),
        ("description", 1 <= len(alan(metin, "description")) <= 1024,
         f"{len(alan(metin, 'description'))} karakter (1-1024)"),
        ("satir", satir_sayi <= 500,
         f"{satir_sayi} satir (<=500)"),
        ("manifest", manifest_ok, manifest_ayrinti),
    ]

    kirik = 0
    for ad, ok, ayrinti in satirlar:
        print(f"  {'PASS' if ok else 'FAIL'} {ad:12} {ayrinti}")
        kirik += 0 if ok else 1

    if gercek != beklenen:
        print("\n  AYNA ELLE DEGISTIRILMIS. Bu depo uretilmistir.")
        print("  Duzeltme: kaynak depoda SKILL.md'yi degistir, ayna_yaz.py kos.")

    print(f"\nAYNA DOGRULAMA: {'PASS' if kirik == 0 else 'FAIL'} "
          f"— {len(satirlar) - kirik}/{len(satirlar)}")
    return 0 if kirik == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
