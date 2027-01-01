#!/usr/bin/env python3
"""SuraScript denetleyicisi: kodu ÇALIŞTIRMADAN ve ONARMADAN kontrol eder.

Kullanım (depo ana klasöründe):
    python sura_check.py dosya.ss [dosya2.ss ...]
    python sura_check.py egitim.jsonl
    python sura_check.py --eksik SURASCRIPT_EL_KITABI.md   (kitapta olmayan komut var mı)

Gerekli: pip install pygame

Baktığı şeyler: komut adı gerçekten var mı, parametre sayısı uyuyor mu,
GOTO / CALL ile gidilen etiket tanımlı mı.
Bakmadığı şeyler: parametrelerin değerleri ve oyunun doğru davranıp davranmadığı.
"""
import inspect
import json
import os
import re
import sys

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
os.environ.setdefault("PYGAME_HIDE_SUPPORT_PROMPT", "1")
sys.path.insert(0, os.getcwd())
from surascript.engine.commands import commands_hub as hub  # noqa: E402


def komutu_bul(ifade, ad):
    """commands.py içindeki execute() ile aynı arama, ama hiçbir şey çalıştırmaz."""
    reg, alias = hub.registry, hub.legacy_aliases
    if ad in reg:
        return reg[ad]
    alt = ad.replace("_", ".")
    if alt in reg:
        return reg[alt]
    for k in reg:
        if "_" in k and k.replace("_", ".") == ad:
            return reg[k]
    for aday in (ad.lstrip(".").upper(), ifade.upper().strip()):
        if aday in alias:
            return reg.get(alias[aday])
        if aday in reg:
            return reg[aday]
    if ad.startswith(".gameplay.add."):
        return lambda context, *a: None
    return None


def denetle(kod):
    """(satır no, satır, sorun) listesi ve bakılan komut sayısını döndürür."""
    sorunlar, etiketler, atlamalar, sayi = [], set(), [], 0
    for no, ham in enumerate(kod.splitlines(), 1):
        s = ham.strip()
        if not s or s.startswith(("//", "#")):
            continue
        m = re.match(r"^(?:LABEL\s+|\.label[/ ]|:(?!:))\s*:?(\S+)", s, re.I)
        if m:
            etiketler.add(m.group(1))
            continue
        m = re.search(r"(?:\bGOTO\s+|\bCALL\s+|^\.goto[/ ]|^\.call[/ ])\s*:?(\S+)", s, re.I)
        if m:
            atlamalar.append((no, s, m.group(1)))
            continue
        if s.upper() == "RETURN" or s.lower() == ".return":
            continue
        if s.startswith("."):
            ad, args = hub.parse_command_line(s)
        elif re.match(r"^[A-Za-z0-9_]+:[A-Za-z0-9_]+(\s|$)", s):
            ad, args = s.split()[0].upper(), None
        else:
            continue
        sayi += 1
        fn = komutu_bul(s, ad)
        if fn is None:
            sorunlar.append((no, s, "böyle bir komut yok"))
        elif args is not None:
            try:
                inspect.signature(fn).bind({}, *args)
            except TypeError:
                ek = ""
                if "/" in s and any("," in a for a in args):
                    ek = " ('/' sonrası virgül ayırmaz, '/' kullan)"
                if "/" in s and re.search(r"/(assets|sounds|models|textures|images|maps|saves|data)/", s):
                    ek = ' (dosya yolunu tırnak içine al: "assets/a.png")'
                sorunlar.append((no, s, "parametre sayısı uymuyor" + ek))
            except ValueError:
                pass
    for no, s, hedef in atlamalar:
        if hedef not in etiketler:
            sorunlar.append((no, s, f"'{hedef}' etiketi tanımlı değil"))
    return sorunlar, sayi


def eksikler(kitap):
    """Kayıtlı olup el kitabında geçmeyen komutlar."""
    with open(kitap, encoding="utf-8") as f:
        metin = f.read()
    gecen = set(re.findall(r"`([^`/ \[]+)", metin))
    return sorted(ad for ad in hub.registry if ad not in gecen)


KOD_ALANLARI = ("response", "completion", "output", "düzgün_kod", "dogru_kod", "code", "kod")


def parcalar(yol):
    """.ss için tek parça; .jsonl için her satırdaki kod."""
    with open(yol, encoding="utf-8") as f:
        metin = f.read()
    if not yol.endswith(".jsonl"):
        yield yol, metin
        return
    for i, satir in enumerate(metin.splitlines(), 1):
        if not satir.strip():
            continue
        kayit = json.loads(satir)
        for alan in KOD_ALANLARI:
            if isinstance(kayit.get(alan), str):
                on = kayit.get("prompt", "") if alan == "completion" else ""
                yield f"{yol}:{i}", on + kayit[alan]


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--eksik":
        yok = eksikler(sys.argv[2])
        print("\n".join(yok))
        print(f"\n{len(hub.registry)} kayıtlı komut adı, kitapta eksik: {len(yok)}")
        sys.exit(1 if yok else 0)
    toplam = hatali = 0
    for dosya in sys.argv[1:]:
        for ad, kod in parcalar(dosya):
            sorunlar, sayi = denetle(kod)
            toplam += sayi
            hatali += len(sorunlar)
            for no, s, neden in sorunlar:
                print(f"{ad} satır {no}: {s}  ->  {neden}")
    print(f"\n{toplam} komut bakıldı, {hatali} sorun bulundu.")
    sys.exit(1 if hatali else 0)
