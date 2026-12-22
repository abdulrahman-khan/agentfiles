---
name: document-transcription-audit
description: Checks a transcription or summary against its source document for anything missed, wrong or invented, then fixes it in place. Use when a document, scan, image or PDF was turned into notes and the result must be trustworthy.
---

# Document transcription audit

The goal is an independent check of the transcription, then corrections in the same file.

## Steps

1. **Extract the source again.**
   Do not trust whatever text the transcription was made from.
   - Word files are zip archives. List every part, then read the document XML, embedded images, comments and footnotes. A text-only copy drops these silently.
   - For images and PDFs, open the real file. Do not audit from an earlier description of it.
2. **Extract formatting too.**
   Read bold and highlight marks from the XML, so a claim like "highlighted in the source" can be proven.
3. **Ask targeted questions about images.**
   Ask numbered yes/no questions about the exact details in doubt.
   A fresh full description misses the same details again.
   For small digits in a dense table, crop tightly around the one cell, enlarge it and ask again.
4. **Get an independent audit.**
   Give a separate agent read-only access and the prompt in [templates/audit-prompt.md](templates/audit-prompt.md).
   It reports and never edits.
5. **Check every finding against the source before applying it.**
   The auditor can be wrong, especially where it had less access than you.
   Sort each finding: real defect, auditor error, or judgment call that needs softer wording.
6. **Fix in place.**
   Use exact text replacements and fail if the text does not match exactly once.
   Do not rewrite the whole file.
7. **Add a short audit note.**
   Record what was checked, the verdict, the kinds of fixes made, and any finding you rejected and why.

## Pitfalls

- Hedged language ("perhaps", "I'm wondering if") is an open question, not a requirement. Search your own text for "must" and "required" and check that the source says so.
- Two documents about the same thing usually differ. Never say they match without comparing them line by line.
- The most useful finding is something present in one source and missing from another.
- Recheck any arithmetic you use as evidence.
- Do not guess who wrote a document from its tone.
- Keep quotes exact, and mark any change to spacing or punctuation.
- A gap in a number sequence does not prove a missing page. Check whether the source skips that number.
- If the transcription feeds generated data, add checks for facts stated twice, such as a declared total against the real count.
- Prove a new check works by feeding it one bad value and confirming it fails.
