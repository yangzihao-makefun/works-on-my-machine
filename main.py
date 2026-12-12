import os

# The excuse after "it works on my machine".
# Blame the invisible local state: one env var nobody wrote down,
# one cache nobody cleared, and confidence nobody earned.
# Revised: dated the optimism to March so the excuse feels lived-in.
LINE = (
    "It works on my machine — because my machine is the only one still "
    "running the undocumented env var, the cached build, and sheer "
    "optimism from March."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
