from os import makedirs

ENTRY = (
    "MILO FORMULA: orange tabby cat, green eyes, red scarf, same in every scene. "
    "Rainy street first, then the lantern shop, then the glow. "
    "Keep the rain sound and the lantern hum the same all the way through. "
    "Prompt each scene with the same cat description, same seed, same camera style. "
    "Tools: image model for stills, video model for motion, edit in DaVinci. "
    "Warm light at the end, rain fading out."
)

OUT = "/output/entry.txt"


def main():
    try:
        makedirs("/output", exist_ok=True)
        with open(OUT, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
