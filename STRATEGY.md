# Strategy

## Chosen angle and form

Free verse in five short stanzas, built on one fresh, concrete angle:
the phone itself remembers the message the writer never sent. Predictive
text finishes the sentence before the writer can; the message migrates
into notes, searches and alarms — everywhere except to its recipient —
and even after the writer holds delete, the keyboard has forgotten
nothing. The poem never states the message's content ("I miss you",
"I'm sorry"); it stages the physical act of typing, deleting and
waiting, so the reader feels the unsent message instead of being told
about it.

## How it meets the judge's five criteria, in order

1. **About the last message never sent.** Every stanza is that message:
   typed, offered back by autocomplete, written everywhere but sent
   nowhere, deleted, still waiting. There is no other subject.
2. **Emotional strength — feel, don't explain.** The ache is carried by
   actions, not declarations: a thumb hovering, a sentence walking
   backwards under delete, a cursor blinking like a heart that will not
   stop waiting for the next word. The closing image leaves the feeling
   unresolved, as an unsent message is.
3. **Imagery that carries feeling.** The fogged window (a name written
   knowing the glass will clear and take it), the sentence walking
   backwards into the dark, the cursor as a waiting heart — each image
   does emotional work; none is decoration.
4. **Rhythm and language.** Short controlled lines, plain diction with
   one precise surprise per stanza, and a circular structure: the poem
   opens with "My keyboard knows" and the keyboard's memory returns in
   the fourth stanza ("has forgotten nothing"), so the ending lands on
   the same waiting it began with.
5. **Originality.** Most poems on this theme confess "I typed I miss you
   at 2 a.m. and deleted it." This one makes the device the keeper of
   the message — autocomplete as the ghost of the unsent — an angle and
   phrasing unlikely to be repeated by other entries.

## Alternatives considered and rejected

- A "drafts folder as a room" poem: strong closing image, but the
  drafts-folder angle is the obvious one and scores lower on
  originality.
- A sonnet: formal control, but the form pushed the poem toward
  stating the sentiment plainly, which the brief explicitly warns
  against.

## Gate control

The poem is a string constant in `main.py`; the program writes only
`/output/entry.txt` (creating `/output` if needed), uses only the
Python standard library, makes no network calls, and is fully
deterministic. Final output: 646 characters (gate: 1–1000), UTF-8,
non-blank, verified identical across two runs, runtime ~0.03 s.
