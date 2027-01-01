#!/usr/bin/env python3
"""El kitabı ve temiz örneklerden eğitim.jsonl ve sinav.jsonl üretir.
Depo ana klasöründe çalıştır:  python veri_hazirla.py
Her kod satırı sura_check ile denetlenir; hatalı olan veriye girmez."""
import glob, json, random, re
from sura_check import denetle, komutu_bul, hub

random.seed(7)
KITAP = "SURASCRIPT_EL_KITABI.md"
SATIR = re.compile(r"^- `([^`]+)`: (.*?)\. Örnek: `([^`]+)`(.*)$")

komutlar = []
for s in open(KITAP, encoding="utf-8"):
    m = SATIR.match(s.rstrip("\n"))
    if m and not m.group(4).lstrip().startswith("("):   # notlu (denenememiş) olanlar alınmaz
        yazim, aciklama, ornek, _ = m.groups()
        komutlar.append((yazim.split("/")[0].split("[")[0], yazim, aciklama, ornek))

veri = []
def ekle(soru, cevap):
    veri.append({"soru": soru, "cevap": cevap})

def temiz(kod):
    sorun, sayi = denetle(kod)
    return sayi > 0 and not [x for x in sorun if "etiket" not in x[2]]

for ad, yazim, aciklama, ornek in komutlar:
    ekle(f"SuraScript ile bunu nasıl yaparım: {aciklama}?", f"`{ornek}`\nYazım: `{yazim}`")
    ekle(f"`{ad}` komutu ne işe yarar?", f"{aciklama}.\nYazım: `{yazim}`\nÖrnek: `{ornek}`")
    ekle(f"`{ad}` komutunun yazımı nasıl?", f"`{yazim}`\nÖrnek: `{ornek}`")
    # Hata bulma örnekleri: bozuk hali denetleyicide gerçekten hata vermeli
    parca = ad.split(".")
    son = parca[-1]
    if len(son) > 3:
        bozuk = ornek.replace(ad, ".".join(parca[:-1] + [son[:-1]]), 1)
        if komutu_bul(bozuk, bozuk.split("/")[0].split(" ")[0]) is None:
            ekle(f"Bu SuraScript satırında hata ne: `{bozuk}`", f"Komut adı yanlış yazılmış. Doğrusu:\n`{ornek}`")
    if ornek.count("/") >= 2 and '"' not in ornek:
        bas, *arg = ornek.split("/")
        bozuk = bas + "/" + ",".join(arg)
        if denetle(bozuk)[0]:
            ekle(f"Bu satır neden çalışmıyor: `{bozuk}`", f"`/` biçiminde virgül parametre ayırmaz. Doğrusu:\n`{ornek}`")

# Depodaki hazır betikler: yalnız hiç sorunu olmayanlar
for yol in sorted(glob.glob("examples/*.ss")):
    kod = open(yol, encoding="utf-8").read().strip()
    if temiz(kod) and len(kod) < 5000:
        konu = yol.split("/")[-1][:-3].replace("_", " ")
        ekle(f"SuraScript ile '{konu}' örneği yaz.", f"```\n{kod}\n```")

# Eski soru-cevap dosyaları: yalnız temiz kayıtlar
for yol in sorted(glob.glob("surascript_ai_training/**/*.jsonl", recursive=True)):
    for s in open(yol, encoding="utf-8"):
        if not s.strip():
            continue
        k = json.loads(s)
        soru = k.get("instruction") or k.get("soru")
        cevap = k.get("response") or k.get("output") or k.get("cevap")
        if isinstance(soru, str) and isinstance(cevap, str) and (temiz(cevap) or yol.endswith("kisilik.jsonl")):
            ek = k.get("input")
            ekle(soru + (f"\n{ek}" if ek else ""), cevap)

random.shuffle(veri)
with open("egitim.jsonl", "w", encoding="utf-8") as f:
    f.writelines(json.dumps(v, ensure_ascii=False) + "\n" for v in veri)

# Sınav: eğitimde olmayan soru biçimiyle 50 soru
sinav = []
for ad, yazim, aciklama, ornek in random.sample(komutlar, min(50, len(komutlar))):
    kabul = [a for a, _, ac, _ in komutlar if ac == aciklama]
    sinav.append({"soru": f"Tek satır SuraScript yaz. İstediğim şey: {aciklama}.", "kabul": kabul})
with open("sinav.jsonl", "w", encoding="utf-8") as f:
    f.writelines(json.dumps(v, ensure_ascii=False) + "\n" for v in sinav)

print(f"{len(komutlar)} komuttan {len(veri)} eğitim örneği, {len(sinav)} sınav sorusu")
