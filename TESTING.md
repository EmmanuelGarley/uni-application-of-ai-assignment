# Testing protocol (not yet executed)

Record genuine results; never substitute expected results for observed results.

| Image | Participant | Conditions | Expected faces | Observed faces | Notes |
|---|---|---|---|---|---|
| 1 | A | Frontal / normal lighting | 1 | Pending | |
| 2 | B | Frontal / normal lighting | 1 | Pending | |
| 3 | C | Frontal / normal lighting | 1 | Pending | |

| Spoken reference | Actual transcript | Word error rate |
|---|---|---|
| Hello how are you today | Pending | Pending |
| Artificial intelligence is changing the world | Pending | Pending |
| I am studying software engineering | Pending | Pending |

Capture all inputs using actual browser camera/microphone. Optional extra tests: no face, multiple faces, poor lighting, background noise. WER = (substitutions + deletions + insertions) / reference word count. Normalize case and punctuation consistently.

Store evidence privately. Obtain participant consent. Test service failure and missing input. The automated smoke tests below do not replace assignment testing.

Run `python -m unittest discover -s tests -v`.
