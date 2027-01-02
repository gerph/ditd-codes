# DITD code specification

Draft 2

A DITD code records who did the work at each of four stages of a project. It
describes one version of the project.

## Form

A code is four characters, in this order, with nothing between them:

| Position | Stage | In general | In software, who... |
|:--------:|-------|------------|---------------------|
| 1 | Design | Deciding what it should be | decided what it does, how it is structured and how its interfaces work? |
| 2 | Implementation | Making it | wrote the code? |
| 3 | Testing | Finding out whether it works | devised and wrote the tests, or did the testing by hand? |
| 4 | Documentation | Explaining it to others | wrote the manual, help and README? |

Each character is one of these:

| Character | Meaning | Typical case |
|:---------:|---------|--------------|
| `H` | Human. A person made it. | Written by hand, with a language server, refactoring tools, completion, or answers to questions. |
| `J` | Joint. A person and an AI each made a substantial part. | An AI drafted it and a person reworked it, or each wrote different parts. |
| `A` | AI. An AI made it at a person's request. | A person asked, read the result, and accepted it or sent it back for changes. |
| `-` | None. The stage was not done. | A small program with no tests. |

The letters are always capitals.

A code always has four characters, because a stage that was not done is shown
as `-` and is not left out. Like the four-character codes (FourCCs) that name
the parts of a RIFF file, it can be read by eye, and it fits in a single
32-bit word for a program to store or compare.

## Who chooses the code

The project's author chooses its code. Only the author knows how the work was
done, and much of it leaves no trace in a repository. Other people can ask
about a code, or give an opinion of their own, but the author's is the
project's code.

The author does not have to justify a code, or provide evidence for it.

## Choosing a letter

For each stage, ask two questions:

* Is the part that people made substantial?
* Is the part that AI made substantial?

| People's part | AI's part | Letter |
|---------------|-----------|:------:|
| Substantial | Not substantial | `H` |
| Substantial | Substantial | `J` |
| Not substantial | Substantial | `A` |
| The stage was not done | | `-` |

A part is **substantial** if the stage would be noticeably poorer without it,
for the main uses of the product. Use the same measure for both parts.

Judge by importance, and not by size. An AI can quickly produce more code and
text than a person would, so counting lines overstates its part. Fixes,
finishing touches and features that few people need are often not substantial,
whoever made them and however long they took.

If it is still unclear which of two letters is right, choose the one that
shows more AI. The author can say that there was a doubt, and why:

```
DITD code: HJJH (implementation could be H: the AI's part is large, but few people need it)
```

### What counts as people's work

* `H` means that people made it, and not only the author. If a module follows
  an interface that somebody else designed, the design is `H`.
* `H` does not mean that no AI was used. A project that used none can say so
  in words.
* Work that leaves no trace counts: a discussion about the design, testing by
  hand, daily use, or feedback from users. The author may mention it beside
  the code, but does not have to.

### What counts as AI's work

* "AI" means any form of AI, and not only language models.
* Language servers, refactoring tools, formatters, compilers and generators
  that do not use AI are only tools. Their output belongs to whoever used
  them.

### Requests and guidance

Asking for work, and approving it, does not make a person the maker of that
work. The same is true of general guidance, such as coding standards or agent
skills: it is a human contribution, but it shapes how the work is done and is
not the work itself.

Guidance that makes decisions about this project is different. If a person's
brief sets the structure or the interfaces, that is part of the design.

Reading and approving work does not change an `A`. Rewriting a substantial
part of it makes it a `J`.

### What counts as documentation

Documentation is what explains the product to the people who use it. Design
documents, plans and notes for developers or agents belong to the other
stages.

A README that does not explain how to use the product is not documentation. If
there is nothing else, write `-`.

## What the code covers

The code describes the product, which may be more than its repository holds.
Include the author's own components and tests that are kept elsewhere, if they
are part of the product. Leave out third-party work, such as libraries.

Where parts of a project differ greatly, give the code for the whole project,
then the exceptions:

```
DITD code: HJAA (the importers directory is HAAA)
```

For a fork, give the code for the whole project, and say separately what the
code is for the changes, if that is useful.

### Projects that are not software

