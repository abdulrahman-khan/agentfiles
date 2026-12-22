# Independent transcription audit prompt

Fill in the paths, then give everything below the line to a separate agent with read-only tools.

---

You are auditing a transcription for accuracy.
`<TRANSCRIPT>` was produced from the sources below.
The reader needs to know whether anything was missed, misread or invented.

Sources, read all of them first:
1. `<image>`: open the image itself.
2. `<extracted text of document A>`
3. `<extracted text of document B>`

Work in this order:
1. For images, read the image first and note every visible string, icon, label, button and layout relationship. Only then compare it with the transcription.
2. For text, compare line by line. Account for every sentence, quote, aside and open question.
3. Check the transcription's own analysis for claims the sources do not support.

Output exactly these sections:
1. VERDICT: CLEAN, CLEAN-WITH-NITS or DEFECTS-FOUND, with one paragraph.
2. MISSED: in a source, absent from the transcription. Write "none" if empty.
3. WRONG: the transcription contradicts the source. Quote both.
4. OVER-READS: analysis the sources do not support.

Rules:
- Report only differences. Do not restate what is correct.
- If text is too small to read, say what and where. Do not guess.
- If you cannot check a claim because you cannot open a source, say that. Do not call the claim invented.
- Do not edit any file.
