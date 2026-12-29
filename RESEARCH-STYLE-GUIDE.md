# Research style guide

Write biographies and research monographs as long narrative histories, with Ron Chernow's biographies as the model. Read this guide together with [HUMANIZER.md](HUMANIZER.md) and follow [PIPELINE.md](PIPELINE.md). This guide overrides older article conventions in the Humanizer Guidelines where the two differ.

## Document order

1. A plain, descriptive title.
2. The narrative itself, beginning immediately with the opening scene or conflict.
3. The Appendix, containing all reference material.
4. Footnote definitions, placed after the Appendix.

Put nothing before the narrative: no summary box, frontmatter, timeline, contents table, research brief, or explanation of the project. Keep the companion source log in a separate `sources.md` file.

## The opening

Lead with a compelling hook drawn from the evidence. Show the person's grit, the stakes for the people involved, or an ironic turn in the life that the reader will want to understand. For a comparative monograph, open on a specific person, event, or problem within one of the cases.

A good opening for William Yale, for example, establishes that he belonged to the famous Yale family and then, after his family's financial troubles, went to work as an ordinary laborer and oilman. That drop in circumstances gives the reader someone to follow.

Never open with a dry summary of birth dates, jobs, and achievements, and never announce what the article will examine. An opening may use a scene from later in the life. Return to the beginning of the chronology afterward and give the reader a clear signal of the change in time.

## Chronological storytelling

Tell the life or the history in the order it happened, including within paragraphs. Give dates and places when the reader needs them to follow the sequence. If two places or groups act at the same time, finish one thread at a natural point and make the time clear when you switch.

A comparative monograph should still have a clear chronology. Introduce cases in a logical order, follow each one through time, and draw comparisons only when the evidence supports them. Organize by events and developments. Do not march through one source after another.

Use plain, descriptive sentence-style headings that tell the reader what happens in the section, such as "How William Yale lost his family's standing" or "The search for oil in Palestine."

## Reading level and definitions

Write at an eighth-grade reading level. Use familiar words and define specialized terms naturally in the prose the first time they appear. For example: "Socony sent him to the Cushing oil field in Oklahoma as a roustabout, a laborer who cleared sites, hauled machinery, and laid pipe around the wells."

Introduce institutions, laws, religions, military ranks, currencies, and units with enough explanation for a reader who has never studied the subject. Explain what happened behind a named event. If the text mentions the 1911 breakup of Standard Oil, explain how the trust worked, why the government sued, what other companies faced similar cases, and what the breakup changed.

Clear writing can still use compound and complex sentences. Connect related ideas with conjunctions and subordinate clauses, and avoid runs of choppy sentences. Keep each sentence controlled and easy to follow. Do not add a glossary to the top of the document.

## Names and people

Introduce every person with their full name and their relationship to the subject. Disambiguate people who share a name, and people, places, and institutions with similar names. William Yale, his father William Henry Yale, and Yale University must always be distinguishable. After introducing someone, use the same clear name throughout.

## Vivid detail

Keep the specific details that make a historical scene come alive: what people wore, ate, earned, carried, built, saw, and wrote, and how long a journey took. Preserve interesting details from the sources instead of compressing them into a summary.

When a source records a detail that raises a natural question, research the answer. If William Yale enjoyed working in the Oklahoma oil fields, find out how he expressed that and how the work differed from his job in Panama. Explain motives from evidence such as letters and contemporary accounts.

Never invent dialogue, thoughts, weather, sensory details, or scenes. Quote speech only as recorded. Use quotation marks for exact words, and keep direct quotations accurate. Quote sparingly enough to respect copyright, while preserving characteristic wording.

## Historical and social context

Place events within the wider history of the period. Explain the political, economic, religious, and technological conditions that shaped the choices available to people.

Show social class concretely. Compare wages, prices, housing, education, and daily work so the reader can judge how rich or poor someone was. Explain how common an experience was: who could travel in a private railcar, and how everyone else traveled? Use sourced figures where they exist, and give approximate figures only when a source gives them.

Include the perspectives of different groups affected by an event, including workers, women, local populations, and opponents, wherever the sources support them.

## No meta-commentary

Write a normal biography or history. Remove every trace of the drafting and research process from the narrative and the Appendix prose.

- Do not use labels such as "(highlight)", "(book text)", "(Eleanor's highlight)", or "*Interpretation:*".
- Do not write "this article examines", "in this section", or comments about how the research was done.
- Do not cite your own reading notes or annotations. Cite the original book or document.
- Do not rank sources or tell the reader which passage is most interesting.
- Do not invent feelings, opinions, or experiences for Eleanor.

Interpret motives and causes through specific evidence. If sources conflict, look for more evidence before settling for a note about the conflict. When a material disagreement remains, write it into the story naturally, naming the people or documents that disagree: "In his memoir, Yale dated the meeting to October; the embassy's register records it in November." Put the fuller comparison in the Appendix.

## Sources

Build the account on primary sources: letters, diaries, memoirs, official records, treaties, court documents, contemporary newspapers, speeches, and other documents from the period. Use scholarly books and articles from historians to provide context and to find further primary material.

