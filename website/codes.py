"""
DITD codes: the stages, the letters, and how each code is put into words.

Nothing here knows about web pages, so it can be used by other tools.
"""

import itertools

LETTERS = "HJA-"

STAGES = ("Design", "Implementation", "Testing", "Documentation")

WORDS = {"H": "human", "J": "joint", "A": "AI", "-": "none"}

# What each letter means at each stage, as a sentence on its own.
MEANINGS = {
    "Design": {
        "H": "People decided what it does and how it is structured.",
        "J": "People and AI each made a substantial part of the design.",
        "A": "An AI designed it, at a person's request.",
        "-": "There was no design stage.",
    },
    "Implementation": {
        "H": "People made it. For software, they wrote the code.",
        "J": "People and AI each made a substantial part of it.",
        "A": "An AI made it, at a person's request. For software, it wrote the code.",
        "-": "It has not been made yet.",
    },
    "Testing": {
        "H": "People wrote the tests, or tested it by hand.",
        "J": "People and AI each did a substantial part of the testing.",
        "A": "An AI did the testing, at a person's request.",
        "-": "It has not been tested.",
    },
    "Documentation": {
        "H": "People wrote the documentation for its users.",
        "J": "People and AI each wrote a substantial part of the documentation for its users.",
        "A": "An AI wrote the documentation for its users, at a person's request.",
        "-": "It has no documentation for its users.",
    },
}

# What a reader might wrongly conclude from each letter.
NOTES = {
    "H": "H does not mean that no AI was used. It means that any part AI played was not substantial.",
    "J": "J does not mean equal shares. It means that the stage would be noticeably poorer without either part.",
    "A": "A does not mean that nobody checked the work. Somebody asked for it, and may have read, tested and corrected it.",
    "-": "A dash means that the stage was not done. Small projects often have one.",
}


def all_codes():
    """
    Return every possible code, in the order of LETTERS.
    """
    return ["".join(letters) for letters in itertools.product(LETTERS, repeat=len(STAGES))]


def check(code):
    """
    Raise ValueError, saying what is wrong, if *code* is not a DITD code.
    """
    if len(code) != len(STAGES):
        raise ValueError("DITD code '{}' has {} characters, and should have {}".format(
            code, len(code), len(STAGES)))
    for letter in code:
        if letter not in LETTERS:
            raise ValueError("DITD code '{}' contains '{}', which is not one of {}".format(
                code, letter, " ".join(LETTERS)))


def describe(code):
    """
    Return a (stage, letter, word, meaning) tuple for each stage of *code*.
    """
    check(code)
    return [(stage, letter, WORDS[letter], MEANINGS[stage][letter])
            for stage, letter in zip(STAGES, code)]


def summary(code):
    """
    Return the stages of *code* in words, as the specification writes them.
    """
    return ", ".join("{}: {}".format(stage.lower(), word)
                     for stage, _, word, _ in describe(code))


def notes(code):
    """
    Return the notes for the letters used in *code*, each once.
    """
    check(code)
    return [NOTES[letter] for letter in LETTERS if letter in code]


def readme_line(code):
    """
    Return the line of text to put in a README.
    """
    return "DITD code: {} ({})".format(code, summary(code))


def badge_markdown(code, page):
    """
    Return Markdown for a badge showing *code*, linked to the address *page*.
    """
    check(code)
    image = "https://img.shields.io/static/v1?label=DITD&message={}&color=lightgrey".format(code)
    return "[![DITD: {}]({})]({})".format(code, image, page)
