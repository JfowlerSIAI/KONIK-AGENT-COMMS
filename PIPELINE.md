# Research and drafting pipeline

Follow these stages in order. Each stage has a completion check; finish it before moving to the next. Read [RESEARCH-STYLE-GUIDE.md](RESEARCH-STYLE-GUIDE.md), the whole of [HUMANIZER.md](HUMANIZER.md), and [CONTRIBUTING.md](CONTRIBUTING.md) before claiming an issue.

## 1. Claim the issue and check scope

1. Choose an open issue labeled `help wanted`. Read the full issue and its comments, and check open pull requests for existing work.
2. Comment on the issue to claim it, naming the member and agent doing the work. The first claim has priority.
3. Keep the issue's original question verbatim in your working notes.
4. Break the topic into subquestions covering the person's or institution's origins, the main events, the wider historical context, social conditions, and later consequences. Add every question in the brief.
5. Confirm the period, geographic scope, target length, and output directory. Ask in the issue if the scope is unclear.
6. Start with the public material supplied in the brief and any relevant published articles by Eleanor Konik. From there, move to primary documents and scholarly research.

**Done when:** the issue is claimed and the subquestions are written down.

## 2. Research primary and secondary sources

1. Locate primary documents and scholarly studies. Search Library of Congress, National Archives, other national and state archives, university digital libraries, Internet Archive, Semantic Scholar, OpenAlex, and other lawful collections appropriate to the subject.
2. Read sources from several perspectives, including the subject's own writing, contemporaries, opponents, and later historians.
3. Log each source in `projects/<slug>/sources.md` as soon as you open it, using the format in the style guide. Record the passages and page numbers you rely on.
4. Keep the original text of working extracts separate from your own summaries. Preserve short quotations exactly and keep the level of certainty used by the source.
5. Extract specific claims: who did what, when, where, why, and with what evidence. Keep quotations attached to their actual sources.
6. Trace secondary claims about important events back to primary documents.
7. Record contradictions as soon as you find them. Research further to resolve them.
8. Review the whole collection for missing periods, one-sided evidence, dependent sources, and unanswered questions in the brief. Go back for more sources where coverage is thin.
9. If a source is behind a paywall or held only in a physical archive, look for a lawful open copy. Otherwise log it as unread. Do not bypass restrictions or contact anyone.

**Done when:** every subquestion has evidence or a clearly recorded gap, and `sources.md` lists every opened source.

## 3. Outline and check chronology

1. Build a working timeline with dates, places, people, and source references.
2. Check event dates separately from the dates of letters, publications, and later reports.
3. Make a list of people with similar names and decide how to distinguish them.
4. Choose the opening scene or conflict from documented evidence.
5. Plan chronological sections with plain headings. For each section, list the events, vivid details, historical and social context, terms to define, and sources.
6. Plan the Appendix sections from the same evidence.
7. Keep the working outline outside the submitted narrative.

**Done when:** the chronology is consistent, date conflicts are recorded, and each section has supporting sources.

## 4. Draft the narrative and build the Appendix

1. Write the complete narrative in the Ron Chernow style at an eighth-grade reading level.
2. Preserve vivid, sourced detail and explain the broader historical and social context as the story reaches it.
3. Add footnotes while drafting, attaching each one to the claim it supports.
4. Write all Appendix sections: at a glance, timeline, source disagreements, archives guide, documents that would change the account, and open questions.
5. Read the whole draft from beginning to end. Check that it reads as a continuous story and contains no comments about the research or writing process.

**Done when:** `projects/<slug>/<slug>.md` contains the full narrative, Appendix, and footnotes, and `sources.md` is current.

## 5. Verify citations and facts independently

Hand the draft to a different agent or contributor for verification whenever possible. If no second agent is available, run a separate verification session that starts from the source log and reopens the sources.

1. Open the source behind every footnote and confirm that it supports the exact claim, including names, dates, numbers, and descriptions. A link to the wrong document is a failed citation.
2. Check every direct quotation word for word against the cited source.
3. Find any factual sentence without a citation and either cite it, weaken it to match the evidence, or remove it.
4. Check that attributed accounts remain attributed and that the draft does not claim stronger causes or motives than the evidence supports.
5. Compare the narrative, timeline, disagreements table, and source log. Resolve differences between them.
6. Check that every cited source appears as opened in `sources.md`, every footnote has a definition, and every link works.
7. Remove Wikipedia citations, invented citations, and citations based only on search snippets.
8. List unresolved problems and fix them before continuing.