Prefer Library of Congress, National Archives, state and national archives, institutional publications, university libraries, peer-reviewed journals, and reliable books. Semantic Scholar, OpenAlex, PubMed, arXiv, Internet Archive, and other lawful digital collections can help locate material.

- Open and read every source you cite. Search snippets, abstracts, and catalog records can support only what those records themselves say, such as the existence and location of a collection.
- Never fabricate a citation, quotation, page number, URL, date, or source.
- Never cite Wikipedia or other user-edited encyclopedias as evidence. You may use their bibliographies to find better sources, then open and cite those better sources.
- Trace important claims back to the earliest available document. If you read a primary document only as quoted in another work, look for the original. If the original is unavailable, cite the work you actually read and make clear that the passage is quoted there.
- Distinguish contemporary testimony from later memoirs, religious traditions, and legends. For saints and other figures known through later lives, explain when an account was written if that affects what the reader can know.
- Consider who wrote a source, when, and for what purpose. Several books repeating one original account are one witness, and do not count as independent confirmation.
- Cite every factual claim, including dates, numbers, descriptions, and contextual claims. Attach each footnote to the sentence or clause it supports. One footnote may cover several consecutive sentences only when the same source and location support all of them.
- Use public, lawful copies. Do not bypass paywalls, logins, or access controls. Do not contact archives, libraries, authors, or anyone else. Record inaccessible material and continue with available sources.
- For free public-domain ebooks, prefer Standard Ebooks when it has the edition; otherwise use Project Gutenberg or another lawful source.
- Link to the specific document or event page. When citing an event, avoid venue calendars and general event indexes.
- Do not use affiliate links unless Eleanor supplies them.

## Footnotes

Use Markdown footnotes. Number them in order of first appearance and place the marker immediately after the punctuation of the sentence it supports.

```markdown
In 1911, the Supreme Court ordered the breakup of Standard Oil.[^1]

[^1]: Ron Chernow, *Titan: The Life of John D. Rockefeller, Sr.* (New York: Random House, 1998), p. [page]. [S03 in sources.md](sources.md#s03)
```

The example above shows only the syntax; replace every placeholder with verified information before submitting, and include a public URL whenever one exists.

A footnote contains:

- Author or issuing institution.
- Title of the document or work, and the larger publication if relevant.
- Date of writing or publication.
- Edition, archive collection, or publisher when needed to identify it.
- Page, folio, chapter, letter number, or section.
- A clickable public URL to the source, or an archival identifier for a printed source.
- A link to the matching entry in `sources.md`.

After the first full citation, use a shortened form with the author, short title, and location, and keep the link to the source entry. Describe the source itself; never add notes about your workflow.

## Appendix

Put all reference apparatus under a single `## Appendix` heading at the end of the narrative. Use these subsections:

### At a glance

A compact summary of the person or subject: full name and aliases, dates, places, occupations, major organizations, and the scope of the monograph.

### Timeline

A chronological table with the date, the event, and a footnote or source link for every entry. Mark approximate or disputed dates as such.

### Source disagreements

| Question | First account and source | Other accounts and sources | Assessment |
| --- | --- | --- | --- |
| The specific disputed point | What one source says, with citation | What the others say, with citations | Which account the narrative follows and why, or that the question remains unresolved |

### Archives guide

List the archives and collections relevant to the subject. For each, give the institution, collection name and identifier, a public link to the finding aid, the kinds of material held, and whether you read digitized material or only the finding aid.

### Documents that would change the account

Name specific documents, letters, records, or discoveries that would confirm, revise, or overturn the main conclusions, and state exactly what each would change.

### Open questions

List the questions from the brief and from your research that remain unanswered. Give the specific reason for each: conflicting sources, a thin record, a paywall, an inaccessible archive, unreadable text, or an uncertain date or attribution.

An optional **Further reading** section may follow. Include only particularly useful works that extend beyond the scope of the narrative, each with a short note on why to read it. Do not repeat the list of cited sources there.

## Companion `sources.md`

Record every source actually opened during the research, including sources that were read and ultimately not cited. Separate books, articles, primary documents, and finding aids as useful, or use one numbered sequence.

Use this format for each entry:

```markdown
# Sources

## Opened sources

### S01

- **Citation:** Author. *Title*. Publisher, year.
- **Link:** https://example.org/document
- **Type:** Primary document, scholarly work, book, journalism, or finding aid.
- **Accessed:** YYYY-MM-DD
- **Status:** Opened.
- **Read:** Full text, or the specific pages and chapters read.
- **Supports:** The events and claims taken from this source, with page references.
- **Notes:** Authorship, date of composition, dependencies on other sources, transcription or OCR problems, and conflicts with other evidence.

## Located but not read

### U01

- **Citation:** Author. *Title*. Publisher, year.
- **Link or location:** Public catalog or finding-aid URL.
- **Status:** Abstract or catalog only, or not opened.
- **Notes:** Why it could not be read and which question it might answer.
```

These entries are templates; replace all sample content. Give each source a unique, stable identifier. Keep Wikipedia out of `sources.md` citations; if you opened it only to find other references, you do not need to list it as a source.

Keep source extracts to short quotations needed to verify claims. Do not upload complete copyrighted books or articles to this public repository.
