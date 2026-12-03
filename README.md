# tawakkul-exocortex

**English summary.** A research-and-production skill: an 8-stage pipeline
(`K0`–`K7`) from a few-word spark to evidence-disciplined delivery. Single
file, no mandatory dependencies: it measures where tools exist and writes
`NOT_EXECUTED` where they don't.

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
| `sha256` | `a2533cf6fcb336b1dadc3b71367c65ca647414fe9bc7bf180a41eb2f3384498e` |
| Sürüm | `1.4.82` |
| Satır | 500 |
| Bayt | 62 315 |
| Manifest | `MANIFEST.sha256` — 6 dosya |
| Kaynak commit | `072fd498a428` — **bu depoda yok** |
| Sürüm etiketi | `v1.4.82` (bu depo) |

Kaynak commit **bu depoda yoktur**: geçmiş taşınmaz, yalnızca `URETIM.json`
içinde kayıt olarak durur ve `git cat-file` ile bu depoda çözülemez. Bu
deponun kendi sürüm çıpası `v1.4.82` etiketidir; etiket, bu tablodaki
`sha256`'yı taşıyan commit'i sabitler.

## Doğrulama

```bash
python3 scripts/ayna_dogrula.py
```

Ölçülen çıktı:

```
  PASS sha256       a2533cf6fcb336b1 == a2533cf6fcb336b1
  PASS name         'tawakkul-exocortex' == 'tawakkul-exocortex'
  PASS description  477 karakter (1-1024)
  PASS satir        500 satir (<=500)
  PASS manifest     6/6 dosya

AYNA DOGRULAMA: PASS — 5/5
```

