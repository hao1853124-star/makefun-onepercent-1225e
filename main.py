"""One-percent phone last-line entry for make.fun.

entry.txt next to this script carries the phone's final line.
The script decodes it as UTF-8, keeps it to a single line of
at most 159 characters (the gate is under 160), writes it to
/output/entry.txt in the sealed run or output/entry.txt when
run locally, and verifies the written copy by reading it back.
"""

from pathlib import Path

CHAR_GATE = 159
HERE = Path(__file__).resolve().parent


def last_line() -> str:
    text = (HERE / "entry.txt").read_bytes().decode("utf-8")
    line = text.strip()
    if not line:
        raise ValueError("the phone said nothing")
    if "\n" in line or "\r" in line:
        raise ValueError("last words must fit on one line")
    if len(line) > CHAR_GATE:
        raise ValueError(f"{len(line)} characters, gate is {CHAR_GATE}")
    # The phone speaks for itself, in one breath, with no
    # double spaces wasting its final percent of battery.
    if not line.startswith("I "):
        raise ValueError("last line must be in the phone's own voice")
    if "  " in line:
        raise ValueError("last line contains a double space")
    if len(line.split()) > 24:
        raise ValueError("too many words for one percent of battery")
    if ";" not in line:
        raise ValueError("last line needs its semicolon turn before the plea")
    if line[-1] not in ".!?":
        raise ValueError("last line must end with terminal punctuation")
    if " your " not in line.lower():
        raise ValueError("phone should address its owner ('your ...')")
    return line


def output_file() -> Path:
    sealed = Path("/output")
    if sealed.is_dir():
        return sealed / "entry.txt"
    local = HERE / "output"
    local.mkdir(exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    line = last_line()
    target = output_file()
    target.write_text(line + "\n", encoding="utf-8")
    if target.read_text(encoding="utf-8").strip() != line:
        raise RuntimeError("written line does not match entry.txt")
    print(f"final transmission: {len(line)} characters")
    print(line)


if __name__ == "__main__":
    main()