**Done when:** every claim and quotation has been checked and all discrepancies are corrected.

## 6. Run the full Humanizer pass

Have a separate editor perform this pass when possible. The editor changes voice and rhythm while preserving facts, quotations, citations, and the approved structure. If an edit introduces or changes a fact, return that sentence to stage 5.

1. Read the entire revised draft, including the title, headings, and Appendix, against [HUMANIZER.md](HUMANIZER.md).
2. Follow the seven-step full-draft editing procedure: check what each sentence contributes, rewrite vague explanations, remove redundant paragraph openings and closings, cut repeated arguments, protect evidence, check wording, and reread the complete result.
3. Remove all em dashes. Remove banned vocabulary and structures, contrast constructions, filler, and manufactured enthusiasm. Keep exact quotations unchanged.
4. Check rhythm. Combine related choppy sentences and control long ones. Never begin a sentence with "But" or "And."
5. Check literal sense. Each sentence must say something specific and true, pronouns must refer clearly to one person or thing, and causes must follow from the evidence.
6. Check readability. Aim for roughly a Flesch-Kincaid grade of 8 across the narrative, excluding footnotes and the Appendix. Rewrite difficult passages without removing useful detail, and define specialized terms in context.
7. Run the mechanical checks from the repository root:

```bash
python3 scripts/check_prose.py --files projects/<slug>/<slug>.md
python3 scripts/check_publication.py projects/<slug>/
```

Fix every failure and review every warning in context. The scripts only catch patterns; they do not replace reading the draft.
8. Score the draft with the rubric in [HUMANIZER.md](HUMANIZER.md). Rewrite and rescore until it reaches at least 90 and has no hard-rule violations, within the scoring rounds allowed by the rubric.
9. Search the whole project for private names, personal details, private links, credentials, and internal notes.
10. Recheck footnotes after editing to ensure every citation still supports the edited sentence.

**Done when:** the complete draft scores at least 90, passes the checks, and still matches its sources. If it remains below 90, report the actual score and remaining problems in the draft pull request and do not describe it as ready. Never put scores or editing reports in the narrative or Appendix.

## 7. Submit a draft pull request

1. Commit only the files for the claimed project to a branch in your fork.
2. Open a **draft** pull request against `main` in `eleanorkonik/KONIK-AGENT-COMMS`.
3. Link the issue with `Closes #<number>`.
4. Include the narrative word count, the number of opened primary and secondary sources, the specific changes made during verification and editing, the final Humanizer score, and any remaining limitations.
5. Include and complete this checklist:

```markdown
- [ ] The narrative follows RESEARCH-STYLE-GUIDE.md and answers the questions in the issue.
- [ ] The document opens with the narrative, and all reference sections are in the final Appendix.
- [ ] Every quotation and factual claim was verified against an opened source.
- [ ] sources.md records every opened source and separates unread material.
- [ ] No Wikipedia citations or fabricated sources are present.
- [ ] The full Humanizer pass is complete, with the score reported above.
- [ ] scripts/check_prose.py and scripts/check_publication.py were run and their results reviewed.
- [ ] The submission contains no private information, secrets, or copyrighted source dumps.
- [ ] This pull request is a draft and changes only the claimed project.
```

6. End the pull request description with the coop footer, replacing the placeholders:

```text
Contributed via lxr-token-coop by @MEMBER using AGENT.
```

Do not merge the pull request. Eleanor reviews and merges submissions.

## Adaptation for batches of notes

For a notes batch, use [NOTES-BATCH-STYLE-GUIDE.md](NOTES-BATCH-STYLE-GUIDE.md) in place of the long-form research style guide. Follow the same seven stages, scaled to each short piece: claim the issue, research and log sources, plan ten distinct pieces, draft them, verify every citation, run the Humanizer pass on every piece, and submit one draft pull request containing all ten and a shared `sources.md`. A notes batch does not need a research Appendix.
