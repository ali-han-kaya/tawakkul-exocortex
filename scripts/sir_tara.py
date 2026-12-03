#!/usr/bin/env python3
"""sir_tara.py — yayin oncesi sir ve yerel-yol taramasi.

Ne tarar: git varsa izlenen tum dosyalar (`git ls-files`), yoksa yayin
kumesi. `.git/` ve okunamayan (ikili) dosyalar atlanir.

Ne bulur:
  SIR_*        canli kimlik bilgisi desenleri (AWS, GitHub, Slack, sk-,
               ozel anahtar blogu, kimlikli DSN, Bearer, anahtar atamasi)
  YEREL_YOL    mutlak ev dizini yolu (/Users/<ad>/, /home/<ad>/, C:\\Users\\<ad>\\)

Sir degerleri MASKELENIR: tam kimlik bilgisi hicbir zaman basilmez.

Kullanim:
    python3 scripts/sir_tara.py
    python3 scripts/sir_tara.py --istisna .sir_istisna
    python3 scripts/sir_tara.py --kok <dizin>

Istisna dosyasi (istege bagli; yoksa hicbir bulgu bastirilmaz):
    # yorum
    <yol>  <KURAL>  <gerekce>
Ornek satir:
    URETIM.json  YEREL_YOL  uretilmis kayit; kaynak yol alani bilerek tutuluyor

Cikis: 0 = temiz (ya da hepsi kayitli istisna) · 1 = bulgu var · 2 = hata
Bagimsizlik: yalniz python3 standart kitapligi.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent

YAYIN_KUMESI = (
    "LICENSE",
    "README.md",
    "SKILL.md",
    "URETIM.json",
    "scripts/ayna_dogrula.py",
    "scripts/sir_tara.py",
)

KURALLAR: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("AWS_ANAHTAR", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("GITHUB_TOKEN", re.compile(r"gh[pousr]_[A-Za-z0-9]{36,}")),
    ("SLACK_TOKEN", re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}")),
    ("API_ANAHTAR", re.compile(r"\bsk-[A-Za-z0-9_\-]{20,}")),
    ("OZEL_ANAHTAR", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("DSN_KIMLIKLI",
     re.compile(r"(?:postgres(?:ql)?|mysql|mongodb(?:\+srv)?|redis)://[^/\s:@]+:[^/\s@]+@")),
    ("BEARER", re.compile(r"[Bb]earer\s+[A-Za-z0-9_\-.]{20,}")),
    ("SIR_ATAMA",
     re.compile(r"(?i)\b(?:password|passwd|api[_-]?key|secret|token)\b\s*[:=]\s*['\"][^'\"]{8,}['\"]")),
    ("YEREL_YOL",
     re.compile(r"(?:/Users|/home)/[A-Za-z0-9._-]+(?:/[^\s\"'`)]*)?"
                r"|[A-Za-z]:\\\\Users\\\\[^\s\"']*")),
)

SIR_KURALLARI = {ad for ad, _ in KURALLAR if ad != "YEREL_YOL"}


def maskeli(eslesme: str) -> str:
    """Sir degeri gostermeden kimlik cikar: ilk 4 + uzunluk."""
    if len(eslesme) <= 8:
        return f"{'*' * len(eslesme)} ({len(eslesme)} krkt)"
    return f"{eslesme[:4]}… ({len(eslesme)} krkt)"


def taranacaklar(kok: Path) -> list[str]:
    try:
        r = subprocess.run(["git", "-C", str(kok), "ls-files"],
                           capture_output=True, text=True, check=False)
        if r.returncode == 0 and r.stdout.strip():
            return [s for s in r.stdout.splitlines() if s and not s.startswith(".git/")]
    except FileNotFoundError:
        pass
    return [s for s in YAYIN_KUMESI if (kok / s).is_file()]


def istisna_oku(yol: Path | None) -> dict[tuple[str, str], str]:
    if yol is None or not yol.is_file():
        return {}
    kayit: dict[tuple[str, str], str] = {}
    for no, satir in enumerate(yol.read_text(encoding="utf-8").splitlines(), 1):
        satir = satir.strip()
        if not satir or satir.startswith("#"):
            continue
        parca = satir.split(None, 2)
        if len(parca) < 3:
            print(f"  UYARI istisna satir {no} bicimsiz (yol KURAL gerekce): {satir[:60]!r}")
            continue
        kayit[(parca[0], parca[1].upper())] = parca[2]
    return kayit


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--kok", default=str(KOK))
    ap.add_argument("--istisna", default=None,
                    help="istisna dosyasi (yol KURAL gerekce satirlari)")
    a = ap.parse_args()

    kok = Path(a.kok).resolve()
    if not kok.is_dir():
        print(f"HATA kok dizin yok: {kok}", file=sys.stderr)
        return 2

    istisnalar = istisna_oku(Path(a.istisna).resolve() if a.istisna else None)
    dosyalar = taranacaklar(kok)
    bulgular: list[tuple[str, int, str, str]] = []
    atlanan = 0
    for ad in dosyalar:
        yol = kok / ad
        if not yol.is_file():
            continue
        try:
            metin = yol.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            atlanan += 1
            continue
        for no, satir in enumerate(metin.splitlines(), 1):
            for kural, desen in KURALLAR:
                m = desen.search(satir)
                if not m:
                    continue
                ham = m.group(0)
                goster = maskeli(ham) if kural in SIR_KURALLARI else ham
                bulgular.append((ad, no, kural, goster))

    print(f"SIR/YOL TARAMASI — {len(dosyalar)} dosya · {len(KURALLAR)} kural"
          + (f" · {atlanan} ikili atlandi" if atlanan else ""))

    acik = 0
    for ad, no, kural, goster in bulgular:
        gerekce = istisnalar.get((ad, kural))
        if gerekce is not None:
            print(f"  ISTISNA {ad}:{no}  {kural}  {goster}  ({gerekce})")
            continue
        acik += 1
        print(f"  BULGU   {ad}:{no}  {kural}  {goster}")

    for (ad, kural), gerekce in istisnalar.items():
        if not any(b[0] == ad and b[2] == kural for b in bulgular):
            print(f"  UYARI   istisna artik eslesmiyor: {ad} {kural} ({gerekce})")

    print(f"\nSIR TARAMASI: {'PASS — temiz' if acik == 0 else f'FAIL — {acik} bulgu'}"
          f" · {len(bulgular) - acik} istisna")
    return 0 if acik == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
