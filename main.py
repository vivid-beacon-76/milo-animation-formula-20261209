from os import makedirs

PARTS = [
    "MILO THE ORANGE CAT AND THE RAIN LANTERN - SCENE-LOCKED FORMULA. ",
    "LOCK: Milo = orange tabby, white chest, green eyes, red scarf, 3 heads tall; ",
    "seed 4471 in every shot, description pasted verbatim. ",
    "Rain = steady drizzle. Lantern = paper, amber 2700K, hum 220Hz. ",
    "TEMPLATE: 'Scene [n]: [beat]. Milo [action], [place], [light], [camera]. ",
    "Sound: [rain/music/voice].' ",
    "SCENES: 1) Rainy street: Milo shelters under an awning, neon reflections, ",
    "slow dolly-in, rain + distant thunder. ",
    "2) Alley: Milo follows the glow, low angle, hum rises. ",
    "3) Lantern shop: Milo lifts the paper lantern, close-up, hum + soft chime. ",
    "4) The glow: Milo carries it home, wide shot, rain fades, warm light fills the frame. ",
    "WORKFLOW: 1) Character sheet, Midjourney --ar 16:9 --style raw --seed 4471. ",
    "2) Keyframes per scene with the LOCK block. ",
    "3) Runway Gen-4, 24fps, locked camera. ",
    "4) Sound: rain loop -18dB, hum 220Hz, music-box theme 72bpm. ",
    "5) DaVinci grade: teal shadows, amber highlights, grain 12%.",
]

ENTRY = "".join(PARTS)

EXPECTED = (
    "MILO THE ORANGE CAT AND THE RAIN LANTERN - SCENE-LOCKED FORMULA. "
    "LOCK: Milo = orange tabby, white chest, green eyes, red scarf, 3 heads tall; "
    "seed 4471 in every shot, description pasted verbatim. "
    "Rain = steady drizzle. Lantern = paper, amber 2700K, hum 220Hz. "
    "TEMPLATE: 'Scene [n]: [beat]. Milo [action], [place], [light], [camera]. "
    "Sound: [rain/music/voice].' "
    "SCENES: 1) Rainy street: Milo shelters under an awning, neon reflections, "
    "slow dolly-in, rain + distant thunder. "
    "2) Alley: Milo follows the glow, low angle, hum rises. "
    "3) Lantern shop: Milo lifts the paper lantern, close-up, hum + soft chime. "
    "4) The glow: Milo carries it home, wide shot, rain fades, warm light fills the frame. "
    "WORKFLOW: 1) Character sheet, Midjourney --ar 16:9 --style raw --seed 4471. "
    "2) Keyframes per scene with the LOCK block. "
    "3) Runway Gen-4, 24fps, locked camera. "
    "4) Sound: rain loop -18dB, hum 220Hz, music-box theme 72bpm. "
    "5) DaVinci grade: teal shadows, amber highlights, grain 12%."
)

OUT = "/output/entry.txt"


def main():
    assert ENTRY == EXPECTED, "entry text drifted from the approved formula"
    assert 1 <= len(ENTRY) <= 1000, "entry must be 1-1000 characters"
    try:
        makedirs("/output", exist_ok=True)
        with open(OUT, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
        with open(OUT, encoding="utf-8") as handle:
            assert handle.read() == ENTRY, "written file differs from ENTRY"
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
