# tawakkul-exocortex

Araştırma ve üretim skill'i: bir kıvılcımdan (birkaç kelime) kanıt disiplinli
teslime giden 8 aşamalı hat — `K0` kuşanma · `K1` kapsam · `K2` kanıt · `K3`
sürü · `K4` konsültasyon · `K5` yazım · `K6` denetim · `K7` teslim.

Tek dosya. Zorunlu harici bağımlılık yok. Hangi model/harness/sağlayıcı olursa
olsun çalışacak şekilde yazılmıştır: araç varsa ölçer, yoksa `NOT_EXECUTED`
yazar.

---

## Bu depo ÜRETİLMİŞTİR — elle düzenlenmez

`SKILL.md` burada elle yazılmaz. Kanonik kopya özel bir çalışma deposunda
durur; buradaki dosya bir üretim betiğiyle yazılır ve hash ile sabitlenir.

| Alan | Değer |
|---|---|
| `sha256` | `b1c8a62feae34ee68fe2571cd1c32d0e7a9c29b95187808ceaf38221aabe7e4a` |
| Sürüm | `1.4.82` |
| Satır | 500 |
| Bayt | 62 369 |
| Kaynak commit | `b413844799bb` |

Kaynak commit bu depoda **yoktur** (geçmiş taşınmaz); kayıt `URETIM.json`
dosyasındadır.

## Doğrulama

```bash
python3 scripts/ayna_dogrula.py
```

Ölçülen çıktı:

```
  PASS sha256       b1c8a62feae34ee6 == b1c8a62feae34ee6
  PASS name         'tawakkul-exocortex' == 'tawakkul-exocortex'
  PASS description  477 karakter (1-1024)
  PASS satir        500 satir (<=500)

AYNA DOGRULAMA: PASS — 4/4
```

Kapı ayrım yapıyor mu: dosyaya bir satır eklendiğinde `sha256` ve `satir`
FAIL olur, çıkış kodu `1` olur (ölçüldü, pipe'sız).

## Kurulum

```bash
mkdir -p ~/.claude/skills/tawakkul-exocortex
cp SKILL.md ~/.claude/skills/tawakkul-exocortex/SKILL.md
```

Klasör adı `name` alanına eşit olmalıdır (`tawakkul-exocortex`).

## Ne yapmaz

- Kaynak uydurmaz. Doğrulanamayan atıf `DOGRULANAMADI` olarak işaretlenir.
- Ölçmediğini iddia etmez. Ölçülemeyen her şey `OLCULMEYEN` bölümüne yazılır.
- Kendi ürettiğine onay vermez. Kapanışta `DENETIM_TIPI: OZ_DENETIM` yazılır.

## Sınırlar

- **Bağımsız dış denetim yoktur.** Bu skill'in kuralları kendi içinde
  denetlenir; aynı model ailesinden gelen kontroller bağımsız sayılmaz.
- **Kanıt disiplini bir davranış sözleşmesidir**, otomatik doğrulayıcı değil.
  Betikler yardımcıdır; yoksa adımlar el ile yürütülür ve bu yazılır.
- **Bu depo bir iddia taşımaz.** İçerik, nasıl kullanılacağını tarif eder.

## Lisans

**MIT** — bkz. [`LICENSE`](LICENSE) · Copyright (c) 2026 Ali Han Kaya.
Kopyalayabilir, değiştirebilir, dağıtabilirsiniz; telif ve izin bildirimi
kopyalarda korunmalıdır. Garanti verilmez.

**Öncelik notu.** `SKILL.md` frontmatter'ındaki `license` alanı
(`Proprietary — …`) **legacy**dir: dosya üretilmiştir ve
`scripts/ayna_dogrula.py` hash'iyle sabitlenir, bu yüzden burada
düzenlenemez. Depo genelinde geçerli olan lisans `LICENSE` dosyasıdır. Alan,
kaynak lab deposunda düzeltilip ayna yeniden üretildiğinde (`ayna_yaz.py`,
yeni `sha256`) hizalanacaktır — o zamana kadar çelişki gizlenmez, adresi
burada gösterilir.
