#!/usr/bin/env python3
"""ayna_dogrula.py — bu depo URETILMIS bir aynadir; elle duzenlenmemis mi?

Kontroller:
  1. SKILL.md sha256 == URETIM.json:ayna_sha256
  2. frontmatter `name` == klasor adi (agentskills.io spec)
  3. `description` 1-1024 karakter
  4. SKILL.md <= 500 satir (spec onerisi)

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


def sha(yol: Path) -> str:
    h = hashlib.sha256()
    with yol.open("rb") as f:
        for parca in iter(lambda: f.read(1 << 20), b""):
            h.update(parca)
    return h.hexdigest()


def alan(metin: str, ad: str) -> str:
    m = re.search(rf"^{ad}:\s*(.*)$", metin, re.M)
    return m.group(1).strip().strip('"') if m else ""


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

    satirlar = [
        ("sha256", gercek == beklenen,
         f"{gercek[:16]} == {beklenen[:16]}"),
        ("name", alan(metin, "name") == KOK.name,
         f"{alan(metin, 'name')!r} == {KOK.name!r}"),
        ("description", 1 <= len(alan(metin, "description")) <= 1024,
         f"{len(alan(metin, 'description'))} karakter (1-1024)"),
        ("satir", satir_sayi <= 500,
         f"{satir_sayi} satir (<=500)"),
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
