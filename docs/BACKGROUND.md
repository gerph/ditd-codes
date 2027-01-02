# Background

This page records where DITD codes came from. It describes other schemes as
they were on 1 January 2027.

## The original proposal

The idea was proposed by Gerph (Charles Ferguson). In the early days of CDs,
many discs carried a three-letter code such as AAD, ADD or DDD, showing which
stages of a recording were analogue and which were digital. Listeners who were
interested in digital production could see, for example, that an album was
analogue until its final mastering.

There is similar interest now in how AI is used. The proposal was a short code
in the same style, with a letter for each stage of the work:

* the stages are design, implementation, testing and documentation
* the letters are `H` for human, `J` for joint and `A` for agent or AI.

The reasons given for this form were:

* It recalls the CD codes, and is fairly easy to understand.
* AI is now in so many tools that, with only `H` and `A`, it would be hard not
  to put `A` for almost everything. `J` shows that both were involved.
* It should be as simple as possible, but not too simple.

Some points were left open: whether testing could be dropped, to give three
letters; whether `J` was necessary; whether "assisted" work needed a letter of
its own; and where a project should show the code.

The research below was done by Claude, which then recommended the additions
now in the [specification](SPECIFICATION.md). The
[deliberations](DELIBERATIONS.md) give the reasons for each.

## The CD codes

The Society of Professional Audio Recording Services (SPARS) devised the CD
code in the early 1980s, and PolyGram first printed it on CDs in 1984 [1]. Its
three letters stood for recording, mixing and mastering, each `A` for analogue
or `D` for digital.

It was tiny, it sat on the packaging, and it could be learnt in a minute. It
also had four problems that are useful to know about:

| What happened | Lesson for DITD codes |
|---------------|-----------------------|
| It became a quality mark. Labels used "digital" as a selling point, so every `D` was worth having [2]. | Describe the process only. Avoid scores, rankings and green-to-red colours. |
| It could not describe hybrids. SPARS withdrew its support in 1991, when the code was felt to be oversimplified, and restored it in 1995 [1]. | Have a letter for mixed work. |
| It was sometimes wrong. One account says some early US Beatles CDs needed stickers reading "ADD should read AAD" [2]. | Have a rule that two people would apply in the same way, and make a code easy to correct. |
| One letter never changed. Mastering for CD is always digital, so the last letter on a CD was always `D` [1]. | A position that always has the same letter tells the reader nothing. |

## Similar schemes

There are many small schemes, most of them less than a year old, and no
accepted standard. A study in September 2026 examined 281 AI policies from
popular open source projects and well-known organisations. It found that 48.8%
require AI use to be stated, but that what must be stated varies widely, and no
shared convention has emerged [3].

Two schemes are close to DITD codes:

* **APLS, the AI Provenance and Lineage Standard**, by Ansel Robateau, is also
  modelled on the CD codes [4]. Its three positions are genesis, elaboration
  and validation, and its letters are `H` (human), `C` (collaborative) and `A`
  (autonomous). It is for any creative work, so the whole making of a program
  has one letter.
* **AI-DECLARATION.md**, by Dimwit Labs, is a file kept beside the README [5].
  It gives a level for the project and, optionally, for each of six processes:
  design, implementation, testing, documentation, review and deployment. The
  levels are words, from `none` to `auto`, and there is no short code.

Others record different things:

| Scheme | What it records |
|--------|-----------------|
| VisiData levels [6] | One number, from 0 (no AI) to 10 (no human attention). |
| ai-level.dev [7] | One number, from 0 to 4, as a badge. |
| Vibescale [8] | Six steps, based on how well the author understands the code. |
| AI Transparency Act badges [9] | Assisted or generated, each low, mid or high. A private project, despite its name. |
| AI Declaration Format [10] | A YAML file with the tools, percentages and a named person responsible. |
| IBM AI Attribution Toolkit [11] | A coded statement of the proportion, the kind of work and human review. |
| Expanded SPARS code [12] | `A`, `D` and `Ai`, for the media used in art and photography. |

In music, Spotify is testing credits that show whether AI contributed to parts
of a track, such as lyrics, vocals or production [13].

### Rules in large projects

These mostly concern single contributions, not the project as a whole:

* The **Linux kernel** asks for an `Assisted-by:` line in the commit message.
  Spelling fixes, identifier completion, mechanical renaming and reformatting
  are outside its guidelines on tool-generated content [14, 15].
* **Apache** recommends `Generated-by:` or `Co-authored-by:`, with the name of
  the tool [16].
* **Gentoo** forbids AI-assisted contributions [17]. **NetBSD** presumes
  AI-generated code to be tainted, and requires written approval before it is
  committed [18].

## How readers respond

Thirteen experiments by Schilke and Reimann found that people who disclosed
AI use were trusted less than those who said nothing, and that those exposed by
somebody else were trusted least [19, 20]. A review of 47 studies of news
readers found no consistent effect [20]. None of this tested labels on source
code.

## Sources

1. Wikipedia, [SPARS code](https://en.wikipedia.org/wiki/SPARS_code). The
   1995 date rests on this source alone.
2. W. Pacuła, [AAD, ADD, DDD: the SPARS Code in the 21st
   century](https://positive-feedback.com/high-fidelity/spars-code/), Positive
   Feedback.
3. A. Hora, R. Robbes and S. Zacchiroli, ["We Permit the Use of AI, but
   [...]"](https://arxiv.org/abs/2609.07542), 2026.
4. [APLS specification](https://github.com/robaone/apls), 1.0.0.
5. [AI-DECLARATION.md](https://ai-declaration.md/en/0.1.2/), 0.1.2.
6. S. Pwanson, [Using AI to Contribute to Open
   Source](https://www.visidata.org/blog/2026/ai/), 2026.
7. [ai-level.dev](https://ai-level.dev/).
8. [Vibescale](https://vibescale.github.io/).
9. [AI Transparency Act
   badges](https://github.com/Vibrantic/Ai-Transparancy-Act).
10. [AI Declaration Format](https://ai-declaration.org/).
11. IBM Research, [AI Attribution
    Toolkit](https://www.research.ibm.com/blog/AI-attribution-toolkit).
12. E. Kindlein, [Adapting the SPARS Code for Contemporary Art
    Practices](https://www.analogmania.ro/expanded-spars-code/).
13. Music Business Worldwide, [Spotify to show AI tags in Song
    Credits](https://www.musicbusinessworldwide.com/spotify-to-show-ai-tags-in-song-credits-where-artists-have-chosen-to-disclose-through-their-label-or-distributor/).
14. Linux kernel 7.3, [AI Coding
    Assistants](https://www.kernel.org/doc/html/v7.3/process/coding-assistants.html).
15. Linux kernel 7.3, [Kernel Guidelines for Tool-Generated
    Content](https://www.kernel.org/doc/html/v7.3/process/generated-content.html).
16. Apache Software Foundation, [Generative Tooling
    Guidance](https://www.apache.org/legal/generative-tooling.html).
17. Gentoo Council, [AI
    policy](https://wiki.gentoo.org/wiki/Project:Council/AI_policy).
18. NetBSD, [commit
    guidelines](https://www.netbsd.org/developers/commit-guidelines.html).
19. O. Schilke and M. Reimann, [The transparency dilemma: How AI disclosure
    erodes trust](https://doi.org/10.1016/j.obhdp.2025.104405), 2025.
20. Nielsen Norman Group, [review of research on AI
    disclosure](https://www.nngroup.com/articles/disclose-ai-paced/).
