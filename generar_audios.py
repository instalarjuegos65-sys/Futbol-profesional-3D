"""Genera los audios de los narradores con ElevenLabs.
Uso:
  pip install requests
  export ELEVEN_API_KEY="tu_key"     # Windows: set ELEVEN_API_KEY=tu_key
  export VOICE_ID="id_de_la_voz"     # elige una voz en elevenlabs.io
  python generar_audios.py
Crea los .mp3 dentro de la carpeta narr/. El juego los usa solos;
si falta alguno, usa la voz del teléfono.
"""
import json, os, sys, requests
KEY, VOICE = os.environ.get("ELEVEN_API_KEY"), os.environ.get("VOICE_ID")
if not KEY or not VOICE: sys.exit("Falta ELEVEN_API_KEY o VOICE_ID")
d = json.load(open("narr/frases.json", encoding="utf8"))
jobs = []
for cat, frases in d["frases"].items():
    for i, f in enumerate(frases):
        if "{t}" in f:
            for ab, nombre in d["equipos"].items():
                jobs.append((f"{cat}_{ab}_{i}", f.replace("{t}", nombre)))
        else:
            jobs.append((f"{cat}_{i}", f))
print(len(jobs), "audios")
for key, texto in jobs:
    out = f"narr/{key}.mp3"
    if os.path.exists(out): continue
    r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}",
        headers={"xi-api-key": KEY},
        json={"text": texto, "model_id": "eleven_multilingual_v2"}, timeout=60)
    if r.ok: open(out, "wb").write(r.content); print("ok", key)
    else: print("error", key, r.status_code, r.text[:120])
