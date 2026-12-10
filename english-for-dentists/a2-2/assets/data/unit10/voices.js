/* Unit 10 — device-voice casting. This course ships ZERO recordings (free-first):
   each role is a device-voice PROFILE {v, rate, pitch}, and the patched DENT.say
   speaks it on the learner's own machine. Only the roles this unit actually
   speaks are shipped: course, daniel, leila, narrator, nilsen, patient, rahman. */
DENT.voices({
 "course": {
  "v": "f",
  "rate": 1.0,
  "pitch": 1.0
 },
 "daniel": {
  "v": "m",
  "rate": 1.04,
  "pitch": 1.04
 },
 "leila": {
  "v": "f",
  "rate": 1.02,
  "pitch": 1.12
 },
 "narrator": {
  "v": "f",
  "rate": 1.0,
  "pitch": 1.0
 },
 "nilsen": {
  "v": "f",
  "rate": 0.97,
  "pitch": 1.02
 },
 "patient": {
  "v": "f",
  "rate": 0.94,
  "pitch": 0.88
 },
 "rahman": {
  "v": "m",
  "rate": 0.95,
  "pitch": 0.94
 }
});
