# Deliberations

What has been decided about DITD codes and why, and what is still open. Add to
this page when a trial or a discussion settles something, and keep the reasons
for anything that is later changed.

## Decided

### The name is "DITD codes"

It is made from the initials of the four stages, so it helps people to remember
what the letters stand for. It is distinctive enough to search for and easy to
say.

"AI code" was considered, but is less clear. "AI declaration codes" was
considered, but is harder to recognise in conversation. It also suggests that
there is something which has to be declared, when the codes only record where
the work in each area came from. For the same reason, the documentation talks
about describing a project, and not about declaring or disclosing AI use.

### A code changes as the project does

A project's code is a property of a version, not of the project for all time.
It is judged on the whole project as it stands, so it can move in either
direction.

### The codes are neutral

No code is better than another. The CD codes became a selling point, and that
made them less useful as information. Badges therefore use one colour for every
code.

## Recommended, and to be tested by the trials

| Question | Current answer | Reasons, and the alternative |
|----------|----------------|------------------------------|
| How is a letter chosen? | The removal test | Two people should reach the same letter. Percentages were not used, because they are hard to measure and look more exact than they are. |
| Is `J` needed? | Yes | With only `H` and `A`, most projects could drift towards `AAAA`. The CD code also suffered from having no way to show mixed work. |
| `J` or `C` for shared work? | `J` | `C` could be read as "computer" or "Claude". `C` would match APLS. |
| Does `H` allow slight AI help? | Yes | It keeps `H` useful. A strict "no AI" `H` is easier to define, but would move most projects to `J`. |
| Is there a letter for "assisted"? | No | Nearly every project uses language servers and similar tools, so the letter would appear everywhere and say little. |
| Three stages or four? | Four | Three is closer to the CD codes, but loses testing. Code and tests that were both written by an AI may share the same misunderstanding, so it is useful to show them separately. |
| Is human review part of the code? | No, a sentence beside it | The code says who made the work. "Reviewed" needs words to be clear. A fifth letter was the alternative. |
| Is the review sentence required? | Recommended only | Requiring it would tell readers more, but might put authors off using the codes. |
| What is used for a stage that was not done? | `-` | Without it, a project with no tests has no accurate code. |
| What do the stages mean for a project that is not software? | Each has a general meaning, and a question separates implementation from documentation | The [trial on this project](../trials/ditd-codes.md) showed that definitions written only for software were hard to apply to a document. |
| Are the codes for all creative work? | No, for software and similar projects | The stages need a product, a way to test it and an explanation of it. Other works can be described, but the code says less about them. |

## Open

* Do two people choose the same letters for the same project?
* Where does "substantially" fall in practice, especially between `J` and `A`?
* How should a long-lived project be judged, when most of its code was written
  by hand but most of its recent work was not?
* Does design need a clearer rule? It often happens in conversation, and leaves
  less evidence than code does.
* Where does design end and implementation begin in a specification? Choosing
  the exact wording of a rule is partly design.
