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

### The codes do not take a side

People hold strong and differing opinions about AI, and a code will not change
them. It gives everybody the same plain description, whatever their reason for
wanting it. Being open about how the work was done may also help people to
understand each other, and to discuss it.

### The codes may one day not be needed

If nearly every project had the same code, it would say very little, as
happened to the CD codes once most recordings were DDD. That would not be a
failure. The codes are for the time when the answer varies and people want to
know it.

### The codes are kept simple

A code is only useful if people write it and readers understand it. If the
rules are hard to remember, or there are many areas to consider, authors will
not bother, or will decide that it is too complex and move on.

* **Three choices for the work.** It is hard enough to decide between `H`, `J`
  and `A`. More levels would be harder to decide between when writing a code,
  and harder to remember when reading one. (The dash is not a level: it says
  that there was no work to describe.)
* **Four kinds of work.** There are many more that could be listed, such as
  research, review or packaging. Four broad ones can be understood without
  looking them up, and an author can apply the rules to each in turn.

Detail that does not fit in the code can go in a sentence beside it.

### People are responsible, whatever the code

An agent cannot be responsible for a project. The people who publish it are,
and that is as true of `AAAA` as of `HHHH`. The codes only explain how the work
was done, so they must not be read as passing the responsibility to an AI.

### The author chooses the code

A code describes work that only the author saw. In the
[first large trial](../trials/2027-01-projects.md), people outside could not
see testing by hand or discussions about design. Codes chosen by others would
be judgements, and not descriptions.

Authors do not have to explain work that leaves no trace. Nobody would expect
a note about a day spent designing with other people in a room, so the codes do
not ask for one.

### Two questions replaced the removal test

Draft 1 asked whether a stage would survive if the AI's work were taken away,
and then whether it would survive without the people's. It also said that
substantial AI work makes a `J`. An old project with a lot of recent AI work
could be `H` by the first rule and `J` by the second. Draft 2 asks the same
question about each part, so the two sides are treated alike.

### "AI" means any form of AI

Language models are common now. Other kinds will follow, and the codes do not
tell them apart.

### A README can be too small to be documentation

If it does not explain how to use the product, it is closer to metadata.

### Documentation means the product's, not the project's

Design documents and notes for agents are written in large amounts when agents
are used. Counting them would hide who wrote the manual that users read.

## Recommended, and to be tested by the trials

| Question | Current answer | Reasons, and the alternative |
|----------|----------------|------------------------------|
| What does "substantial" mean? | The stage would be noticeably poorer without it, for the product's main uses | Counting lines overstates AI work, because an AI can write so much so quickly. Percentages also look more exact than they are. Importance is a matter of opinion, but the author is the person best placed to have one. |
| Do skills and other guidance change a letter? | General guidance does not; decisions about this project count as design | Preparing guidance is real human work. If it changed the letter, though, almost nothing made by an agent would be `A`, and readers would not learn who made the work. |
| Does the code cover the repository or the product? | The product | Some products are put together from several of the author's repositories. Somebody who sees only one of them may expect a different code. |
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

* Is importance a better measure than size? A large part that few people use,
  and a small one that everybody needs, are hard to compare. Most of the value
  of a project may come from its early work, while most of the effort goes into
  finishing it.
* Would two authors who know the same project choose the same letters? The
  trials so far compare an author with outsiders, which is a different
  question.
* When an agent ports a person's program to another language, how much of the
  implementation is the person's? In the one trial of this, the author chose
  `A`.
* Where does design end and implementation begin in a specification? Choosing
  the exact wording of a rule is partly design.
* Will authors feel able to give an accurate code? Where opinions are strong,
  some may leave the code off, or choose one that shows less AI. Nothing in the
  rules can prevent that. Neutral wording may help, and so may the author being
  responsible for the code as well as for the project.
