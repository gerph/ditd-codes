# Trials

Codes chosen for real projects, to find out whether the rules in the
[specification](../docs/SPECIFICATION.md) work.

## Method

1. Choose a project, and the version to be judged.
2. The author chooses a code, with a reason for each letter.
3. Somebody else, or an AI, chooses a code for the same version from what is
   public: the source, the history and the documentation. They should do so
   before seeing the author's code.
4. Compare the two. The author knows how the work was done, so a difference is
   a question about the rules, or about what the evidence shows. It is not a
   correction of the author.
5. Record the result here. If the rules caused the difference, add it to the
   [deliberations](../docs/DELIBERATIONS.md).

## Results

| Trial | What it tested | Main result |
|-------|----------------|-------------|
| [DITD codes](ditd-codes.md) | Draft 1, by discussion | The stages were hard to apply to a document. |
| [Thirteen projects, January 2027](2027-01-projects.md) | Draft 1, with three separate sets of ratings | The removal test contradicted itself, and much of the work cannot be seen from outside. |

## Recording a trial

Give each trial a file in this directory, and add a row to the table above. Do
not link to private projects. For a single project, copy this into the file:

```markdown
# <project>

<Link, and the version or commit that was judged>

| Stage | Author | Reason | Second | Evidence |
|-------|:------:|--------|:------:|----------|
| Design | | | | |
| Implementation | | | | |
| Testing | | | | |
| Documentation | | | | |

## Differences

## What this says about the rules
```
