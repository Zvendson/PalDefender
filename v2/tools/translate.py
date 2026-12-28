"""Makes the pages of all languages from the English ones.

docs/en is written by hand. Every line of text in it is a key in translations/<language>.json, and docs/<language>
is made from both. Code blocks, ids and addresses are never translated.

    python tools/translate.py                 what is missing, unused or damaged in each language
    python tools/translate.py --build         writes docs/<language>
    python tools/translate.py --gaps fr FILE  writes what is missing in French to FILE, as {"English": ""}
    python tools/translate.py --merge fr FILE takes translations over from FILE
"""
import json
import re
import shutil
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENGLISH = ROOT / "docs" / "en"
TEXTS = ROOT / "translations"
LANGUAGES = ["de", "es", "es-MX", "fr", "id", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "vi", "zh-Hans",
             "zh-Hant"]

FENCE = re.compile(r"\s*(```|~~~)")
RULE = re.compile(r"[\s|:-]+$")
START = re.compile(r'(\s*)((?:[-*]|\d+\.) |#{1,6} |> ?|(?:!!!|\?\?\?\+?) \w+ (?="))?(.*)$')
TITLE = re.compile(r'"(.*)"$')
HEADING_ID = re.compile(r"\s*\{\s*#([\w-]+)\s*\}$")
IMAGE = re.compile(r"!\[([^\]]*)\](\([^)]*\)(?:\{[^}]*\})?)$")
CODE = re.compile(r"`[^`]*`")
TARGET = re.compile(r"\]\(([^)]*)\)(\{[^}]*\})?")
ICON = re.compile(r":material-[\w-]+:")
LETTERS = re.compile(r"[^\W\d_]{2,}")


def slug(text):
    """The id MkDocs gives a heading, which stays the same in every language."""
    text = re.sub(r"[`*]", "", text)
    text = re.sub(r"[^\w\s-]", "", text.encode("ascii", "ignore").decode()).strip().lower()
    return re.sub(r"[-\s]+", "-", text)


def is_text(text):
    """Whether something in it can be translated: not only code, icons, names of links and numbers."""
    return bool(LETTERS.search(ICON.sub("", CODE.sub("", text))))


def cells(line):
    """The cells of a line of a table. A | in code does not end one."""
    parts, current, code = [], "", False
    for letter in line.strip().strip("|"):
        if letter == "`":
            code = not code
        if letter == "|" and not code:
            parts.append(current.strip())
            current = ""
        else:
            current += letter
    return parts + [current.strip()]


def convert(page, say):
    """The page with every text replaced by what say answers for it."""
    out, fence, front = [], None, False
    for number, line in enumerate(page.splitlines()):
        if line == "---" and (number == 0 or front):
            front = number == 0
        elif front:
            pass
        elif FENCE.match(line):
            mark = FENCE.match(line)[1]
            fence = None if fence == mark else fence or mark
        elif fence or not line.strip() or RULE.match(line):
            pass
        elif line.lstrip().startswith("|"):
            indent = line[:len(line) - len(line.lstrip())]
            line = indent + "| " + " | ".join(say(cell) if is_text(cell) else cell for cell in cells(line)) + " |"
            line = re.sub(r"\|  (?=\|)", "| ", line)
        else:
            indent, mark, text = START.match(line).groups()
            mark, tail = mark or "", ""
            if mark.startswith("#"):
                named = HEADING_ID.search(text)
                text = HEADING_ID.sub("", text)
                tail = " {#" + (named[1] if named else slug(text)) + "}" if len(mark) > 2 else ""
            image, title = IMAGE.match(text), TITLE.match(text) if mark[:3] in ("!!!", "???") else None
            if image:
                text = "![" + say(image[1]) + "]" + image[2]
            elif title:
                text = '"' + say(title[1]).replace('"', "'") + '"'
            elif is_text(text):
                text = say(text)
            line = indent + mark + text + tail
        out.append(line)
    return "\n".join(out) + "\n"


def pages():
    return {path.relative_to(ENGLISH): path.read_text(encoding="utf-8") for path in sorted(ENGLISH.rglob("*.md"))}


def sentences():
    found = {}

    def note(text):
        found[text] = True
        return text

    for page in pages().values():
        convert(page, note)
    for section in SECTIONS:
        found[section] = True
    return list(found)


SECTIONS = ["Server", "Client", "REST API"]


def load(language):
    path = TEXTS / f"{language}.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def save(language, texts):
    order = [text for text in sentences() if texts.get(text)]
    TEXTS.mkdir(exist_ok=True)
    (TEXTS / f"{language}.json").write_text(
        json.dumps({text: texts[text] for text in order}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def damage(english, text):
    """What of the English text the translation lost or changed."""
    checks = {
        "code": lambda t: Counter(CODE.findall(t)),
        "link": lambda t: Counter(TARGET.findall(t)),
        "bold": lambda t: t.count("**"),
        "icon": lambda t: Counter(ICON.findall(t)),
        "line": lambda t: "\n" in t or t != t.strip(),
        "bar": lambda t: CODE.sub("", t).count("|"),
    }
    return [name for name, of in checks.items() if of(english) != of(text)]


def check(language):
    texts, wanted = load(language), sentences()
    missing = [text for text in wanted if not texts.get(text)]
    unused = [text for text in texts if text not in set(wanted)]
    broken = [(damage(text, texts[text]), text) for text in wanted if texts.get(text) and damage(text, texts[text])]
    print(f"{language}: {len(missing)} missing, {len(unused)} unused, {len(broken)} damaged of {len(wanted)}")
    for what, text in broken:
        print("   ", "+".join(what), "|", text[:110])
    return not missing and not broken


def build(language):
    texts, folder = load(language), ROOT / "docs" / language
    shutil.rmtree(folder, ignore_errors=True)
    for path, page in pages().items():
        (folder / path).parent.mkdir(parents=True, exist_ok=True)
        (folder / path).write_text(convert(page, lambda text: texts.get(text) or text), encoding="utf-8", newline="\n")


def main(arguments):
    sys.stdout.reconfigure(encoding="utf-8")
    if arguments[:1] == ["--gaps"]:
        texts = load(arguments[1])
        gaps = {text: "" for text in sentences() if not texts.get(text)}
        Path(arguments[2]).write_text(json.dumps(gaps, ensure_ascii=False, indent=1), encoding="utf-8")
        print(len(gaps), "missing")
        return 0
    if arguments[:1] == ["--merge"]:
        texts = load(arguments[1]) | json.loads(Path(arguments[2]).read_text(encoding="utf-8"))
        save(arguments[1], texts)
        return 0 if check(arguments[1]) else 1
    fine = [check(language) for language in LANGUAGES]
    if arguments[:1] == ["--build"]:
        for language in LANGUAGES:
            build(language)
    return 0 if all(fine) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
