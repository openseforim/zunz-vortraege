# Brief: sentence alignment of one part of Zunz, *Die gottesdienstlichen Vorträge* (Claude Code subagent)

Repo: `C:\Users\ezrab\Ezra Brandt\Claude\judaica\zunz-vortraege`. Run commands from it with `py -3.13 -I`.
Text: Leopold Zunz, German (1892), and its English translation. The source side is GERMAN here: the pieces "H1.." of the dump are German sentences (the letter H is kept from the Hebrew readers). You pair German sentences with the
English sentences that translate them. Do not change any text file; do not commit; no web, no API.

## Step 1: groups (`data/seg/part-NN.align.txt`)

Read `data/seg/part-NN.dump.txt`. Each row `uK` has numbered Hebrew pieces H1.. and English pieces E1...
Write one line per row (all rows of the dump):

    u3: H1=E1 | H2-3=E2 | H4=E3-4

- Groups cover ALL H and ALL E pieces of the row, in order, no gap, no overlap. Each group has >= 1 H and >= 1 E.
- Make groups as small as possible, but the English of a group must translate exactly the Hebrew of that group.
  Where the translator joined, split or moved a clause, merge into a larger group. Never force a wrong 1:1 pair.
- Footnote calls ⟦N⟧ (Hebrew) and {STEM:N} (English) help to match.
- Work row by row; for long rows, write the line as you go. Read the dump in chunks if it is large.

Then run `py -3.13 -I scripts/seg_agent.py check NN`. Fix every ERROR or missing row; run it again until it says
0 missing, 0 with errors. Then run `py -3.13 -I scripts/seg_align.py apply NN`.

## Step 2: oversized pairs (`data/seg/part-NN.refine.txt`)

Run `py -3.13 -I scripts/seg_agent.py refjobs NN`, then read `data/seg/part-NN.refjobs.txt`. Each job J has one
Hebrew passage (few full stops) and its English cut into E1... Write one line per job:

    J1: E1 > first 4-6 Hebrew words | E2-3 > first 4-6 Hebrew words of what E2-3 translates | ...

- E groups cover all E pieces in order. After `>` copy the FIRST 4 to 6 Hebrew words of the Hebrew that the group
  translates, exactly as written (the first group starts at the first Hebrew word). Do not copy ⟦N⟧ or page marks.
- Smallest groups whose Hebrew (from its first words to the next group's first words) is exactly what the English
  translates. Merge where the order changes.

Run `py -3.13 -I scripts/seg_agent.py refapply NN`. Fix failed jobs (usually Hebrew words not copied exactly) and
run it again. Then run `py -3.13 -I scripts/seg_align.py apply NN` once more.

## Report (short)

Rows aligned, pairs (from the last apply line), jobs and extra cuts, any row or job you could not do, and anything odd
in the text (for example English that does not match the Hebrew). Under 150 words.

## Notes on this text

- The pieces are cut at full stops and also at spaced em dashes ` — ` (the author strings clauses with dashes); a piece
  may begin with `—`. Hebrew footnote calls are `⟦N⟧`, English ones `{N}` (same N).
- The English sometimes cuts at a dash inside a quotation where the Hebrew has none: merge those E pieces.
- Do the parts you are given one after the other, the whole procedure for each.

## Notes on Zunz (14-Dec-2026)

- Wherever this brief says "Hebrew", read "German" (the source side). In step 2, after `>` copy the first 4 to 6
  GERMAN words of the passage exactly as written (Latin letters; Hebrew words inside the German also as written).
- The English is a modern rewording: it often cuts one long German sentence into two or three English sentences,
  and sometimes moves a clause. So most groups are "H1=E1-2" or "H2=E3-5"; make a larger group where a clause moved.
- The rows are of two kinds: rows of the text and rows of notes (short references). In a note row the pieces are
  cut at full stops inside references; pair them by the numbers and names, and merge when in doubt.
- The German calls are `⟦p035:a⟧` or `⟦1⟧`, the English calls `{a}`, `{1}`.
- After your last `apply`, run `py -3.13 -I data/work/pairs.py NN`: it lists pairs whose lengths differ much.
  Look at each one and correct the line if the pair is wrong (a long Hebrew quotation with its English gloss is fine).
- **Em dash (14-Dec-2026):** in this reader the pieces are cut only at sentence ends, NOT at a spaced em dash
  (Zunz sets off a clause inside a sentence with dashes; the owner found the cut there wrong). So what this brief
  says above about pieces that begin with `—` does not apply here.
