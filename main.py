from pathlib import Path

TEXT = "★☆☆☆☆ The vacuum screamed, ate my tennis ball, and left the floor smelling like nothing. I filed a formal complaint by barking at the closet until my throat hurt."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
