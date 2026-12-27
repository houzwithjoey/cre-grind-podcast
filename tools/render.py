"""Render a two-host podcast script to MP3.

Script format: one turn per paragraph, prefixed "MAYA:" or "DEV:".
Lines starting with "#" are ignored (section notes). "[MUSIC]" inserts a 2s pause.
Usage: python3 render.py script.txt out.mp3
Per-line audio is cached in ./cache/<script-stem>/ so an interrupted render resumes.
"""
import sys, os, re, hashlib, subprocess
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

HERE = os.path.dirname(os.path.abspath(__file__))
# The CRE Grind: MAYA/DEV. CRE Deal Makers: NORA (lead narrator) / THEO (co-host), a bit faster.
VOICES = {"MAYA": ("af_heart", 1.05), "DEV": ("am_michael", 1.03),
          "NORA": ("af_bella", 1.12), "THEO": ("am_fenrir", 1.10)}
SR = 24000

# Spoken forms for terms the TTS would mangle.
PRON = {
    r"\bB-REIT\b": "bee-reet",  # Blackstone's non-traded REIT; must run before the general REIT rule
    r"\bCMBS\b": "C M B S", r"\bCRE\b": "C R E", r"\b467-m\b": "four sixty-seven M", r"\b485-x\b": "four eighty-five X", r"\bGIC\b": "G I C", r"\bTPG\b": "T P G", r"\bMSD\b": "M S D", r"\bBDT\b": "B D T", r"\bBNY\b": "B N Y", r"\bPAC\b": "pack", r"\bSoMA\b": "Soma", r"\bWrey\b": "Ray", r"CetraRuddy": "Cetra Ruddy", r"Fudosan": "Foo-doh-sahn",  r"\bMTA\b": "M T A", r"\bKKR\b": "K K R", r"\bPIMCO\b": "pim co", r"\bQTS\b": "Q T S", r"L'Oréal": "Lor-ee-al", r"\bCBRE\b": "C B R E", r"\bKBRA\b": "K B R A", r"\bHUD\b": "H U D", r"\bREITs?\b": lambda m: "reets" if m.group(0).endswith("s") else "reet",
    r"\bDSCR\b": "D S C R", r"\bLTV\b": "L T V", r"\bLTC\b": "L T C", r"\bNOI\b": "N O I", r"\bIRR\b": "I R R",
    r"\bSOFR\b": "sofer", r"\bCLOs?\b": lambda m: "C L Os" if m.group(0).endswith("s") else "C L O",
    r"\bGSEs?\b": lambda m: "G S Es" if m.group(0).endswith("s") else "G S E", r"\bFed\b": "Fed",
    r"\bbps\b": "basis points", r"\bbp\b": "basis points", r"\bMSA\b": "M S A", r"\bRevPAR\b": "rev par",
    r"\bADR\b": "A D R", r"\bTI\b": "T I", r"\bNNN\b": "triple net", r"\bLP\b": "L P", r"\bGP\b": "G P",
    r"\bQ([1-4])\b": r"Q \1", r"\bvs\.?": "versus", r"\be\.g\.": "for example", r"\bi\.e\.": "that is",
    r"\bWALT\b": "walt", r"\bFFO\b": "F F O", r"\bAFFO\b": "A F F O", r"\bNAV\b": "N A V",
    r"\bA-note\b": "A note", r"\bB-note\b": "B note", r"\bIO\b": "interest only", r"\bSASB\b": "sass-bee",
    r"\bCAM\b": "cam", r"\bJLL\b": "J L L", r"\bCVS\b": "C V S", r"\bH-E-B\b": "H E B", r"\bAldi\b": "Al-dee", r"\bLidl\b": "Lee-dle",
    r"\bKimco\b": "Kim-co", r"\bInserra\b": "In-sair-ah", r"\bWeitzman\b": "Wites-man", r"\bWafra\b": "Wah-fra", r"\bGLA\b": "G L A", r"\bQSR\b": "Q S R",
    r"Swiatycki": "Shvee-ah-tits-kee", r"Portzamparc": "Portz-ahm-park", r"Snohetta": "Snow-het-ah", r"\bEngoron\b": "Eng-oh-ron",
    r"\bUCC\b": "U C C", r"\bSitus\b": "Sigh-tus", r"\bJVP\b": "J V P", r"\bJDS\b": "J D S", r"\bABC\b": "A B C",
    r"\bMacklowe\b": "Mack-low", r"\bInnovo\b": "In-no-vo", r"\bIntell\b": "In-tell",
 r"\bLNR\b": "L N R", r"\bCREFC\b": "Cref-see", r"\bJACX\b": "Jacks", r"\bSoHo\b": "Soho", r"\bKeyBank\b": "Key Bank",
    r"\bParsippany\b": "Par-sip-uh-nee", r"\bSpeyer\b": "Spy-er", r"\bRudin\b": "Roo-din", r"\bArgentic\b": "Ar-jen-tick", r"\bREO\b": "R E O",
    r"\bNareit\b": "Nair-eet", r"\bPrologis\b": "Pro-low-jis", r"\bAffinius\b": "Af-fin-ee-us", r"\bVeris\b": "Vair-iss", r"\bMack Cali\b": "Mack Callie",
    r"\bAvalonBay\b": "Avalon Bay", r"\bEBITDA\b": "E B I T D A", r"\bGAAP\b": "gap", r"\bBXP\b": "B X P", r"\bAI\b": "A I", r"\bEquinix\b": "Eck-win-icks",
    r"\bDCF\b": "D C F", r"\bABS\b": "A B S", r"\bPUE\b": "P U E", r"\bGPUs?\b": lambda m: "G P Us" if m.group(0).endswith("s") else "G P U", r"\bAWS\b": "A W S", r"\bPJM\b": "P J M", r"\bERCOT\b": "Er-cot", r"\bBXDC\b": "B X D C", r"\bARD\b": "A R D", r"\bMW\b": "megawatts", r"\bkW\b": "kilowatts", r"\bGW\b": "gigawatts", r"\bMWh\b": "megawatt hours", r"\bIT\b": "I T", r"\bOpenAI\b": "Open A I", r"\bOM\b": "O M", r"\bNCF\b": "N C F", r"\bSF\b": "square feet", r"\bpsf\b": "per square foot", r"\bYoY\b": "year over year", r"\bGFP\b": "G F P", r"\bDWS\b": "D W S", r"\bHRR\b": "H R R", r"\bAMI\b": "A M I", r"\bPILOTs?\b": lambda m: "pilots" if m.group(0).endswith("s") else "pilot", r"\bMSMX\b": "Midtown South rezoning", r"\bARA\b": "appraisal reduction amount",
    r"\bGPs\b": "G P's", r"\bLPs\b": "L P's", r"\bJVs?\b": lambda m: "J V's" if m.group(0).endswith("s") else "J V", r"\bPERE\b": "P E R E", r"\bSL Green\b": "S L Green",
}

