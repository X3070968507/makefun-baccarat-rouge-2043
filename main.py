import os

ENTRY = (
    "Inspired-by Baccarat Rouge 540 (not the original), 50 g at about 18%: from a "
    "perfumery supplier get perfumer's alcohol, distilled water, saffron accord, "
    "jasmine absolute, amberwood accord, ambroxan, fir balsam absolute, cedarwood "
    "oil, ethyl maltol and oakmoss accord. Weigh 40 g alcohol, 9 g concentrate and "
    "1 g water. Concentrate: ambroxan 2.7 g, amberwood 1.8 g, ethyl maltol 1.2 g, "
    "jasmine 0.9 g, fir balsam 0.7 g, cedarwood 0.7 g, saffron 0.6 g, oakmoss 0.4 g. "
    "Dissolve ambroxan and ethyl maltol in gently warmed alcohol first, then stir in "
    "amberwood, oakmoss, fir, cedar and jasmine; add saffron last, top up with the "
    "remaining alcohol, then drip in the water. Seal in dark glass, macerate 4 weeks "
    "cool and dark, shaking daily in week one; filter and rest 48 hours. Wear 1-2 "
    "sprays on pulse points after a patch test; avoid eyes, broken skin and flame. "
    "Store upright away from heat and light, labelled with the date."
)
MIN_CHARS, MAX_CHARS = 1, 1000


def main():
    count = len(ENTRY)
    assert MIN_CHARS <= count <= MAX_CHARS, f"char gate failed: {count}"
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)
    print(count)


if __name__ == "__main__":
    main()
# gate check: 921 of max 1000 characters, validated before writing
