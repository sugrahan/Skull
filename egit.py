#!/usr/bin/env python3
"""Qwen3.5-4B üzerine SuraScript LoRA eğitimi (Kaggle, GPU T4).
    python egit.py --deneme   -> 10 adımlık kısa test (önce bunu çalıştır)
    python egit.py            -> asıl eğitim + sınav + kayıt
Depo ana klasöründe, veri_hazirla.py'den sonra çalıştır."""
import os, sys, json
os.environ["CUDA_VISIBLE_DEVICES"] = "0"   # tek T4 yeterli

from unsloth import FastLanguageModel
from datasets import load_dataset
from trl import SFTTrainer, SFTConfig
from sura_check import komutu_bul, denetle, hub

MODEL = "unsloth/Qwen3.5-4B"
CIKTI = "/kaggle/working" if os.path.isdir("/kaggle/working") else "."
DENEME = "--deneme" in sys.argv

model, tokenizer = FastLanguageModel.from_pretrained(
    model_name=MODEL, max_seq_length=2048,
    load_in_4bit=False, load_in_16bit=True, full_finetuning=False)
tok = getattr(tokenizer, "tokenizer", tokenizer)   # yalnız metin

model = FastLanguageModel.get_peft_model(
    model, r=16, lora_alpha=16, lora_dropout=0, bias="none",
    target_modules=["q_proj", "k_proj", "v_proj", "o_proj",
                    "gate_proj", "up_proj", "down_proj"],
    use_gradient_checkpointing="unsloth", random_state=3407, max_seq_length=2048)

def metne_cevir(k):
    mesaj = [{"role": "user", "content": k["soru"]},
             {"role": "assistant", "content": k["cevap"]}]
    return {"text": tok.apply_chat_template(mesaj, tokenize=False, enable_thinking=False)}

veri = load_dataset("json", data_files="egitim.jsonl", split="train").map(metne_cevir)

ayar = dict(max_seq_length=2048, dataset_text_field="text",
            per_device_train_batch_size=2, gradient_accumulation_steps=4,
            learning_rate=2e-4, warmup_steps=20, logging_steps=10,
            optim="adamw_8bit", seed=3407, report_to="none",
            output_dir=f"{CIKTI}/kayit", save_steps=100, save_total_limit=2)
if DENEME:
    ayar.update(max_steps=10, logging_steps=1)
else:
    ayar.update(num_train_epochs=3)

SFTTrainer(model=model, tokenizer=tok, train_dataset=veri, args=SFTConfig(**ayar)).train()

# ---- Sınav ----
FastLanguageModel.for_inference(model)

def sor(soru):
    g = tok.apply_chat_template([{"role": "user", "content": soru}], add_generation_prompt=True,
                                enable_thinking=False, return_tensors="pt", return_dict=True).to("cuda")
    c = model.generate(**g, max_new_tokens=80, do_sample=False)
    return tok.decode(c[0][g["input_ids"].shape[1]:], skip_special_tokens=True)

sorular = [json.loads(s) for s in open("sinav.jsonl", encoding="utf-8")]
if DENEME:
    sorular = sorular[:3]
dogru = 0
for k in sorular:
    cevap = sor(k["soru"])
    satir = next((x.strip().strip("`") for x in cevap.splitlines() if x.strip().startswith(("`.", "."))), "")
    ok = False
    if satir and not denetle(satir)[0]:
        ad, _ = hub.parse_command_line(satir)
        fn = komutu_bul(satir, ad)
        ok = any(fn is komutu_bul(a, a) for a in k["kabul"])
    dogru += ok
    if not ok:
        print("YANLIŞ:", k["soru"], "->", cevap[:100].replace("\n", " "))
print(f"\nSINAV PUANI: {dogru}/{len(sorular)}")

# ---- Kayıt ----
model.save_pretrained(f"{CIKTI}/sura_lora")
tokenizer.save_pretrained(f"{CIKTI}/sura_lora")
print("LoRA kaydedildi:", f"{CIKTI}/sura_lora")
if not DENEME:
    try:
        model.save_pretrained_gguf(f"{CIKTI}/sura_gguf", tokenizer, quantization_method="q4_k_m")
        print("GGUF kaydedildi:", f"{CIKTI}/sura_gguf")
    except Exception as e:
        print("GGUF çevirme başarısız (LoRA kaydı duruyor):", e)
