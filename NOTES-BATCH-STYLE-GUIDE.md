# Notes batch style guide

Each notes batch contains **10 distinct pieces of about 700 words each** (aim for 650 to 750 words of post text). They are drafts for Substack Notes or long posts on X, written in Eleanor Konik's BMF style.

BMF means **backwards mapping fiction**. Start with a real historical anecdote, discovery, custom, or scientific fact that resembles something readers know from fiction, and use that connection to explain what really happened and why. Eleanor uses fiction as a way into history, and the resemblance often runs deeper than a passing similarity. For example, her notes pair the Khazars' separate religious courts with Michelle Sagara's caste courts in Elantra, and William Yale's disguise as a wealthy playboy in Ottoman Palestine with Duncan Idaho in *Dune*.

This guide applies to the long, hooky BMF notes requested through the [notes batch issue template](.github/ISSUE_TEMPLATE/notes-batch.md). It takes precedence over the older rules for short quote-and-link Substack Notes in [HUMANIZER.md](HUMANIZER.md). Every other applicable rule in HUMANIZER.md still applies. Follow the stages in [PIPELINE.md](PIPELINE.md).

## Plan the batch

- Cover the topics listed in the issue. If the issue gives fewer than ten topics, propose related subjects within its stated interests.
- Use fiction specified or suggested in the issue when available. Otherwise choose a well-known novel, film, series, or game whose relevant detail you can verify.
- Make all ten pieces standalone. Vary the subjects, eras, hooks, and fictional comparisons across the batch.
- Check existing batches in this repository and avoid repeating the same anecdote and comparison.

## Structure of each piece

### 1. Hook

Open with the strangest or most concrete detail. Use one of these two approaches:

- **History first:** give a specific historical fact, with a name, date, number, or quotation, and connect it to a fictional work.
- **Fiction first:** describe a specific scene, character, creature, or institution from fiction, then reveal the real historical counterpart.

Put the hook in the first paragraph so it works in a social feed. Make the comparison concrete. Avoid rhetorical questions, generic announcements, and invented personal reactions.

### 2. Tell the real story

Name the historical source naturally near the beginning, for example by giving the title and author of the book or linking the claim to a document. Then tell the story in chronological order across several short paragraphs.

Keep vivid details: names, dates, numbers, objects, stakes, and short quotations. Explain specialized terms in plain language. Most of the piece should be the real history, including why events happened as they did.

### 3. Return to the comparison

Close by returning to the fictional work and the specific resemblance, or end on the last striking historical detail. A difference between the fiction and the history can make a good ending if it adds information.

Do not claim that an author based a work on a historical event unless a source establishes that influence. Otherwise present the connection as a parallel. Do not invent a memory, reading experience, or opinion for Eleanor. Existing examples written by Eleanor contain her own first-person remarks; contributors should leave such remarks for her to add.

## Voice and formatting

- Write in a casual, conversational tone for an intelligent, curious reader. Let the facts supply the sense of wonder.
- Use a plain descriptive title in the file for Eleanor's reference. Write the post itself so it can be copied and posted without that title.
- Use prose paragraphs separated by blank lines. Avoid subheadings, bullet lists, and tables inside the post.
- Keep the whole piece as one continuous post suitable for a Substack Note or a long X post. Do not split it into a numbered thread unless the issue asks for one.
- Avoid hashtags, calls to like or subscribe, and engagement questions.
- Apply the full Humanizer pass to each piece. No em dashes, banned vocabulary, contrast constructions, or fabricated reactions. Score every piece separately and revise any piece below 90.

## Sources

- Verify both the historical account and the details of the fictional work.
- Cite historical claims with inline links on the relevant words, or name the source naturally in the text. Record every opened source in the batch's shared `sources.md`, and identify which numbered pieces use each source.
- Never cite Wikipedia, fabricate a source, bypass a paywall, or contact archives.
- Keep research notes and scoring out of the post itself.

## Files

Save each batch under the slug given in the issue:

```text
projects/<slug>/
  01-<short-title>.md
  02-<short-title>.md
  ...
  10-<short-title>.md
  sources.md
```

Use this layout for each piece:

```markdown
# Plain descriptive title for Eleanor's reference

First paragraph containing the hook.

The real story, in chronological order, with linked sources.

Closing paragraph returning to the fiction or ending on a concrete historical detail.

---

Internal source record: S01, S02.
```

Everything between the title and the horizontal rule is the postable text. Exclude the title and source record when counting words. Submit all ten pieces and `sources.md` in one draft pull request, with a list of the ten titles and word counts and the required coop footer.
