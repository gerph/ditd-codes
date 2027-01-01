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

No project has been through the whole method yet. The first trial was a
discussion of this project, and so its code was not chosen independently.

| Project | Version | Author's code | Second code | Agreed code | Notes |
|---------|---------|:-------------:|:-----------:|:-----------:|-------|
| [DITD codes](ditd-codes.md) | Draft 1 | | `JA-A` | | The stages were hard to apply to a document. |

## Recording a trial

Give each project a file in this directory, named after it, and add a row to
the table above. Copy this into it:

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