Kapı ayrım yapıyor mu: dosyaya bir satır eklendiğinde `sha256` ve `satir`
FAIL olur, çıkış kodu `1` olur (ölçüldü, pipe'sız). Pinli bir dosya
(README, LICENSE, URETIM.json, kapı betiğinin kendisi) değiştiğinde ise
`manifest` satırı o dosyanın adıyla FAIL olur.

## Manifest

`MANIFEST.sha256` yayın kümesinin **tamamını** pinler: `LICENSE`,
`README.md`, `SKILL.md`, `URETIM.json`, `scripts/ayna_dogrula.py`,
`scripts/sir_tara.py`. Kapı kapsamı da denetler: kümeden bir dosya eksikse
ya da manifestte küme dışı bir yol varsa FAIL'dir. Yenilemek için:

```bash
shasum -a 256 LICENSE README.md SKILL.md URETIM.json \
  scripts/ayna_dogrula.py scripts/sir_tara.py > MANIFEST.sha256
shasum -a 256 -c MANIFEST.sha256   # tek başına doğrulama
```

`MANIFEST.sha256` kendini pinleyemez (kendi hash'ini içeremez); bütünlüğü
commit ve etiketle korunur, kapsamını kapı denetler.

`URETIM.json` her üretimde `uretildi` zaman damgası taşıdığı için ayna
`ayna_yaz.py` ile yeniden üretildiğinde `MANIFEST.sha256` da yenilenir;
yenilenmezse kapı `manifest` satırında FAIL verir.

## Sır ve yerel yol taraması

Yayın öncesi tarama tek komuttur:

```bash
python3 scripts/sir_tara.py            # izlenen tüm dosyalar
python3 scripts/sir_tara.py --istisna .sir_istisna   # kayıtlı istisnalarla
```

Sır desenleri (AWS, GitHub, Slack, `sk-`, özel anahtar bloğu, kimlikli DSN,
Bearer, anahtar ataması) **maskelenerek** raporlanır — tam değer hiçbir
zaman basılmaz. Ayrıca yerel mutlak yolları (`/Users/<ad>/`, `/home/<ad>/`,
`C:\Users\<ad>\`) yakalar. Çıkış kodu: `0` temiz, `1` bulgu var, `2` hata.

İstisna dosyası satır biçimi: `<yol>  <KURAL>  <gerekçe>`; istisnalar
raporlanır ama FAIL sayılmaz, eşleşmeyen istisna uyarı verir.

Bu betik **henüz kapıya bağlı değildir**: `URETIM.json` içindeki
`kaynak_yol` mutlak yolu bilinen bir bulgudur ve nasıl kapatılacağı
(göreli yol / kayıtlı istisna) kararı beklemektedir. Karar verilmeden kapıya
bağlanırsa `ayna_dogrula.py` kırmızıya düşer.

## Kurulum

```bash
mkdir -p ~/.claude/skills/tawakkul-exocortex
cp SKILL.md LICENSE ~/.claude/skills/tawakkul-exocortex/
```

Klasör adı `name` alanına eşit olmalıdır (`tawakkul-exocortex`).

`LICENSE` dosyasını da kopyalayın: MIT'in tek şartı telif ve izin
bildiriminin kopyalarda korunmasıdır. Yalnız `SKILL.md` kopyalanırsa kopya
lisanssız kalır ve bildirim düşer.

## Kullanım

Skill'i çağırmak için özel bir komut yok; birkaç kelimelik bir kıvılcım
yeter. Çağıran örnek cümleler:

```
"<konu> araştır"             → K1..K7 tam hat
"<metni> doğrula"            → K2 + K6 (rapor)
"<konu> hakkında kitapçık"   → K1..K7, kitapçık iskeleti
"kaynak bul" / "makale yaz"  → kapsam ve çıktı türü ikinci mesajda netleşir
"devam"                      → son devir dosyasından kaldığı yerden
```

Eşanlamlılar İngilizce de çalışır: `research`, `fact-check`, `deep research`.

**Çıktı nereye yazılır.** Çalışma kökü senin verdiğin dizindir; yoksa
kurulur ve dosyalar oraya düşer. Yollar nispidir — mutlak yol ve `..`
kullanılmaz:

```
kapsam.md  durum.json  kaynaklar.md  iddialar.json
taslak/    teslim/     SURUM.md      DERSLER.md   KARARLAR.md
```

Nihai kopyalar `teslim/` altındadır; manifestteki `DOSYA:` alanı hep orayı
gösterir.

**Karşılaşacağın davranış.**

- **İlk cevap** tek cümle + tek onaydır: “Sunu anladim: … Baslayayim mi?
  1) evet 2) hayir”. Onaydan önce iş başlamaz.
- **Soru bütçesi 3'tür.** Oturum başında ilan edilir: en fazla 3 bilgi
  sorusu. Onay/silme soruları bu sayının dışındadır. Bütçe bitince ajan
  veri kaybetmeyen varsayılanı seçer ve soruyu teslimin `ACIK_SORU` alanına
  yazar; sormak için işi durdurmaz.
- **Tek mesajda tek soru**, seçenekler `1) … 2) … 3) …` biçiminde.
- **Her mesaj üç satırla başlar** (ilk cevap ve kaçış cevabı hariç):
  `Simdi:` ne yapılıyor · `Senden:` tek istek (yoksa “şu an yok”) ·
  `Sonra:` ne gelecek.
- **Kaçış kelimeleri** — `bilmiyorum` · `dur` · `mola` · `cok geldi`:
  ajan tek satır “kaldigin yer: <X>” yazar ve durur; devir dosyası
  yazılmaz.

## Örnek: kıvılcım → teslim

Girdi tek satırdır:

```
"vakif geleneğinin modern sivil topluma etkisini araştır"
```

İlk cevap tek cümle + tek onaydır (§0.7):

```
Sunu anladim: vakif geleneğinin modern sivil topluma etkisini kanitli
kaynaklarla arastiracaksin. Baslayayim mi? 1) evet 2) hayir (duzeltmeyi yaz)
```

Onaydan sonra hat `K0`→`K7` koşar ve çalışma kökü şu dosyaları bırakır:

```
kapsam.md  durum.json  kaynaklar.md  iddialar.json
taslak/    teslim/     SURUM.md      DERSLER.md
```

Teslim serbest metin değil, manifesttir (§8.1). Aşağıdaki blok bir
**iskelet**tir: değerler koşuya aittir, burada ölçüm iddiası yoktur.

```
ESER: <teslim/rapor.md> · CIKTI_TURU: <rapor|kitapcik|makale>
MOD: A · BAGIMSIZLIK: YOK (ayni model)
DOSYA: teslim/rapor.md · <bayt> · <sha256>
KAYNAK: kaynaklar.md · <sha256> / ZINCIR: K0→K7 (tekrarlanabilir)
OLCUM: <komut> → <ham cikti> · exit <n>
OLCULMEYEN: <kalem · P2 · neden> (yoksa "kalem yok" + gerekce)
SORU_BUTCESI: ilan=3 · kullanilan=1 · kalan=2 · butce disi=0
ACIK_SORU: <yok|su> · DENETIM_TIPI: OZ_DENETIM · terminal: KOSULLU
INJECTION_ATTEMPT=0
Bitti: <ne yapildi>. Kalan: <yok|su>.
```

Durum etiketleri sabittir ve gizlenmez: `DOGRULANAMADI` (kaynak
doğrulanamadı) · `NOT_EXECUTED` (araç yok; adım atlanmadı, etiketlendi) ·
`OLCULMEYEN` (ölçülemedi) · terminal `KOSULLU` / `ENGEL_VAR` /
`TAMAMLANDI`. Onay kaydı yoksa `TAMAMLANDI` yazılmaz.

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

**Lisans alanları üretilmiştir, elle düzenlenmez.** Lisans etiketi iki yerde
durur: `SKILL.md` frontmatter'ındaki `license` ve `URETIM.json` içindeki
`license`. İkisi de `MIT`'dir; `URETIM.json`'daki alan `ayna_yaz.py`
tarafından frontmatter'dan **kopyalanır**, ayrı bir kaynak değildir. Bu iki
alan tarihsel olarak `Proprietary — …` (legacy) değerini taşıyordu; kaynak
lab deposunda düzeltildi (commit `072fd498a428`) ve ayna yeniden üretildi,
çelişki kalmadı.

Alanlar yine de **bağlayıcı değildir**: elle düzenlenirse `SKILL.md` hash
kapısını kırar, `URETIM.json` ise üretim kaydıyla (`ayna_sha256`) tutarsız
düşer. Depo genelinde geçerli olan lisans `LICENSE` dosyasıdır; alanlardan
biri bir gün yine saparsa **`LICENSE` esastır**.
