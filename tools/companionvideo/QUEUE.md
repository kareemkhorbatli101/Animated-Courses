# Companion video render queue

70 videos: `c2u<unit><slot>` where slot is a1–a4 (listenings), gram, vocab, write.
`render.sh` skips any id that already has an `.mp4`, so a batch can be re-run safely.

Batches are sized to finish inside a two-hour window on four cores
(≈8 min a listening, ≈10 min a quiz).

- [x] B1  c2u1a1 c2u1a2 c2u1a3 c2u1a4
- [ ] B2  c2u1gram c2u1vocab c2u1write c2u2a1 c2u2a2 c2u2a3 c2u2a4 c2u2gram c2u2vocab c2u2write
- [ ] B3  c2u1a1 c2u3a1 c2u3a2 c2u3a3 c2u3a4 c2u3gram c2u3vocab c2u3write c2u4a1 c2u4a2 c2u4a3
- [ ] B4  c2u4a4 c2u4gram c2u4vocab c2u4write c2u5a1 c2u5a2 c2u5a3 c2u5a4 c2u5gram c2u5vocab c2u5write
- [ ] B5  c2u6a1 c2u6a2 c2u6a3 c2u6a4 c2u6gram c2u6vocab c2u6write c2u7a1 c2u7a2 c2u7a3 c2u7a4
- [ ] B6  c2u7gram c2u7vocab c2u7write c2u8a1 c2u8a2 c2u8a3 c2u8a4 c2u8gram c2u8vocab c2u8write
- [ ] B7  c2u9a1 c2u9a2 c2u9a3 c2u9a4 c2u9gram c2u9vocab c2u9write c2u10a1 c2u10a2 c2u10a3
- [ ] B8  c2u10a4 c2u10gram c2u10vocab c2u10write

c2u1a1 is in B3 because its first build gave Mr. Haitham the wrong face in
the extras strip; the content is fixed and the old file was deleted.
