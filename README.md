# DITD codes: who did the work, in four letters

[![DITD: JAJA](https://img.shields.io/static/v1?label=DITD&message=JAJA&color=lightgrey)](https://ditd-codes.org/JAJA)

A DITD code shows how people and AI shared the work on a project. It has one
letter for each of four stages: **D**esign, **I**mplementation, **T**esting
and **D**ocumentation. The style comes from the three-letter codes on CDs,
such as AAD and DDD, which showed which stages of a recording were analogue
and which were digital.

The web site, [ditd-codes.org](https://ditd-codes.org), can help you to choose a
code, and has a page to explain each one, such as
[ditd-codes.org/HJAA](https://ditd-codes.org/HJAA).

DITD is pronounced "DIT-dee", though spelling out the letters is fine too.

The codes describe how the work was done. They make no judgement about it,
and no code is better than another. Whatever the code, the people who publish
a project are responsible for it.

**Status:** this is a draft. The codes are being tried on real projects, and
the rules may change as a result.

## Reading a code

| Design | Implementation | Testing | Documentation |
|:------:|:--------------:|:-------:|:-------------:|
| **H**  | **J**          | **A**   | **A**         |

`HJAA` means that a person designed the project, a person and an AI wrote it
together, and an AI wrote the tests and the documentation.

| Letter | Meaning |
|:------:|---------|
| `H` | Human: a person made it. Tools, including AI, may have helped in small ways. |
| `J` | Joint: a person and an AI each made a substantial part. |
| `A` | AI: an AI made it at a person's request. |
| `-` | None: this stage was not done. |

## Choosing a code

The author of a project chooses its code. Take each stage in turn, and ask
whether the part that people made is substantial, and whether the part that AI
made is substantial:

* If only the people's part is, write `H`.
* If only the AI's part is, write `A`.
* If both are, write `J`.

A part is substantial if the stage would be noticeably poorer without it, for
the main uses of the product. Judge by importance, and not by the number of
lines.

The [specification](docs/SPECIFICATION.md) has the details, with examples.

## Adding a code to a project

Put one line near the top of the README:

```
DITD code: HJAA (design: human, implementation: joint, testing: AI, documentation: AI)
```

A badge can be used as well, with a link to the page which explains the code.
Change `HJAA` in all three places:

```markdown
[![DITD: HJAA](https://img.shields.io/static/v1?label=DITD&message=HJAA&color=lightgrey)](https://ditd-codes.org/HJAA)
```

The code describes the project as it is now, so it is expected to change as
the project does. Check it at each release.

## Trying the codes, and commenting

Codes for real projects are the best test of the rules, and so are opinions on
where the rules are wrong. Please
[open an issue](https://github.com/gerph/ditd-codes/issues) with either.

To send a code for a project you worked on, include:

* the project, with a link if it is public, and the version
* the code, with a short reason for each letter if you can
* any letter you were unsure of, and what made it difficult.

It is especially useful if two people who know the same project each choose a
code before seeing the other's. Codes sent in may be added to the
[trials](trials/README.md), so please say if you do not want yours to be.

## Documentation

* [Specification](docs/SPECIFICATION.md): the stages, the letters, how to
  choose them, and where to put the code.
* [Background](docs/BACKGROUND.md): the original proposal, and the research
  into the CD codes and similar schemes.
* [Deliberations](docs/DELIBERATIONS.md): what has been decided and why, and
  what is still open.
* [Trials](trials/README.md): codes chosen for real projects, and what was
  learnt from them.
* [Web site](website/README.md): how the site is built, tested and uploaded.

## This project's code

DITD code: JAJA (design: joint, implementation: AI, testing: joint,
documentation: AI)

* Design: joint. Gerph (Charles Ferguson) proposed the code, its stages and its
  letters. Claude proposed the rules for choosing them, which were revised
  together after the trials.
* Implementation: AI. The product here is the specification, which Claude
  wrote.
* Testing: joint. Gerph, Claude and Codex each rated
  [thirteen projects](trials/2027-01-projects.md).
* Documentation: AI. Claude wrote this README and the background.

## Licence

MIT. See [LICENSE](LICENSE).