_LEX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pronunciations.json")
if not os.path.exists(_LEX):  # render.py is copied to the TTS folder; fall back to the repo copy
    _LEX = "/home/claude/cre-grind-podcast/tools/pronunciations.json"
if os.path.exists(_LEX):
    import json
    for _w, _v in json.load(open(_LEX, encoding="utf-8"))["words"].items():
        PRON[r"\b" + re.escape(_w) + r"\b"] = _v["say"]

def speakable(t):
    for pat, rep in PRON.items():
        t = re.sub(pat, rep, t)
    t = re.sub(r"(\d)%", r"\1 percent", t)
    t = re.sub(r"\$(\d[\d,.]*)\s*(billion|million|trillion)", r"\1 \2 dollars", t)
    t = t.replace("—", ", ").replace("–", " to ")
    return t

def parse(path):
    turns, cur = [], None
    for raw in open(path, encoding="utf-8"):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line == "[MUSIC]":
            turns.append(("PAUSE", 2.0)); cur = None; continue
        m = re.match(r"^(" + "|".join(VOICES) + r"):\s*(.*)$", line)
        if m:
            cur = [m.group(1), m.group(2)]; turns.append(cur)
        elif cur:
            cur[1] += " " + line
    return turns

def chunks(text, n=380):
    # Kokoro handles ~500 chars well; split long turns at sentence boundaries.
    sents = re.split(r"(?<=[.!?])\s+", text)
    out, buf = [], ""
    for s in sents:
        if len(buf) + len(s) > n and buf:
            out.append(buf); buf = s
        else:
            buf = (buf + " " + s).strip()
    if buf: out.append(buf)
    return out

def main(script, out):
    k = Kokoro(os.path.join(HERE, "kokoro-v1.0.onnx"), os.path.join(HERE, "voices-v1.0.bin"))
    cache = os.path.join(HERE, "cache", os.path.splitext(os.path.basename(script))[0]); os.makedirs(cache, exist_ok=True)
    turns = parse(script); pieces = []; prev = None
    for i, t in enumerate(turns):
        if t[0] == "PAUSE":
            pieces.append(np.zeros(int(SR * t[1]), dtype=np.float32)); continue
        who, text = t
        voice, speed = VOICES[who]
        if prev is not None:
            gap = 0.45 if prev != who else 0.3
            pieces.append(np.zeros(int(SR * gap), dtype=np.float32))
        for c in chunks(speakable(text)):
            h = hashlib.md5(f"{voice}{speed}{c}".encode()).hexdigest()[:16]
            f = os.path.join(cache, h + ".npy")
            if os.path.exists(f):
                a = np.load(f)
            else:
                a, _ = k.create(c, voice=voice, speed=speed, lang="en-us"); np.save(f, a.astype(np.float32))
            pieces.append(a); pieces.append(np.zeros(int(SR * 0.12), dtype=np.float32))
        prev = who
        print(f"{i+1}/{len(turns)}", flush=True)
    audio = np.concatenate(pieces)
    wav = out.replace(".mp3", ".wav"); sf.write(wav, audio, SR)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
                    "-ac", "1", "-b:a", "96k", out], check=True)
    os.remove(wav)
    print(f"DONE {out} {len(audio)/SR/60:.1f} min")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