DITD codes are designed for software. They can also be used for another kind
of project, if it has a product, a way to test that product, and an explanation
of it. They are not intended to cover all creative work.

Where the product is itself a document, implementation and documentation can
look alike. To separate them, ask: **if this were deleted, would the product
still exist?** If it would, this is documentation. If it would not, this is
implementation. For a file format, for example, the specification is the
implementation, and a tutorial about the format is documentation.

Some works, such as an article, have no separate documentation. Writing the
article is the implementation, and documentation is `-`.

## Changes over time

A project's code changes as the project does. This is normal, and a change in
either direction is only a description of what happened.

* Judge the whole project as it stands, not only the latest work. AI-written
  additions to a program written by hand leave an `H` as it is, until they
  become a substantial part. The letter is then `J`.
* Check the code at each release. Say which version it describes when that
  may not be clear: `DITD code: HJAA, as of version 1.20`.
* Where the history is of interest, record each change of code in the
  changelog, or in a table.

For example, an invented program might have this history:

| Version | Code | What changed |
|---------|:----:|--------------|
| 1.00 | `HH-H` | Written by hand, with no tests. |
| 1.10 | `HHAH` | An AI wrote a test suite. |
| 1.20 | `HJAH` | An AI wrote file importers, which are now a substantial part. |
| 2.00 | `HJJH` | The author replaced many of the tests. |

## Human review

The code says who made the work. It does not say whether anybody checked it.
Where that matters to readers, add a sentence beside the code. For example:

* "I have read all the code."
* "I have tested it, but have not read all of it."

## Where to put the code

### In the README

Put the code near the top, in plain text. Spelling out the stages means that
nobody needs to look them up:

```
DITD code: HJAA (design: human, implementation: joint, testing: AI, documentation: AI)
```

The same line works in a help file, a manual or a program's "About"
information.

A badge can be added. Use the same neutral colour for every code, so that the
colour does not suggest that one is better than another. Each code has a page
at `https://ditd-codes.org/` which explains it, for the badge to link to:

```markdown
[![DITD: HJAA](https://img.shields.io/static/v1?label=DITD&message=HJAA&color=lightgrey)](https://ditd-codes.org/HJAA)
```

### As a section

A short section can explain the letters:

```markdown
## How this was made

DITD code: HJAA, as of version 1.20.

- Design: human. The interface and file format are my own.
- Implementation: joint. I wrote the core; an AI wrote the importers.
- Testing: AI, from my list of cases.
- Documentation: AI.

I have read all the code.
```

### For tools

A project that wants a machine-readable record can use an
[AI-DECLARATION.md](https://ai-declaration.md/) file, whose first four
processes are the same stages. This one matches `HJAA`:

```yaml
---
version: "0.1.2"
level: copilot
processes:
  design: none
  implementation: pair
  testing: copilot
  documentation: copilot
---
## Notes
- DITD code: HJAA.
```

The scales do not match exactly. The nearest equivalents are:

| DITD | AI-DECLARATION.md levels |
|:----:|--------------------------|
| `H` | `none` or `hint` |
| `J` | `assist` or `pair` |
| `A` | `copilot` or `auto` |

That format requires the overall `level` to be the highest one used.

### In commits

Nothing new is needed. Trailers such as `Assisted-by:` and `Co-Authored-By:`
already record AI involvement in single commits, and are useful evidence when
choosing the letters.

## Examples

These projects are invented.

| Code | Project |
|:----:|---------|
| `HHHH` | A module written by hand, with an editor's completion. |
| `HHJA` | An older program that has gained AI-written help and some extra tests. |
| `HJAA` | A tool designed by its author and built alongside an agent. |
| `JAAA` | A design worked out in discussion with an AI, then built by an agent. |
| `AA-A` | "Write me a script that does this", used as it came. |

## Responsibility

The people who publish a project are responsible for it, whatever its code. An
AI cannot be. `AAAA` says that an AI did the work at each stage, and not that
nobody answers for the result.

## What a code does not show

* It is the author's own description, and is not proof.
* It does not measure quality, safety or originality.
* It does not settle copyright or licensing.
* It does not replace a project's rules for contributions.
