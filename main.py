import os

TEXT = """LOCK verbatim; vary {slots}.
FACE Mira Vale,34: long oval,high cheekbones,narrow chin; wide-set almond hazel eyes,1 eye-width apart; straight brows; straight nose,small bump; thin upper/full lower lip; left-cheek mole; freckles,pores,olive skin; black centre-part,low hairline.
STYLE+LIGHT: matte gouache,dry-brush grain,ink contours; ONLY #14555A,#D99A2B,#F2E6CF,#A6402E; soft 3200K amber key upper-left 45deg,teal rim right,low contrast; no photo/gloss.
TEMPLATE [FACE]+[STYLE+LIGHT]+{SCENE=rainy tram}+{POSE=standing,gaze camera}+{WARDROBE=ochre coat}+{CAMERA=waist-up 50mm}; same seed+face ref. Negative: other woman,moved mole,new colours.
MIRA x3: 1 rainy tram/ochre coat/waist-up 2 night market/brick scarf/close-up 3 desert/teal jacket/full-length: same face/palette/key.
REUSE: swap FACE for any character; keep rest.
CHECK reject if any NO: mole/eyes/brows/nose/lips/hairline/age same? Key upper-left+teal rim? 4 hexes only,matte grain? 5 fingers,sound eyes? Drift: restore LOCK,reroll.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT))
