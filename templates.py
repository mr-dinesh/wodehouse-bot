"""
One function per format. Each returns (post_text, reply_text|None).
reply_text is only set for dialogues (posted as a thread reply).
"""

HASHTAGS = "#PGWodehouse #Wodehouse #ClassicLit"


def bold(text: str) -> str:
    """Bluesky has no bold, so use Unicode maths bold letters and digits."""
    out = []
    for ch in text:
        if "A" <= ch <= "Z":
            out.append(chr(0x1D400 + ord(ch) - ord("A")))
        elif "a" <= ch <= "z":
            out.append(chr(0x1D41A + ord(ch) - ord("a")))
        elif "0" <= ch <= "9":
            out.append(chr(0x1D7CE + ord(ch) - ord("0")))
        else:
            out.append(ch)
    return "".join(out)


def render(entry: dict) -> tuple[str, str | None]:
    fmt = entry["format"]
    if fmt == "simile":
        return _simile(entry), None
    elif fmt == "setup_quote":
        return _setup_quote(entry), None
    elif fmt == "dialogue":
        return _dialogue(entry)
    elif fmt == "character_spotlight":
        return _character_spotlight(entry), None
    elif fmt == "situation":
        return _situation(entry), None
    elif fmt == "wildcard":
        return _wildcard(entry), None
    else:
        raise ValueError(f"Unknown format: {fmt}")


def _simile(e):
    return (
        f'"{e["text"]}"\n\n'
        f'— {e["book"]} ({e["year"]})\n\n'
        f"{HASHTAGS}"
    )


def _setup_quote(e):
    return (
        f'{e["setup"]}\n\n'
        f'"{e["text"]}"\n\n'
        f'— {e["character"]}, {e["book"]} ({e["year"]})\n\n'
        f"{HASHTAGS}"
    )


def _dialogue(e) -> tuple[str, str]:
    post = (
        f'{e["setup"]}\n\n'
        f'{bold(e["character"])}: "{e["text"]}"\n\n'
        f'— {e["book"]} ({e["year"]})\n\n'
        f"{HASHTAGS}"
    )
    reply = f'{bold(e["dialogue_response"]["character"])}: "{e["dialogue_response"]["text"]}"'
    return post, reply


def _character_spotlight(e):
    return (
        f'{bold(e["character"])}\n\n'
        f'"{e["text"]}"\n\n'
        f'— {e["book"]} ({e["year"]})\n\n'
        f"{HASHTAGS}"
    )


def _situation(e):
    return (
        f'{e["setup"]}\n\n'
        f'"{e["text"]}"\n\n'
        f'— {e["character"]}, {e["book"]} ({e["year"]})\n\n'
        f"{HASHTAGS}"
    )


def _wildcard(e):
    return (
        f'{e["setup"]}\n\n'
        f'"{e["text"]}"\n\n'
        f'— {e["character"]}, {e["book"]} ({e["year"]})\n\n'
        f"{HASHTAGS}"
    )
