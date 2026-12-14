import os

ENTRY = (
    "LOCK Milo: fox-kit,3-head,amber #E86A00 fur,cream muzzle/belly,"
    "teal #0E7C7B scarf+satchel,navy shorts,amber eyes,left-ear nick. "
    "1)REF: front/side/back/3-4+6 expressions(joy/sad/angry/surprised/sleepy/scared)"
    "+walk/point/sit,flat light,white bg;crop face/hands/outfit refs. "
    "2)SHOT:'[Milo anchor verbatim]+[action/pose]+[place/props]+[camera:lens/move/framing]"
    "+[light/time]+2D cel,soft shadow --neg morph,extra fingers,wardrobe change,text,blur'. "
    "3)CONTINUITY: same seed,ref-strength .75,LoRA/IP-Adapter if avail;lock palette/wardrobe/props/bg;"
    "start shot from prev last frame;match-cut on action,6f dissolve only for time skip. "
    "4)SOUND: one voice ref(bright child,slight rasp,150wpm),clone all lines,<=12 words/3s,"
    "lip-sync visemes,room tone -30dB,music duck -12dB under dialogue,SFX on contact frame. "
    "5)QC: gen720p,fix hands/eyes/flicker(deflicker,inpaint),upscale2x,interpolate12->24fps,"
    "export H.264 1080p24 16Mbps AAC. FIX drift=raise ref/seed-lock;flicker=lower motion;bad lips=shorten/re-time."
)


def main():
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(tmp, 0o644)
    os.replace(tmp, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
