# Chapter 9 — Edge hardware

> **Volume:** SIE 613 — Deployment Topologies: Local, Hybrid and External Inference
> **Unit:** 9 of 12 · **Learning outcomes addressed:** LO1, LO4, LO6
> **Status:** draft, 2026-12-11

The previous unit established what a platform model imposes on an application.
This one sits below it, at the layer where the physical device imposes its own
constraints whatever model is loaded: the backend that executes the phase, the
thermal envelope the enclosure allows, the current the rail can supply, and the
capture device that produces the input in the first place. Two of those are
measurable and routinely unmeasured; the third is a procurement decision taken
before anyone writes code; the fourth sets a ceiling on accuracy that no model
improvement raises. By the end of the chapter the reader can specify an edge
endpoint as a capture chain with an envelope rather than as a device with a
model, measure sustained throughput and thermal state at the installed site
rather than on a bench, budget peak and duty-cycle current against a supply,
design a degraded mode for a throttled device rather than only for a dead one,
and locate whether an error originated at capture, in transport or at
inference.

## 9.1 What the device imposes before a model is chosen

```yaml
id: SIE613-09-01
title: What the device imposes before a model is chosen
reading_minutes: 8
with_questions: 13
prerequisites: [SIE613-08-01, SIE613-02-01]
cases: [CASE-npu-stagelevel (P1), CASE-npu-phasesplit (P1), CASE-pi5-pose-thermal (P1), CASE-copilotplus-threshold (T1), CASE-sm-util-caution (P1)]
artefact: ART-613-09-A
outcome: LO1
durability: perishable-24m
review_by: 2028-12
```

An edge device is usually procured on two numbers: an arithmetic rate for its
accelerator and a quantity of memory. Neither is a throughput, and the gap
between them and delivered work is not a margin to be trimmed but a
configuration space whose span is larger than the span between model
generations.

Start with the component that executes the work. A 2026 cross-layer measurement
of mobile inference across five frameworks and three execution backends — host
processor, graphics processor and dedicated accelerator — reports that which
backend is efficient depends on the inference phase, and that results move
materially with thread configuration, accelerator sleep latency and host
polling intervals [C, 2026, preprint, primary not retrieved]. A second 2026
study, stage-level on one named flagship system-on-chip, measures per-call
overhead of roughly 8 to 22 times operator execution time for lightweight
operators and a cross-backend fallback penalty of about 1.5 times, which
together erode the accelerator's advantage [C, 2026, preprint, primary not
retrieved]. Two groups, two methods, the same direction: the unit named in a
procurement document may not be the unit that executes the phase the user waits
on. Two attestations are two attestations and not a rate.

The configuration span is now measurable on commodity hardware. A 2026
peer-reviewed study ran 135 configurations of a pose-estimation task on one
single-board computer — three model families, five scales, three export formats
and three input resolutions — and reports per-frame latency from about 8
milliseconds for the smallest model at the lowest resolution to roughly 1,350
milliseconds for the largest at the highest, with one runtime giving 2.1 to 4.3
times the throughput of another on the same board and the same weights
[B, 2026, peer-reviewed, one board, n=135 configurations, each a single
sequential run]. The ratio between the fastest and slowest configuration on one
unchanged device is around 170. No model-selection decision in this volume has
that leverage. The practical consequence is that a device deployment's first
deliverable is a configuration declaration — board, runtime, export format,
input resolution, thread count — and that a figure quoted without one is a
figure about an unnamed machine.

The certification route does not close this. The published hardware floor for
one vendor's certified class of personal computer states an accelerator rate,
a memory quantity and a storage quantity, and names no workload, precision,
sequence length, duty cycle, ambient envelope or enclosure
[A, 2026-12-11, published vendor certification terms as documentation of the
threshold; D for any performance claim]. The omission that matters for this chapter is the last
two. A certified machine is certified as a machine, not as a machine mounted
behind a panel in a corridor, and nothing in the specification distinguishes
them. Unit 8 took that document for what the threshold does not state about the
workload; the point here is narrower and physical, that the same threshold is
silent about the installation.

Nor does instrumentation close it by itself. A profiling analysis argues that a
single compute-occupancy percentage misleads for inference workloads, because a
device can register as busy for reasons that do not bound the phase the caller
is waiting on [C, 2026, preprint, primary not retrieved]. On an edge device the
same objection applies to every scalar a monitoring agent can cheaply collect.
Occupancy, average frequency and mean temperature are all available and none of
them is the quantity a deployment needs, which is delivered work per unit time
in the plateau state at the installed site.

Three properties therefore have to be recorded before any model question is
opened: which backend executes which phase, what artefact that backend accepts,
and what the device's other software is doing while the function runs. The
third is the one teams discover late. A kiosk also renders a browser, drives a
touchscreen, holds a camera pipeline open and runs an endpoint-management
agent, and the inference function is the last tenant to arrive and the first to
be starved. The determinism boundary and its six cells
(deterministic–probabilistic against read–propose–write) are a Grade C
framework, but the placement question they force is the right one at this
layer: a function in the propose cell can be starved and the record survives,
while a function wired to a write path cannot, and the device's resource
contention is therefore an authority question as much as a performance one.

### Questions

1. **(applied)** On LEDGERWORKS, take goods-receipt capture at a warehouse
   door and write the configuration declaration for the device you would
   propose: board, accelerator, runtime, export format, input resolution,
   thread configuration, and the other software resident on the unit. State
   which backend you expect to execute each inference phase and how you would
   check it rather than assume it.
2. **(evidence drill)** A supplier quotes "38 frames per second" for a detection
   model on their edge unit. List the conditions that figure must carry before
   it can enter a decision record, and state the grade you would give it with
   each condition missing in turn.
3. **(case extension)** The 135-configuration study found a 170-fold latency
   span on one board. Take the same span and assume the deployment's accuracy
   requirement rules out every configuration below a given resolution. Describe
   what that does to the procurement decision, and what measurement you now
   need that the study does not supply.

## 9.2 The thermal budget, and the machine the benchmark measured

```yaml
id: SIE613-09-02
title: "The thermal budget, and the machine the benchmark measured"
reading_minutes: 9
with_questions: 14
prerequisites: [SIE613-09-01]
cases: [CASE-rpi-thermal-power (T1), CASE-pi5-pose-thermal (P1), CASE-jetson-uav-thermal (P1), CASE-therme-throttle (P1), CASE-mobile-cots (P1), CASE-melt-sustained (P1), CASE-edge-sustained (P1, grading reference, not a placement)]
artefact: ART-613-09-B
outcome: LO4
durability: durable
review_by: 2029-12
```

A thermal budget is the one edge constraint with a documented mechanism, a
documented threshold and a published measurement, which makes it the place to
teach how the three come apart.

The mechanism is published by the vendor. One single-board computer's
documentation states that its system-on-chip has an internal temperature sensor
polled to keep the temperature below a limit "which we define as 85°C on all
models", settable lower but not higher; that "When the core temperature is
between 80°C and 85°C, the Arm cores will be progressively throttled back";
and that at 85°C the graphics core is throttled too
[A, 2026-12-11, published vendor documentation as documentation of the
documented behaviour]. An earlier model added a soft limit, default 60°C, that drops the
clock from 1.4 GHz to 1.2 GHz, and the documentation gives the reason in a
sentence this chapter could not improve on: "we trade a short period at 1.4 GHz
for a longer period at 1.2 GHz." That is the peak-against-plateau trade written
by the people who implemented it. Its corollary is also documented: the next
model has no soft limit defined, so two boards from one family differ in
whether they sprint.

The published measurement is newer and narrower than it looks. The
135-configuration study above logged on-chip temperature and the firmware
throttling flag with the vendor's own tool, on the board's integrated fan with
no external cooling, and states that "All measurements were performed at a
laboratory ambient temperature of approximately 21 °C". Its highest
instantaneous reading across all 135 runs was 77.4°C, and "The firmware
thermal-throttling flag was not raised in any of the 135 configurations"
[B, 2026, peer-reviewed, one board, ambient 21°C stated]. Read with the
vendor's thresholds, that result is 2.6°C of headroom to the documented onset
of core throttling, measured in a 21°C room on a fan-cooled open board running
each configuration once. The authors say what follows, and say it themselves:
the result "does not rule out throttling under longer, back-to-back continuous
operation", and the between-run variance "has not been characterized". A
deployment in an unventilated enclosure in a 28°C room is not that machine, and
the published figure does not describe it.

What throttling then costs is measured elsewhere, on a different device and
less carefully. A 2026 peer-reviewed detection framework on a named edge module
reports that "Sustained operation beyond 30 min triggers thermal throttling that
reduces FPS by 8–12%", and its results table carries a cold-start figure of
39.2 frames per second against a thermally stable 36.1
[C, 2026, peer-reviewed venue; cooling configuration, thermal-test duration and
run-time ambient unreported]. Three things about that pair are worth more than
the number. The thermally stable figure appears only in the table and not in the
prose, so a reader taking the paper's own headline takes the cold figure. The
table's pair yields 7.9%, marginally below the 8–12% range the discussion
states, and nothing reconciles them. And the authors concede the gap in their
own voice: the throttling they observed "exposes a practical deployment
challenge we inadequately addressed". The honest use of this case is as the
shape of the effect and as an instance of how the effect is reported, not as a
coefficient.

Onset is attested across device classes. A 2026 study of predictive thermal
management on constrained edge systems-on-chip reports time to first token
reaching 2.43 times its baseline after prolonged throttling, which is the
latency expression of the same mechanism [C, 2026, preprint, primary not
retrieved]. A 2024 handset study reports that only a few consecutive inference
runs suffice to trigger frequency reduction [C, 2024, preprint, primary not
retrieved]; a 2024 mobile framework defines sustained performance as a device's
ability to offer the same performance throughout the runtime of multiple
requests and finds continuous execution of a 3-billion-parameter model elusive
on one handset [C, 2024, preprint, primary not retrieved]. The two 2024 results
are carried as structural: thermal mass, enclosure and a frequency governor are
properties of a physical object, not of a model generation, and they sit beside
2026 material in this section rather than alone.

The field's figures disagree, and the reason is the window. One study finds no
throttling because each run was short and the room was cool; another finds
throttling after thirty minutes because it ran for longer in a warmer place.
Neither is wrong and neither transfers. The volume's specification cites a 2026
sustained-load comparison here; its primary could not be opened on any route
tried in this run and two renderings of it disagree about the headline
degradation, so no figure from it is asserted anywhere in this chapter and the
disagreement is recorded instead. A number this run cannot trace to a source's
own prose is not cited as one.

What a deployment needs is therefore not in the literature and has to be
produced: the plateau throughput of this configuration, in this enclosure, at
the ambient temperature this room reaches in August, over the longest
continuous duty period the function will see. The measurement protocol in this
chapter's artefacts does exactly that, and reports time-to-plateau and the
plateau-to-peak ratio alongside the figure, because a single number with no
window is the defect this section is about.

### Questions

1. **(applied)** On MERIDIAN, take gate-side attendance capture at the start of
   the school day — a thirty-minute burst, twice daily, in a glass-sided
   entrance hall. Design the thermal measurement you would run at the installed
   site, state the instrumentation and the ambient conditions you would record,
   and state in advance what result would disqualify the enclosure.
2. **(discussion)** Two studies of edge inference reach opposite conclusions
   about thermal throttling. One logs no throttling event across 135 runs at
   21°C; the other reports 8–12% sustained loss after thirty minutes. The field
   has no agreed definition of a sustained-load window. Argue what the
   definition should be, and say what it would cost to make it comparable
   across device classes.
3. **(evidence drill)** A supplier's datasheet states an operating range to
   50°C ambient and a throughput figure on the same page. Explain why the two
   numbers cannot be read together, and name the measurement that would join
   them.

## 9.3 Power, duty cycle, and the degraded mode that is not an outage

```yaml
id: SIE613-09-03
title: Power, duty cycle, and the degraded mode that is not an outage
reading_minutes: 8
with_questions: 13
prerequisites: [SIE613-09-02, SIE613-07-03]
cases: [CASE-rpi-thermal-power (T1), CASE-jetson-uav-thermal (P1), CASE-sp80053-contingency (S1), CASE-sp80053b-baselines (S1), CASE-edge-power-arithmetic (P5, constructed)]
artefact: ART-613-09-B
outcome: LO4
durability: durable
review_by: 2029-12
```

Power at the edge is an engineering constraint with a procurement consequence,
and the consequence arrives before the engineering does: somebody chooses a
supply, a cable and a mounting position, and the inference function inherits
all three.

The vendor documentation read for this chapter states the rail before it states
the device. All models of one single-board family require a 5.1 V supply; the
current recommendation rises by model to 5.0 A for the current one, whose
typical bare-board active consumption is given as 800 mA
[A, 2026-12-11, published vendor documentation]. The coupling that catches
deployments is on the same page. Downstream USB peripherals are limited to 600
mA unless the supply can deliver 5 A at +5 V, at which point they may draw 1.6
A; the camera module is listed at 250 mA, the case fan at 60 mA, the combined
general-purpose pins at a 50 mA maximum. The fan connector "pulls from the same
current limit as USB peripherals". So the cooling that section 9.2 requires, the
camera that section 9.4 requires and the scanner on the front of the enclosure
are all drawing from one budget, and the budget is set by the choice of plug.

Power over Ethernet looks like the answer for a wall-mounted unit and changes
the shape of the problem rather than removing it. The same documentation records
that one model's Ethernet jack is PoE+ capable to IEEE 802.3at-2009 and two
earlier ones PoE capable to IEEE 802.3af-2003, and that every model needs an
additional board to draw power through the port at all. The per-class power
available at the powered device is specified in the IEEE text, which was not
opened in this session, so no wattage is quoted here: the budget has to be read
from the standard and the adapter's own datasheet, and a design that assumes
"Ethernet powers it" has assumed a number nobody has written down.

Undervoltage is where a power fault presents as something else. The
documentation records detection circuitry that logs an entry when the supply
drops below 4.63 V, and states that "Low quality power supplies can corrupt
storage or cause unpredictable behaviour". The first symptom of an inadequate
cable is therefore a corrupt file or an unexplained restart, diagnosed as a
software defect. The measurement point compounds it: the on-board controller
"can measure the supply voltage" but, the documentation says, "You can't see USB
current or anything else connected directly to 5V, because this bypasses the
PMIC". A capture station's true draw is not visible to the device's own
telemetry and has to be measured at the socket. The vendor's own workload
current table, to its credit, states its conditions — an operating-system image
current as of February 2016, or June 2019 for the later board, "at room
temperature", with a monitor, keyboard and mouse attached, and excluding
additional USB devices. Those conditions are what make the figures usable and
also what make them inapplicable: they describe a desktop in 2016, not a
capture station in 2026.

The failure mode this produces is an impairment. Unit 7 established that 82% of
consequential events in the measured cohort were impairments rather than
outages, and a throttled or current-starved device is exactly that: the
detection framework of section 9.2 lost 8–12% of sustained throughput with
nothing erroring and no event raised
[C, 2026, peer-reviewed venue; conditions unreported]. A design whose only
degraded mode is "the device is down" has no state for the common case, and the
enumeration discipline of unit 7 has to be extended to a throttled device, a
device on a restricted supply and a device whose capture peripheral has been
starved.

The standards catalogue has the right concept and nobody is held to it. Control
CP-12, Safe Mode, requires a system to "enter a safe mode of operation" on
defined conditions, and its guidance states that restriction "includes allowing
only selected functions to execute that can be carried out under limited power
or with reduced communications bandwidth"
[A, 2026-10-22, SP 800-53 rev 5.2.0, CP-12, parsed from the catalogue
distribution]. That is a degraded mode written for limited power. But the three
published baseline profiles of the companion publication, resolved at the same
version and running 149, 287 and 370 controls by impact level, contain **neither
CP-12 nor CP-13 nor SI-17 at any level** [A, 2026-10-22, SP 800-53B rev 5.2.0,
three resolved baseline profiles read at source]. Safe mode, alternative
mechanisms and fail-safe procedure are reached only by tailoring. Citing the
control is not citing an obligation, and on this control set the obvious reading
flatters the design.

### Questions

1. **(applied)** On LEDGERWORKS, specify the power budget for a warehouse
   capture station: board, cooling, camera or scanner, screen and network
   adapter, with peak and duty-cycle current for each, the supply you would
   buy, and the headroom left. State where you would measure actual draw and
   why the device's own telemetry is not that place.
2. **(judgement drill)** A clinic wants twelve corridor terminals powered over
   Ethernet from one switch, and the existing switch's power budget covers ten
   at the class the adapters need. The options are a new switch, local supplies
   at two positions, or a reduced duty cycle on all twelve. Decide, state the
   evidence you would need for each, and name the failure each option makes
   more likely.
3. **(evidence drill)** A design document cites the vendor's own current table
   for its power budget. Grade that use of the figures, name the conditions the
   table states, and say which of them the warehouse deployment reproduces.

## 9.4 Optical and coded capture: the ceiling no model raises

```yaml
id: SIE613-09-04
title: "Optical and coded capture: the ceiling no model raises"
reading_minutes: 9
with_questions: 14
prerequisites: [SIE613-09-01, SIE613-08-04]
cases: [CASE-bcma-london (P1), CASE-dr-screen-india (P1), CASE-ico-chelmer (F1)]
artefact: ART-613-09-C
outcome: LO4
durability: durable
review_by: 2029-12
```

The capture device sets a ceiling on achievable accuracy, and no model
improvement raises it. The evidence for that proposition is not in the machine
learning literature, because the failures happen before any model is reached:
the symbol is unreadable, the frame is blurred, the subject is absent.

The clearest measured instance is barcode capture in a records system that has
no model in it at all. A retrospective study of 613,868 medication
administrations across the wards of one London hospital trust, with clinical
observation alongside, reports that medication scanning rates per ward ranged
from 5.6% to 67% and patient scanning rates from 4.6% to 89%
[B, 2019–2020, peer-reviewed, one NHS trust, n=613,868 administrations]. The
recorded reasons are the point. "Barcode unreadable" accounted for 25%, 75%,
44%, 67% and 57% of medication non-scans across the five wards studied, and the
observers recorded the system "being unable to recognise medication barcodes"
and "medications without barcodes (eg, out of boxes)" among the barriers. A
deterministic identity check, correctly specified and correctly implemented,
was bypassed in most administrations on several wards, with an unreadable or
absent symbol the largest single recorded reason on four of the five. No
downstream component could have repaired that, and nothing about the software
was at fault.

Optical capture of a subject rather than a symbol gives the same result with a
sharper measurement. A registered pragmatic study of diabetic retinopathy
screening in Punjab, conducted February 2023 to January 2024, screened 600
people in three arms. In the arm run at a health and wellness centre, where
"darkroom conditions were optimised by covering the windows", 8.3% of eyes were
ungradable; in the arm where "smartphone-based imaging was performed in dimly
lit areas of participants' households" with an offline grader on the device,
38% were [B, 2023–2024, peer-reviewed, registered, n=600, three arms].
The comparison is confounded and the authors say so: the arms differ in camera,
in setting and in who or what graded the images, and they state that the arms
were not compared head to head. That is the honest reading, and it is still the
most informative pairing in the literature, because the authors attribute the
difference to uncontrolled environmental conditions, to daylight that could not
be controlled in a house, and to cataract in the population. What the study
cannot establish is how much of the thirty-point difference belongs to the room
rather than to the camera or to the reader. What it does establish is that the
capture environment and the subject sit in the causal chain, and that the
authors put them first.

Two details of that study generalise beyond ophthalmology. The camera's flash
constricted the pupils, which made repeated non-mydriatic imaging difficult in
the community — so a failed capture is not freely retryable, and no retry
policy written in software can make it so. And the accuracy figures move
depending on how the ungradable images are handled: sensitivity for referable
disease is reported at 93.3% including misclassified images and 88.9%
excluding them, with specificity moving the other way, 85.1% to 91.0%. The
unit of acceptance established in unit 8 reappears here as a sampling question.
An accuracy figure quoted without its ungradable fraction is an accuracy over
the images the capture chain happened to produce, and the fraction it excludes
is precisely where the capture chain failed.

The legal gate sits in front of the camera rather than behind the model. A
school in England was issued a reprimand on 22 July 2024 in respect of Article
35(1) of the UK regime, for failing to complete a data protection impact
assessment before introducing facial recognition for cashless catering
[A, 2024-07-22, regulator's published enforcement record, consulted
2026-12-11; D for any claim about prevalence]. Nothing in the published entry
turns on the recogniser's accuracy. The obligation attaches to the decision to
deploy the capture device, which means that for camera-based attendance on
MERIDIAN the assessment is a precondition of the build and not a document
produced afterwards to describe it.

No measured error rate for camera-based attendance capture in a named school
deployment, with stated capture conditions, was located. The search covered the
clinical imaging literature, the regulator's own enforcement records, device
vendor documentation and general web search. What exists is a procedural record
on one side and a clinical measurement on the other, and the engineering
consequence is that a school deployment's capture-side figure has to be
generated on site by the protocol in this chapter's artefacts.

### Questions

1. **(applied)** On MERIDIAN, specify the capture conditions for gate-side
   attendance: mounting height, standoff distance, field of view, illumination
   at the worst hour of the worst month, subject motion, and the resolution at
   the face at the far edge of the frame. State the accuracy ceiling each
   condition imposes and which you would measure before procuring anything.
2. **(case extension)** The retinopathy study's households produced 38%
   ungradable images against 8.3% in a controlled room. Change one variable —
   make the household capture operator a trained technician rather than a
   visiting worker — and state what you would expect to move, what you would
   not, and how you would measure it.
3. **(evidence drill)** A supplier reports 99.1% recognition accuracy for a
   barcode-based stock capture product. State what denominator that figure
   needs, what the London study suggests the missing denominator is, and the
   grade you would assign the claim as published.

## 9.5 Radio and acoustic capture: when the medium is the error model

```yaml
id: SIE613-09-05
title: "Radio and acoustic capture: when the medium is the error model"
reading_minutes: 9
with_questions: 14
prerequisites: [SIE613-09-04]
cases: [CASE-rfid-passive-limits (P2), CASE-asr-dhh (P1), CASE-mcse-review (M2)]
artefact: ART-613-09-C
outcome: LO4
durability: durable
review_by: 2029-12
```

Radio and acoustic capture differ from optical capture in one respect that
matters for specification: the medium's geometry is the error model, and it is
not visible in the data the capture device emits. A missing tag read and a
silent room look identical to the record.

For passive radio identification the mechanism is documented and the rate is
not. A peer-reviewed evaluation of two laboratory prototypes — an
ultra-high-frequency equipment-tracking system in a corridor lined with
metallic mesh, and a high-frequency wristband demonstrator — reports from its
own tests that "Orientation of the tag has an important impact on its reading
ability"; that tags in physical contact with each other, or face to face a few
centimetres apart, cannot be read; that a tag touching a metal object "could
not be read in any of the tests"; that a hand or body in the line of sight
blocks the read; and that its wristband reading range was "up to 45 mm"
[C, 2010, peer-reviewed, laboratory prototypes, no read-rate counts published].
The work is from 2010 and is carried as structural: backscatter coupling,
antenna polarisation and the dielectric properties of water and metal are
physics, not a product generation, and the paper's conclusion — that passive
ultra-high-frequency adoption "should be limited to scenarios (even healthcare
scenarios)" where those factors can be controlled, and that anti-theft
applications should not select it — is a design rule rather than a measurement.

Two figures circulate attached to that paper and neither belongs to it: an 85%
accuracy result and a hand-covered tag's range falling from 5–8 m to under 1 m
are both other groups' work cited in its discussion. A search rendering
attributed both to this study. They are not asserted here, which is the same
discipline this volume applies to its own specification's figures.

**No measured read rate for a named production radio-identification
installation, with a stated tag population, orientation distribution and
antenna geometry, was located.** The search covered the clinical and sensing
literature indexed on the one full-text host reachable from this container, a
standards body's evaluation material, and general web search, which returned a
component vendor's application note, a patent and a 2008 apparel pilot; three
further hosts holding the most promising candidates are refused outright by the
container's network policy. The absence is structural rather than incidental:
read rate depends on tag placement, population density, antenna geometry and
the contents of the packaging, so a published figure would describe an
installation and not a technology, and installations are not published.

Acoustic capture has the measurement that radio lacks, and it fails to transfer
for a different reason. A peer-reviewed audit of four commercial recognition
services, run in a single week of October 2023 on read speech from 31 speakers,
reports that "Mean WER averaged across APIs was ten times higher for the d/Dhh
group (52.6%) than the NH group (5.0%)", with the three intelligibility strata
at 9.5%, 46.6% and 85.9%
[B, 2023, peer-reviewed, n=31 speakers, 484 files, single corpus]. That is the
population ceiling: a voice endpoint deployed to a clinic or a school will meet
speakers no vendor benchmark included, and the spread within the group is
wider than the gap between the services. The same paper reports that one
service sometimes produced text that was not in the audio at all, which an
averaged error rate does not reveal.

What that audit does not report is its recording conditions — microphone, room
and prompting procedure are absent from the paper. So the strongest available
measurement of a voice endpoint's ceiling cannot be transferred to a room,
which is the argument unit 8 made about benchmark conditions, now one layer
down and on a result that is otherwise excellent. The room's own contribution
is worse served. A 2025 systematic review of multichannel speech enhancement
for recognition, covering 40 studies after quality assessment, reports pooled
error rates by acoustic condition in mutually inconsistent forms — noise with
reverberation at 24.77%, 25.50% and 24.78% in different passages, noise alone
at 20.56%, 23.96% and 15.76% — with its own article counts disagreeing between
abstract and results, and its averages taken across signal-to-noise ranges
[C, 2025, systematic review; internally inconsistent figures, inputs mostly
simulated]. Its direction is usable and no figure from it is: noise combined
with reverberation is the worst condition, most included studies simulated
their environments, and the review records that the field lacks real-world data
and does not define what it would be.

For a voice endpoint, therefore, the room is a component of the system and the
speaker population is a parameter of the specification. Both have to be
measured in place, and the transcript that results belongs in a read or propose
cell: no endpoint whose error rate is a property of the room may be wired to a
write path on a system of record.

### Questions

1. **(applied)** On CARELINE, specify a consulting-room voice endpoint:
   microphone type and geometry, speaker-to-microphone distance, the room's
   reverberation and background level at clinic hours, the speaker populations
   expected, and the error rate you would measure before deployment and on what
   sample.
2. **(judgement drill)** A clinic proposes radio-identification wristbands for
   patient identification at the point of administration. The published
   evidence gives a mechanism and no read rate, and the alternative is the
   barcode chain of the previous section, whose measured failure rate is high
   and known. Decide, and state what would change your decision.
3. **(diagnostic)** `print: drop` — The retained audio for a consultation is
   replayed through the unchanged transcription service and the same plausible
   sentence, corresponding to nothing said in the room, is produced again. Does
   the failure originate at capture or at inference? One sentence.

## 9.6 Specifying the endpoint: what degrades first, and who is told

```yaml
id: SIE613-09-06
title: "Specifying the endpoint: what degrades first, and who is told"
reading_minutes: 8
with_questions: 13
prerequisites: [SIE613-09-03, SIE613-09-05]
cases: [CASE-bcma-london (P1), CASE-icu-alarms (P1), CASE-sp80053-contingency (S1), CASE-sp80053b-baselines (S1), CASE-rpi-thermal-power (T1, back-reference, not a placement)]
artefact: ART-613-09-A
outcome: LO6
durability: durable
review_by: 2029-12
```

An endpoint specification is not a device specification. The unit of
specification is a position in a building with a capture chain attached: the
same board, the same model and the same camera, mounted in a corridor and in a
server room, are two components with two envelopes and two failure profiles.

What has to be recorded per endpoint follows from the preceding sections, and
the order matters because each item constrains the next: the capture
conditions, the accuracy ceiling those conditions impose with its unit of
acceptance named, the thermal envelope of the enclosure at the position, the
duty cycle the function demands, the power budget of the rail that serves it,
and last the question nobody writes down — what degrades first. The last item
is the specification's only genuinely predictive content, and it is answerable
only from the preceding five.

Detection is the harder half, and it is a property of the consumer rather than
of the device. A throttled processor, a starved camera and an unreadable symbol
all present identically to the record: fewer rows, or rows of lower quality,
arriving at the expected place. Nothing raises an event unless the deployment
has declared what volume and quality it expects and reconciles against it. The
London barcode study is the measured instance of this failure of attribution:
alongside unreadable symbols, "scanner broken" accounted for 6%, 5%, 3%, 3% and
20% of medication non-scans across the five wards, and on one ward "scanner not
available" was the leading recorded reason at 62%
[B, 2019–2020, peer-reviewed, one NHS trust]. A broken or absent handheld
scanner is a hardware availability failure that appears in the clinical record
as a procedural deviation, and in no device inventory at all.

The telemetry answer has its own pathology. A pooled qualitative synthesis of
eleven studies of clinical alarms found that high alarm volume increased
workload and reduced trust in the alarms themselves
[B, evidence synthesis, eleven studies]. A fleet of three hundred endpoints
each emitting temperature, frequency, supply voltage and capture-failure counts
will reproduce that result exactly, and the design response is the same one
clinical engineering reached: the alarm is the artefact, not the metric. One
alarm per endpoint per failure class, with a threshold derived from the site
measurement of section 9.2 rather than from a datasheet, and a stated action
for each.

The obligation side is clearer than usual here, and it is clearest where it is
least expected. Control SI-13 requires an organisation to determine mean time
to failure "for the following system components in specific environments of
operation" and to provide substitute components with a means to exchange active
and standby, and its guidance states that "Failure rates reflect
installation-specific consideration rather than the industry-average"
[A, 2026-10-22, SP 800-53 rev 5.2.0, SI-13, parsed from the catalogue]. The
catalogue therefore says, in the vocabulary of a control, what this chapter
says in the vocabulary of measurement: a vendor's reliability figure is not the
figure for this position. Control MA-2 is more surprising — its guidance states
that "Maintenance includes peripherals such as scanners, copiers, and
printers", and the control requires the organisation to "Check all potentially
impacted controls to verify that the controls are still functioning properly
following maintenance, repair, or replacement actions". The capture peripherals
are inside a maintenance obligation, and a replaced scanner triggers a
re-check.

Then read the baselines, because the catalogue is not the obligation. In the
three published baseline profiles resolved at the same version — 149, 287 and
370 controls by impact level — **SI-13 appears at no level**, so predictable
failure prevention and standby substitution are tailoring-only; MA-2 appears at
all three; MA-6, timely maintenance and spare parts within a defined period,
appears at moderate and high but not low; and the component inventory control
appears at all three [A, 2026-10-22, SP 800-53B rev 5.2.0, three resolved
baseline profiles read at source]. The environmental control is the sharpest
case. PE-14 is in all three baselines, and its own guidance says it "applies
primarily to organizational facilities that contain concentrations of system
resources (e.g., data centers, mainframe computer rooms, and server rooms)".
The one environmental obligation present at every impact
level is directed, by its own guidance, primarily at the places edge hardware
is not: the corridor and the classroom wall are inside the control's words and
outside its stated emphasis, and the organisation-defined levels it turns on
are the deployment's to set. A compliance claim resting on PE-14 for a kiosk
envelope is resting on a control whose guidance points primarily elsewhere, and
the envelope still has to be measured.

Replacement and disposal end this unit's scope: the energy, carbon and
end-of-life consequences of the fleet specified here are computed in unit 11,
and a specification that stops at the maintenance record is incomplete until
that computation is attached to it.

### Questions

1. **(applied)** On MERIDIAN, write the endpoint specification for two
   positions — a gate-side attendance camera and a reception kiosk — using the
   six items in the order given, and for each position state what degrades
   first and the single telemetry signal that would show it.
2. **(judgement drill)** Your fleet is 300 endpoints. Estimates of the alarm
   volume from per-device thermal and voltage telemetry run to several hundred
   events a day. Decide what is alarmed, what is sampled, what is reconciled
   and what is simply recorded, and justify each against the consequence of the
   function the endpoint serves.
3. **(evidence drill)** A compliance pack states that the deployment "meets
   NIST SP 800-53 environmental and predictable-failure controls". Grade that
   claim, name what the baselines do and do not contain, and state what the
   pack would have to say instead.

## Artefacts

### ART-613-09-A — Endpoint capture-chain and envelope specification

**Kind:** template/specimen · **Version:** 1.0 · **Date:** 2026-12-11 ·
**Owner role:** the engineer accountable for the deployment, countersigned by
whoever holds the physical estate at the position (facilities, the school
business manager, the practice manager) and by the records owner for the system
the endpoint writes to ·
**Usable as-is:** yes ·
**Feeds:** ART-613-09-B (site measurement protocol), ART-613-09-C (capture-chain
failure catalogue), ART-613-08-A (device-class certification protocol, unit 8),
ART-613-01-A (topology elimination table, unit 1), the energy and lifecycle
computation (unit 11), the studio topology decision record (unit 12).

One sheet per **position**, not per device model. Two identical units in two
positions are two sheets.

**Blank form**

| # | Field | Value | Source of the value | Date |
|---|---|---|---|---|
| 1 | Position: building, room, mounting, enclosure, height, orientation | | | |
| 2 | Function and its authority cell (read / propose / write) | | | |
| 3 | Capture device and settings (sensor, lens or antenna or microphone, resolution, frame or read rate, gain) | | | |
| 4 | Capture conditions at the worst hour of the worst month (illumination, standoff, subject motion, acoustic level and reverberation, tag orientation and population, symbol quality) | | | |
| 5 | Accuracy ceiling these conditions impose, with the **unit of acceptance** named | | | |
| 6 | Unreadable or ungradable fraction expected, and how it is counted | | | |
| 7 | Thermal envelope: ambient range at the position, enclosure, airflow, documented throttle thresholds of the part | | | |
| 8 | Duty cycle: longest continuous period, bursts per day, idle state | | | |
| 9 | Power: peak draw, duty-cycle draw, supply and its rating, headroom, measurement point | | | |
| 10 | Degraded modes enumerated, including throttled and supply-restricted | | | |
| 11 | **What degrades first**, and the signal that shows it | | | |
| 12 | Expected record volume and quality, and the reconciliation that detects a shortfall | | | |
| 13 | Prior assessment obligations discharged (impact assessment reference and date) | | | |
| 14 | Re-specification triggers | | | |

**Worked example — MERIDIAN, gate-side attendance capture, main entrance**

| # | Field | Value |
|---|---|---|
| 1 | Position | Main entrance hall, glass-sided, camera on a 2.4 m pole, sealed polycarbonate enclosure, facing south-east |
| 2 | Function / cell | Attendance mark proposed for form-tutor confirmation — propose, never write |
| 3 | Capture device | Fixed 5 MP sensor, 6 mm lens, 15 frames/s, auto-gain |
| 4 | Conditions, worst case | 08:35 in January: low sun directly into the lens, 180 pupils through a 3.2 m doorway in 6 minutes, walking pace, no controlled illumination |
| 5 | Accuracy ceiling | Not established; **to be measured** — the ceiling is set by pixels at the face at 4 m plus motion blur at walking pace, not by the recogniser. Unit of acceptance: one pupil-session mark, not one frame |
| 6 | Ungradable fraction | Unknown; the protocol in ART-613-09-B produces it |
| 7 | Thermal envelope | Hall reaches 29°C in July; sealed enclosure in direct sun, no airflow; part documented to throttle progressively from 80°C and hard-limit at 85°C |
| 8 | Duty cycle | Two continuous 30-minute bursts daily, term time; idle otherwise |
| 9 | Power | Powered over Ethernet from the hall switch; adapter class and budget **to be read from the adapter datasheet**; draw to be measured at the socket, because the board's own telemetry cannot see peripheral current |
| 10 | Degraded modes | (a) throttled: frame rate falls, marks arrive late; (b) blinded: low sun saturates the frame, proposals stop; (c) supply-restricted: camera enumerates but drops frames; (d) unit down |
| 11 | What degrades first | (b), on about twenty school mornings a year, before anything thermal — and it produces no error |
| 12 | Volume and reconciliation | Expected 1,150 proposals/day against the enrolment register; a shortfall over 5% raises one alarm to the school business manager |
| 13 | Prior assessment | Impact assessment **required before procurement**; a regulator reprimanded a school in 2024 for introducing facial recognition without one |
| 14 | Re-specification triggers | Enclosure, mounting or position change; lens or sensor change; model or runtime change; duty-cycle change; a summer ambient reading above the measured envelope |

Row 5 is deliberately empty of a figure. The honest state of a new endpoint
specification is that the ceiling is unmeasured, and a sheet that invents one is
worse than a sheet that says so.

**When not to use this.** Not for a hosted or server-side function: this is a
sheet about a position in a building. Not as a privacy assessment — row 13
records that the assessment exists and is not a substitute for it. Not for
microcontroller-class endpoints, whose duty cycles and benchmarks are unit 10's.
Not as an energy or carbon computation (unit 11): power appears here as a
budget, never as a consumption estimate.

### ART-613-09-B — Site sustained-load, thermal and power measurement protocol

**Kind:** measurement protocol · **Version:** 1.0 · **Date:** 2026-12-11 ·
**Owner role:** the engineer accountable for the deployment; the ambient and
enclosure sections co-owned by whoever holds the estate ·
**Usable as-is:** yes ·
**Feeds:** ART-613-09-A (rows 5 to 11), ART-613-09-C, ART-613-08-A (unit 8),
ART-613-04-A (total cost model, unit 4), unit 11's energy computation.

This is a **site** protocol and deliberately not a laboratory one. The published
measurements this chapter reads were taken in a 21°C room on an open board, or
with the cooling configuration unstated; neither describes an installed
endpoint, and the gap is the reason this exists.

**Part 1 — Conditions to record before starting.** Position and mounting;
enclosure and its openings; ambient temperature and humidity at the position,
with the time of day and the season; airflow or its absence; direct sunlight;
supply type and rating; measurement point for current; device, firmware and
operating-system versions; runtime, export format and thread configuration;
capture device and its settings; the other software resident on the unit.

**Part 2 — Procedure.**

1. Record the device's thermal state at rest, at the position, before any load.
2. Run the production workload mix continuously for the longest continuous duty
   period in row 8 of the endpoint sheet. **No inter-request delay beyond the
   measured arrival process**, and no warm-up excluded from the result.
3. Log, at no less than 1 Hz: delivered work per unit time, per-request
   latency, on-chip temperature, clock frequency, any throttling flag the part
   exposes, supply voltage, and current at the external measurement point.
4. Report peak, time-to-plateau, plateau value and the plateau-to-peak ratio
   for every performance quantity. Report latency percentiles **in the plateau
   window only**.
5. Repeat at the position's seasonal ambient extremes, or state the extrapolation
   and mark it as one.
6. Record every throttling flag, frequency floor, undervoltage log entry,
   restart and capture-device enumeration failure as a **result**, not as noise.
7. Re-run the capture-accuracy sample inside the plateau window, never cold.
8. Repeat on a second unit at a second position of the same type, to separate
   unit variance from position behaviour.

**Part 3 — Reporting rule.** Every figure carries its window and its ambient.
A figure without them is not reported. Where a quantity could not be measured —
a part that exposes no throttling flag, a supply with no accessible measurement
point — the row reads *not measurable here*, with the reason.

**Worked example — LEDGERWORKS, warehouse goods-receipt capture station**

Position: unheated goods-in bay, enclosure wall-mounted above the belt, no
airflow; ambient 4°C in February and 31°C in August; duty cycle two continuous
90-minute receiving runs. Specimen result after the February run:

| Quantity | Peak | Plateau | Time to plateau | Ratio | Ambient |
|---|---|---|---|---|---|
| Reads accepted per minute | 41 | 34 | 22 min | 0.83 | 6°C |
| Decode latency p95 (ms) | 180 | 260 | 22 min | — | 6°C |
| On-chip temperature (°C) | — | 68 | 26 min | — | 6°C |
| Current at socket (A) | 2.9 | 2.4 | 18 min | — | 6°C |
| Undervoltage log entries | — | 3 | — | — | 6°C |

All figures in this table are **constructed**: composited from the throttle
thresholds and current limits documented by the vendor in section 9.3, the
plateau behaviour measured in section 9.2, and this chapter's arithmetic. They
are labelled so because no measurement of this configuration exists. The three
undervoltage entries are the teaching content: the station passed on throughput
and was logging a supply fault that will be diagnosed months later as storage
corruption.

**When not to use this.** Not for a hosted endpoint — that dependency is
measured by the intermittent-connectivity drill of unit 7. Not as a
certification of a device class (unit 8): this protocol certifies a position.
Not as an energy measurement: watt-hours per task belong to unit 11, and the
current logged here is a budget check.

### ART-613-09-C — Capture-chain failure catalogue and error-origin diagnostic

**Kind:** failure catalogue · **Version:** 1.0 · **Date:** 2026-12-11 ·
**Owner role:** the engineer who operates the endpoint fleet; reviewed with the
records owner each term or quarter ·
**Usable as-is:** yes ·
**Feeds:** ART-613-09-A (rows 10 to 12), ART-613-02-B (serving-layer failure
catalogue, unit 2), ART-613-07-A (degraded-mode specification table, unit 7),
the oral challenge.

The catalogue's purpose is attribution. Every entry has a **downstream
signature** that is indistinguishable from a model defect, and the diagnostic
column is what separates them before anyone retrains anything.

**Blank form**

| # | Failure | Originates at | Downstream signature | Usually mistaken for | Diagnostic that locates it | Detected by |
|---|---|---|---|---|---|---|
| 1 | | capture / transport / inference | | | | |

**Worked entries — LEDGERWORKS stock capture, and two general cases**

| # | Failure | Originates at | Downstream signature | Usually mistaken for | Diagnostic that locates it | Detected by |
|---|---|---|---|---|---|---|
| 1 | Symbol damaged, smudged or absent on the carton | capture | Line items missing from the receipt; operator enters quantities by hand | Staff non-compliance with the scanning policy | Sample 100 cartons at the bay: count symbols that fail a grade check independent of the reader | Reconciliation of scanned lines against the delivery note |
| 2 | Reader starved of current when the screen and fan draw together | capture | Intermittent decode failures clustered at busy periods | Reader hardware at end of life | Log current at the socket, not on the board; correlate failures with fan state | Socket-side current log |
| 3 | Enclosure heat soak over a 90-minute receiving run | capture + compute | Decode latency rises, throughput plateaus, nothing errors | Network latency, or "the system is slow today" | Plateau-to-peak ratio from ART-613-09-B at two ambients | Thermal and frequency telemetry, one alarm per class |
| 4 | Frame blur at walking pace under low sun | capture | Proposals stop for a 20-minute window on bright mornings | Recogniser accuracy regression | Replay the stored frames through the unchanged model: unchanged output means the frames are the defect | Volume reconciliation against the expected count |
| 5 | Tag unread because it faces away, touches metal or is covered by a hand | capture | Item silently absent from the inventory count | Theft, or a counting error | Fixed-orientation retest of the same tags at the same antenna | Expected-population reconciliation, never a tag count |
| 6 | Buffered records replayed out of order after a restart | transport | Duplicate or inverted movements in the ledger | Capture duplication | Compare device-side sequence numbers against receipt order | Replay reconciliation (unit 7) |
| 7 | Transcript sentence corresponding to nothing said | inference | A plausible, wrong record | A mis-hearing caused by the room | Re-run the retained audio: a defect that reproduces is the model's, one that does not is the room's | Clinician review queue, never an averaged error rate |
| 8 | Model version changed under the deployment | inference | Output distribution shifts with no release | Capture drift | Version pin check against the artefact digest (unit 8) | Re-certification trigger |

The rule the table encodes: **capture failures are silent, transport failures
are duplicated or reordered, and inference failures are plausible.** A defect
that reproduces when the stored input is replayed through the unchanged model
is not a capture defect, and one that disappears is not a model defect. Keeping
the raw capture for a bounded window is therefore a diagnostic requirement, and
it is in tension with the data-minimisation obligation that row 13 of
ART-613-09-A records — a tension to be resolved in the impact assessment and
not by an engineer's retention default.

**When not to use this.** Not as an incident log: this is a catalogue of
classes, and an incident record is a different artefact. Not for
serving-architecture failures, which unit 2 catalogues. Not as a substitute for
the measurement protocol — entries 2, 3 and 4 are unusable without the site
figures. And not with the "detected by" column left blank, which is the common
failure: an undetected class is a class nobody will attribute.

## Assessment notes

**9.1 Q1 (applied).** The deliverable is the declaration, and the marker is
looking for the three items students omit: which backend executes which phase,
the export format of the artefact, and the other software resident on the unit.
An answer that names a board and a model and stops has not done the exercise.
Full credit requires a method for checking the backend rather than an
assumption about it, because the two 2026 measurement studies in the section
both report that the obvious answer is wrong for at least one phase. An answer
that cites an accelerator rate as evidence of throughput has made the error the
section exists to prevent.

**9.1 Q3 (case extension).** A strong answer notices that constraining
resolution collapses the configuration space from one side and that the
remaining span is still large, so the procurement question changes from "which
board" to "which board at the resolution the accuracy requirement forces". The
missing measurement is the accuracy-against-resolution curve for this capture
chain, which the cited study does not supply because it measured a different
task. Reward any answer that says so explicitly.

**9.2 Q1 (applied).** Look for ambient recorded at the position and at the worst
season, an enclosure description, a duty period taken from the function rather
than from convenience, and a disqualifying result stated **before** the
measurement. The last is the discriminator: a student who writes "we would see
what happens" has designed a demonstration, not a test. A strong answer uses
the documented throttle thresholds of the part as the reference and reports
plateau rather than peak. An answer that excludes a warm-up period has adopted
the benchmark's procedure and lost the thing being measured.

**9.2 Q2 (discussion).** This is genuine disagreement and there is no settled
answer to reward. The two defensible positions are a fixed-duration window,
which is comparable across devices and arbitrary for any particular function,
and a function-derived window, which is right for the deployment and
incomparable between them. The strongest answers reach for both — a comparable
disclosure window alongside a deployment window — and then price the second,
which is where the cost appears: seasonal re-measurement at a mounted position
needs physical access and a quiet period.

**9.3 Q1 (applied).** Expect peak and duty-cycle figures for each component,
a named supply with its rating, and headroom stated as a number. The two marks
that separate answers are the measurement point — at the socket, because the
board's own telemetry cannot see peripheral current on the 5 V line — and the
treatment of cooling as a load rather than as a remedy. An answer that budgets
only the board has reproduced the documented trap.

**9.3 Q2 (judgement drill).** No clean answer. The new switch moves the cost
and leaves the single point of failure; local supplies create twelve unmonitored
rails and the undervoltage symptom the section describes; a reduced duty cycle
is the only option that touches the function, and therefore the only one
requiring the records owner's agreement. Reward an answer that names the
evidence each option needs — the adapter class budget from its datasheet, the
switch's measured reserve, the function's tolerance of a longer capture window —
and that identifies the reduced duty cycle as a change to the service rather
than to the infrastructure.

**9.4 Q1 (applied).** The answer is a conditions list, not a device list. Look
for illumination at the worst hour, standoff and the resulting pixels at the
face at the far edge of the frame, subject motion, and a stated ceiling that
follows from them. The strongest answers state the unit of acceptance before any
figure — a pupil-session mark rather than a frame — and identify low winter sun
into a south-facing lens as the binding condition rather than the recogniser.
An answer that proposes a better model as the remedy for a blurred frame should
be failed on that point alone.

**9.5 Q1 (applied).** Microphone geometry, distance, the room's background level
and reverberation at clinic hours, and an explicit statement of the speaker
populations expected. The discriminator is the sampling plan: a strong answer
measures the error rate on the populations the clinic actually serves, having
noticed that the published audit's spread within one group exceeded the spread
between four commercial services. An answer that quotes a vendor's word error
rate without conditions has not read the section.

**9.5 Q2 (judgement drill).** The decision is defensible either way and the
reasoning is what is marked. Barcode capture has a measured and
unflattering failure rate; radio identification has a documented mechanism and
no published rate, which is a worse evidential position even if the technology
is better. A strong answer notices that the choice is between a known failure
and an unknown one, proposes a site read-rate measurement as the condition of
adopting the second, and names the wristband and metal-proximity conditions
that would make it fail. Reward any answer that refuses to decide without the
site measurement and says what it would cost.

**9.6 Q1 (applied).** Two sheets, six items each, in the given order. The
predictive content is row 11, and a strong answer differs between the two
positions: the camera degrades optically before it degrades thermally, the
kiosk the other way round. Look for a single telemetry signal per position
rather than a dashboard, and for a reconciliation against an expected volume,
which is the only mechanism in the chapter that detects a silent capture
failure.

**9.6 Q2 (judgement drill).** The right answer is a budget, not a list. Reward
answers that allocate by consequence — the function in a write-adjacent path
gets an alarm, the propose-only function gets a reconciliation, everything else
is recorded and sampled — and that cite the alarm-burden evidence as the reason
for refusing to alarm everything. An answer that proposes per-device alarms for
all four signals has designed the failure the clinical literature measured.

## Case register

| Key | Tier | Grade | What happened | Organisation / sector | Work date | Published | Source | Attestation chain / notes |
|---|---|---|---|---|---|---|---|---|
| CASE-rpi-thermal-power | T1 (published vendor technical documentation) | A as documentation of the documented behaviour as published, consulted 2026-12-11; D for any performance claim | One single-board-computer vendor's own documentation, read at source in this session as two documents of one documentation set — frequency management and thermal control, and power supply. Thermal: an internal sensor polled to hold temperature below a limit "which we define as 85°C on all models", settable lower but not higher; "When the core temperature is between 80°C and 85°C, the Arm cores will be progressively throttled back", with the graphics core throttled at 85°C; a soft limit on one earlier model, default 60°C, dropping the clock from 1.4 GHz to 1.2 GHz, justified as "we trade a short period at 1.4 GHz for a longer period at 1.2 GHz", and "There is currently no soft limit defined" for its successor; governor steps of 1500, 1000, 750 and 600 MHz; a fan curve from 0% below 50°C to 100% at 75°C with 5°C hysteresis; the fan connector pulling "from the same current limit as USB peripherals"; a recommendation to mount the board vertically for airflow. Power: a 5.1 V rail on all models with per-model current recommendations rising to 5.0 A and typical bare-board active consumption of 800 mA; downstream USB limited to 600 mA except with a supply capable of 5 A at +5 V, when 1.6 A; camera module 250 mA, case fan 60 mA, combined general-purpose pins 50 mA maximum, HDMI 50 mA; PoE+ to IEEE 802.3at-2009 on the current model and PoE to IEEE 802.3af-2003 on two earlier ones, each requiring an additional board to draw power through the port; undervoltage detection logging an entry below 4.63 V, with "Low quality power supplies can corrupt storage or cause unpredictable behaviour"; a reset-reason field distinguishing watchdog, over- and under-voltage and over-temperature; and "You can't see USB current or anything else connected directly to 5V, because this bypasses the PMIC". Its workload current table states its own conditions: an operating-system image current as of 26 February 2016, or June 2019 for the later board, "at room temperature", with a monitor, keyboard and mouse attached and excluding additional USB devices | vendor, published product documentation | as published | consulted 2026-12-11 | `raw.githubusercontent.com/raspberrypi/documentation/master/documentation/asciidoc/computers/raspberry-pi/frequency-management.adoc` and `…/power-supplies.adoc` — **primaries retrieved and read directly in this session** on the C16a route; the repository is on `master`, and every path tried on `develop` returned 404 | New key. **Two documents of one documentation set are treated as one case** per C12d. Quotations reproduce the source's own spelling (C6a). Two placements (9.2 the thresholds and the sprint rationale; 9.3 the rail, the shared current limit, PoE, undervoltage and the measurement point); the appearance in 9.6 is a back-reference, marked in that section's yaml and not a placement (C12k, C17a) |
| CASE-pi5-pose-thermal | P1 (controlled device measurement, method published) | B — peer-reviewed journal reporting controlled measurement; held at B rather than A on method per C2a, because each configuration was a single sequential run and the authors state the between-run variance is uncharacterised | 135 configurations of a pose-estimation task on one named single-board computer — three model families × five scales × three export formats × three input resolutions — run processor-only, with "the board relied exclusively on its integrated on-board fan for cooling, with no active external cooling" and the governor at its default. On-chip temperature and the firmware throttling flag were read with the vendor's own tool and current logged on an external multimeter. "All measurements were performed at a laboratory ambient temperature of approximately 21 °C". The highest instantaneous temperature across all 135 runs was 77.4 °C, and "The firmware thermal-throttling flag was not raised in any of the 135 configurations". Per-frame latency ranged from about 8 ms (smallest model, lowest resolution) to roughly 1,350 ms (largest model, highest resolution), with one runtime giving 2.1–4.3× another on the same board. The authors state the result "does not rule out throttling under longer, back-to-back continuous operation" | academic | 2026 | *Sensors*, 16 Aug 2026 | `pmc.ncbi.nlm.nih.gov/articles/PMC13517955/` — **primary retrieved and read directly in this session** | New key. The abstract reports power "up to 10 W across all configurations" while the body reports 11.4 W for one export format; the body is taken and the discrepancy recorded. Two placements (9.1 the configuration span on one unchanged device; 9.2 the ambient, the peak and the authors' own statement of scope) |
| CASE-jetson-uav-thermal | P1 (controlled measurement on a named edge module) | C — peer-reviewed venue, but the thermal measurement's cooling configuration, run-time ambient and test duration are all unreported and the key figure appears only in a results table | A detection framework benchmarked on a named edge module, reporting that "Sustained operation beyond 30 min triggers thermal throttling that reduces FPS by 8–12%" and that throttling "reduces sustained performance by 8–12% compared to short-burst measurements", with the discussion tying throttling to ambient temperature above 30 °C. Its results table gives cold-start 39.2 frames/s (SD 1.8) against thermally stable 36.1 (SD 2.3) — a fall of 7.9%, marginally below the paper's own stated range, with nothing reconciling the two. Module consumption is given as "10–15 W during inference"; benchmarks are 1,000 frames across 10 runs at 640 × 640. The authors write that the throttling observed "exposes a practical deployment challenge we inadequately addressed" | academic | 2025-11 to 2026-01 | *Scientific Reports*, 31 Jan 2026 (received 20 Nov 2025) | `pmc.ncbi.nlm.nih.gov/articles/PMC12917010/` — **primary retrieved and read directly in this session** | New key. The thermally stable figure is in the table only and not in the prose, so a reader taking the paper's headline takes the cold figure — recorded because that is how the stale number spreads. Two placements (9.2 onset and magnitude; 9.3 the same loss as a silent impairment rather than an outage) |
| CASE-bcma-london | P1 (retrospective measurement of a named deployment with clinical observation alongside, method published) | B — peer-reviewed journal; single trust of high digital maturity, data collected partly during the pandemic | 613,868 medication administrations across the wards of one London NHS hospital trust of seven sites, with ward-level observation. Medication scanning rates per ward ranged from 5.6% to 67% and patient scanning rates from 4.6% to 89%. "Barcode unreadable" accounted for 25%, 75%, 44%, 67% and 57% of medication non-scans across the five wards, and was the main recorded reason in four of them; "scanner broken" accounted for 6%, 5%, 3%, 3% and 20%, and "scanner not available" was the leading reason on one ward at 62%. Observed barriers included the system "being unable to recognise medication barcodes" and "medications without barcodes (eg, out of boxes)" | NHS acute trust, England | 2019-04 to 2020-07 (observations Feb–Mar 2020) | *BMJ Health Care Informatics*, 19 Jan 2025, 32(1):e101214 | `pmc.ncbi.nlm.nih.gov/articles/PMC11784319/` — **primary retrieved and read directly in this session** | New key. The date the work happened governs (C12), so this is a 2019–2020 case and is carried beside 2026 material in both sections where it appears; the capture physics it reports — a damaged, absent or unreadable symbol — is structural. Two placements (9.4 unreadable and absent symbols; 9.6 scanner availability as a capture failure that is recorded nowhere as one) |
| CASE-dr-screen-india | P1 (registered pragmatic diagnostic-accuracy study including an offline on-device grader) | B — peer-reviewed journal, prospectively registered; the arms differ in camera, setting **and** reader, and the authors state the arms were not compared head to head, so the capture comparison is confounded | 600 people with diabetes in three arms of 200 in one block of Punjab. In the arm run at a health and wellness centre, where "darkroom conditions were optimised by covering the windows" with a benchtop camera and human graders, 8.3% of eyes (33/400) were ungradable; in the arm where "smartphone-based imaging was performed in dimly lit areas of participants' households" with an offline on-device grader, 38% (138/362) were. The authors attribute the difference to uncontrolled environmental conditions, to daylight that could not be controlled in a home, and to cataract. Referable-disease sensitivity is reported at 93.3% including misclassified images and 88.9% excluding them, with specificity moving 85.1% to 91.0%. The camera's flash constricted pupils, which made repeated non-mydriatic imaging difficult in the community | public health programme, Punjab, India | 2023-02 to 2024-01 | *BMJ Open*, 18 Mar 2026, 16(3):e106397; CTRI/2022/10/046283 | `pmc.ncbi.nlm.nih.gov/articles/PMC13007179/` — **primary retrieved and read directly in this session** | New key. Cited for the environment's contribution and for the handling of the ungradable set, not as a clean capture experiment; the confound is stated in the section. One placement (9.4) |
| CASE-asr-dhh | P1 (algorithmic audit of four commercial services, method published) | B — peer-reviewed journal; n = 31 speakers, read speech from a single corpus, and the recording conditions — microphone, room, prompting procedure — are not reported anywhere in the paper | An audit of four commercial speech-recognition services on read speech from 31 speakers, 24 of them d/Deaf or hard of hearing, 484 of 850 corpus files used, all four services tested in the same week of October 2023. "Mean WER averaged across APIs was ten times higher for the d/Dhh group (52.6%) than the NH group (5.0%)"; per service 45.1%, 52.3%, 55.7% and 57.3% against 3.8%, 4.3%, 5.9% and 5.9%; by intelligibility stratum 9.5%, 46.6% and 85.9%; by onset 80.5% prelingual against 37.1% postlingual. The gap persisted after adjustment for age, gender and passage length. The authors report that one service sometimes produced text that was not in the audio, which an averaged error rate would not reveal, and state that "ASR systems are generally trained on speech data from hearing people" | academic, US | 2023-10 | *Laryngoscope*, online 19 Aug 2024; print 135(1):191–197, Jan 2025 | `pmc.ncbi.nlm.nih.gov/articles/PMC11637924/` — **primary retrieved and read directly in this session** | New key. Work date 2023 governs. One placement (9.5), carrying two aspects — the speaker-population ceiling, and the unreported capture conditions with the unrevealed fabrication, which is the same structural objection unit 8 made about benchmark conditions. The yaml is the count (C17a), so this is recorded as one |
| CASE-mcse-review | M2 (systematic literature review pooling reported error rates) | C — PRISMA-reported review, but its own pooled figures appear in mutually inconsistent forms, its article counts disagree between abstract and results, its averages are taken across signal-to-noise ranges, and most included studies are simulations | A systematic review of multichannel speech enhancement for recognition: 2,051 records screened to 40 studies after quality assessment. Reported overall average error rate 20.13%; noise with reverberation given as 24.77%, 25.50% and 24.78% in different passages; noise alone as 20.56%, 23.96% and 15.76%; reverberation alone as 23.49%. The review records that most included studies simulated their environments, that common quality metrics are "dependent on simulation data", and that several included articles report a lack of real-world data without defining what it would be | academic | 2024-10 to 2025-02 | *PeerJ Computer Science* 11:e2772, 27 Mar 2025 | `pmc.ncbi.nlm.nih.gov/articles/PMC12190416/` — **primary retrieved and read directly in this session** | New key. **No figure from it is asserted** (C12h, C13.12); it supports a direction and the absence of real-world measurement. One placement (9.5) |
| CASE-rfid-passive-limits | P2 (documented laboratory prototype evaluation, named research group) | C — peer-reviewed journal, but the reliability findings are qualitative and the paper publishes no read-rate counts for its own tests | Two laboratory prototypes — an ultra-high-frequency equipment-tracking system in a corridor lined with metallic mesh, using six antenna models, and a high-frequency wristband demonstrator. From its own tests: "Orientation of the tag has an important impact on its reading ability"; tags in physical contact or face to face a few centimetres apart cannot be read; a tag touching a metal object "could not be read in any of the tests"; a hand or body in the line of sight blocks the read; wristband reading range "up to 45 mm". Its conclusion is that passive ultra-high-frequency "adoption should be limited to scenarios (even healthcare scenarios)" where those factors can be controlled, and that anti-theft applications should not select it | academic, University of Malaga | 2010 | *Journal of Network and Computer Applications*, epub 10 May 2010; 34(3), 2011 | `pmc.ncbi.nlm.nih.gov/articles/PMC7148963/` — **primary retrieved and read directly in this session** | New key. Work date 2010, carried as structural: backscatter coupling and the dielectric properties of water and metal are physics rather than a product generation. **Two figures that circulate attached to this paper are not asserted** — an 85% accuracy result and a hand-covered tag's range falling from 5–8 m to under 1 m are both other groups' work cited in its discussion, and a search rendering attributed both to this study. Recorded so a later chapter does not repeat the misattribution. One placement (9.5) |
| CASE-ico-chelmer | F1 (regulator's published enforcement record) | A for the action and its ground as published, consulted 2026-12-11; D for any claim about prevalence | A reprimand issued on 22 July 2024 to a named secondary school in England in respect of Article 35(1), for failing to complete a data protection impact assessment before introducing facial recognition technology for cashless catering | education, England | 2024 | 2024-07-22 | `ico.org.uk/action-weve-taken/enforcement/chelmer-valley-high-school/` — **primary retrieved and read directly in this session**; the published entry is a single paragraph and the reprimand letter itself was not retrieved on this host | New key. Cited for the obligation's attachment point — the decision to deploy the capture device — and for nothing about recognition accuracy, which the published record does not address. One placement (9.4) |
| CASE-sp80053-contingency | S1 (binding standards catalogue) | A for the control text as published, cited to the control; catalogue version 5.2.0, last modified 2026-10-22 | The catalogue re-read at source in this session at the same version unit 7 used, for five controls that unit did not take. CP-12 Safe Mode requires a system to "enter a safe mode of operation" on defined conditions, and its guidance states that restriction "includes allowing only selected functions to execute that can be carried out under limited power or with reduced communications bandwidth". SI-13 Predictable Failure Prevention requires mean time to failure to be determined "for the following system components in specific environments of operation" and substitute components with a means to exchange active and standby, with "Failure rates reflect installation-specific consideration rather than the industry-average" and "Standby components remain available at all times except for maintenance issues or recovery failures in progress". MA-2 Controlled Maintenance requires the organisation to "Check all potentially impacted controls to verify that the controls are still functioning properly following maintenance, repair, or replacement actions", and its guidance states that "Maintenance includes peripherals such as scanners, copiers, and printers". MA-6 Timely Maintenance requires support or spare parts within a defined period of failure. PE-14 Environmental Controls requires environmental levels to be maintained and monitored, and its guidance states that it "applies primarily to organizational facilities that contain concentrations of system resources (e.g., data centers, mainframe computer rooms, and server rooms)" | standards body, US | as published | 2026-10-22 | `raw.githubusercontent.com/usnistgov/oscal-content/master/nist.gov/SP800-53/rev5/json/NIST_SP-800-53_rev5_catalog.json` — 10.4 MB, downloaded and parsed locally, version field checked in the same retrieval per C16h | **Reused key** from the volume ledger: one source document is one case (C12d), so these controls are placements of the key unit 7 registered, whose name understates its scope — flagged for the return cycle. Exempt from the density count and the placement ceiling (C12i, C12o). Under the C12o × C12t resolution the exemption is claimed because this catalogue binds a class of systems through an external authority rather than through its own text, and **nothing in this chapter's density turns on it**. Two placements (9.3 CP-12; 9.6 SI-13, MA-2, MA-6) |
| CASE-sp80053b-baselines | S1 (binding baseline profiles of a standards catalogue) | A for the profiles as published, cited to the profile; version 5.2.0, last modified 2026-10-22 | The three published baseline profiles, resolved, read at source and counted directly: 149, 287 and 370 controls by impact level. PE-14 Environmental Controls and MA-2 Controlled Maintenance appear at **all three** levels. MA-6 Timely Maintenance, MA-3 Maintenance Tools and PE-11 Emergency Power appear at moderate and high but **not** low. The system component inventory control and emergency lighting and water-damage controls appear at all three. **SI-13 Predictable Failure Prevention, CP-12 Safe Mode, CP-13 Alternative Security Mechanisms and SI-17 Fail-Safe Procedures appear at no level**, nor do SI-13's enhancements. AU-10 is high only | standards body, US | as published | 2026-10-22 | the three resolved baseline profile JSON files on the same route, read and counted in this session | New key, and a **different document** from the catalogue (C12d). Route trap confirmed independently of earlier waves: the high profile's metadata titles it revision 5.1.1 while its `version` field reads 5.2.0 — the field was taken. The 149/287/370 counts match those recorded in canon from two earlier independent reads. Exempt as above, and the chapter's density does not rest on it. Two placements (9.3 the absence of the degraded-mode family; 9.6 the maintenance and environmental membership) |
| CASE-npu-phasesplit | P1 (cross-layer measurement study across frameworks and backends) | C — preprint; primary not retrieved on any route | A 2026 cross-layer measurement of mobile language-model inference across five frameworks and three execution backends, reporting that the efficient backend depends on the inference phase, with material sensitivity to thread configuration, accelerator sleep latency and host polling intervals | academic | 2026-07 | arXiv:2607.05475, Jul 2026 | Reused from the volume ledger; `arxiv.org` has no DNS and `huggingface.co/papers/2607.05475` returned 404 in the preceding chapter | Second placement in the volume; two remain. Used for the aspect unit 8 did not take: the backend is a property of the physical device and of its configuration, so a procurement document naming an accelerator has not named the unit that executes the phase. One placement (9.1) |
| CASE-npu-stagelevel | P1 (stage-level measurement on one named system-on-chip) | C — preprint; primary not retrieved | A 2026 stage-level analysis reporting per-call overhead of roughly 8 to 22 times operator execution time for lightweight operators, and a cross-backend fallback penalty of about 1.5 times | academic | 2026-05 | arXiv:2605.27435, May 2026 | Reused from the volume ledger | Second placement in the volume; two remain. An independent attestation of the same direction as `CASE-npu-phasesplit`, from a different group; two attestations are recorded as two and not as a rate. One placement (9.1) |
| CASE-sm-util-caution | P1 (profiling measurement) | C — preprint; primary not retrieved | Profiling analysis arguing that a single compute-occupancy percentage misleads for inference workloads, because a device can register as busy for reasons that do not bound the phase | academic | 2026 | arXiv:2609.12923 | Reused from the volume ledger | Third placement in the volume; one remains. Used for the aspect this chapter adds: on an edge device every scalar a monitoring agent cheaply collects has the same defect, which is why the quantity specified here is delivered work in the plateau state. One placement (9.1) |
| CASE-therme-throttle | P1 (controlled measurement on thermally constrained edge systems-on-chip) | C — preprint; primary not retrieved | A 2026 study of predictive thermal-headroom management for sustained inference, reporting time to first token reaching 2.43× its baseline after prolonged throttling | academic | 2026-10 | arXiv:2610.00267, Oct 2026 | Reused from the volume ledger | Second placement in the volume; two remain. Used for the latency expression of throttling, where this chapter's other cases express it as throughput. One placement (9.2) |
| CASE-mobile-cots | P1 (controlled device measurement on commodity handsets) | C — preprint; primary not retrieved | A performance study reporting that only a few consecutive inference runs suffice to trigger processor frequency reduction from thermal throttling, with temperature and throughput tracked over 20 consecutive runs on a named handset | academic | 2024 | arXiv:2410.03613, Oct 2024 | Reused from the volume ledger | Second placement in the volume; two remain. Work date 2024, carried as structural and placed beside 2026 material in the same section. One placement (9.2) |
| CASE-melt-sustained | P1 (measurement framework with device measurements) | C — preprint; primary not retrieved | A mobile evaluation framework defining sustained performance as a device's ability to offer the same performance throughout the runtime of multiple inference requests, and concluding that continuous execution of a 3-billion-parameter model on one handset remains elusive | academic | 2024 | arXiv:2403.12844, Mar 2024 | Reused from the volume ledger | Second placement in the volume; two remain. Used for the definition this chapter's measurement protocol adopts. One placement (9.2) |
| CASE-copilotplus-threshold | T1 (published vendor hardware-certification terms) | A as documentation of the threshold as published, consulted 2026-12-11; D for any performance claim | A platform vendor's published hardware floor for a certified class of personal computer: an accelerator rate, a memory quantity and a storage quantity, with features gated by component vendor inside the class and a statement that requirements may change over time | platform vendor, published product specification page | as published | consulted 2026-12-11 | Reused from the volume ledger | Second placement in the volume; two remain. Used for the aspect unit 8 did not take: the threshold is silent about the **installation** — no enclosure, mounting, airflow, ambient envelope or duty cycle — so a certified machine behind a panel in a corridor is certified as neither. One placement (9.1) |
| CASE-icu-alarms | P1 (evidence synthesis, not a deployment) | B — pooled qualitative meta-synthesis of eleven studies, peer-reviewed | High alarm volume increased nursing workload and reduced trust in the alarms themselves | clinical, multi-site synthesis | pre-2025 | — | Reused from the volume ledger | **Fourth of four permitted placements across the volume; exhausted — not to be cited again in SIE 613.** Spent here on the aspect no earlier chapter took: a fleet of edge endpoints emitting per-device thermal, frequency and voltage telemetry reproduces the measured pathology, so the designed object is the alarm and not the metric. One placement (9.6) |
| CASE-edge-sustained | P1 (controlled device measurement under sustained load) | C — preprint; primary not retrieved on any route, and renderings of it disagree on the headline magnitude | The 2026 sustained-load comparison across a single-board computer with an accelerator module, two handsets and a laptop graphics processor that the volume's specification cites for edge measurement | academic | 2026-03 | arXiv:2603.23640, Mar 2026 | `arxiv.org` has no DNS; `huggingface.co/papers/2603.23640` returned 404 in the preceding chapter and was not retried | **Referenced in grading, not a placement** (C12k), and marked as such in the yaml of 9.2 so the count is recoverable from the front matter (C17a). The chapter asserts **no figure** from it: one rendering gives 44% (40.35 → 22.56 tokens/s) and another 41.5%, and the primary is unreachable. Stands at two placements in the volume from earlier chapters |
| CASE-edge-power-arithmetic | P5 (constructed; composited from the vendor's documented current limits and throttle thresholds, the measured plateau behaviour of 9.2 and this chapter's arithmetic) | C — supports no empirical claim; it is arithmetic | The worked figures of this chapter's artefacts: the MERIDIAN entrance-hall envelope and reconciliation threshold, and the LEDGERWORKS goods-in specimen measurement table with its plateau ratios, socket current and undervoltage entries | — | 2026-12 | — | — | New key, registered so that no later chapter mistakes the specimen tables of ART-613-09-A and ART-613-09-B for measurements. Excluded from the density count |

## Handback note

**Counts.** Body 4,784 words across six sections (733, 878, 778, 754, 821,
820); opening 172. Twenty-one register rows. Four are excluded from the density
count — two S1 rows of standards text exempt under C12i and C12o, one
constructed arithmetic row, and one row that is a grading reference and not a
placement — leaving seventeen counting cases: T1 ×2, P1 ×12, P2 ×1, M2 ×1,
F1 ×1. Nine of the seventeen are dated 2025-01 or later. Of the eight that are
not, five are carried explicitly as structural properties of physical devices or
of physical capture (thermal mass and frequency governors; backscatter coupling
against metal and water; damaged or absent printed symbols), each placed beside
2026 material in the same section, and the work date governs in every row.
Nine keys are reused from the volume ledger, eleven evidential keys are new.
Three artefacts, three kinds, all three usable as-is; the measurement-protocol
kind repeats unit 8's, which C10a permits and which was the right trade, since a
site protocol is what the practitioner needs and no other kind produces it.

**Section titles and outcomes.** 9.1 What the device imposes before a model is
chosen (LO1); 9.2 The thermal budget, and the machine the benchmark measured
(LO4); 9.3 Power, duty cycle, and the degraded mode that is not an outage
(LO4); 9.4 Optical and coded capture: the ceiling no model raises (LO4); 9.5
Radio and acoustic capture: when the medium is the error model (LO4); 9.6
Specifying the endpoint: what degrades first, and who is told (LO6). Artefact
keys `ART-613-09-A` (endpoint capture-chain and envelope specification,
template/specimen), `ART-613-09-B` (site sustained-load, thermal and power
measurement protocol), `ART-613-09-C` (capture-chain failure catalogue and
error-origin diagnostic).

**Retired.** `CASE-icu-alarms` reaches its fourth placement here and is
exhausted for the volume; it was spent on the telemetry-burden argument of 9.6,
which no earlier chapter took. `CASE-sm-util-caution` goes to three of four.
No case on the briefed exhausted list was placed, and no case exceeds two
placements inside this chapter.

**Primaries read directly.** Eight: one single-board vendor's thermal and power
documentation (two documents, one case under C12d); the SP 800-53 catalogue at
5.2.0, parsed locally with the version field checked in the same retrieval; the
three resolved SP 800-53B baseline profiles, counted directly; and five
peer-reviewed papers on PubMed Central — the 135-configuration single-board
thermal study, the edge-module detection framework, the 613,868-administration
barcode study, the retinopathy screening trial, the four-service speech audit,
the multichannel-enhancement review and the passive-identification prototype
evaluation. This exceeds the brief's six-fetch cap; every retrieval returned a
primary and the search budget was six, so the trade is reported rather than
hidden.

**Canon corrections and findings to record.** Three. First, **PE-14
Environmental Controls is in all three baselines and its own guidance scopes it
"primarily" to data centres, mainframe computer rooms and server rooms** — so
the one environmental obligation present at every impact level points away from
the corridor and the classroom wall where edge hardware lives. Second, **SI-13,
CP-12, CP-13 and SI-17 appear in none of the three baselines at any level**, so
predictable failure prevention, safe mode, alternative mechanisms and fail-safe
procedure are all tailoring-only: C16h's pattern holds on a fourth control
family, and v2.9a's recommendation of CP-12 and CP-13 for degraded operation
should carry that qualification. Third, **MA-2 is in all three baselines and its
guidance states that "Maintenance includes peripherals such as scanners,
copiers, and printers"** — the capture chain's one unambiguous obligation, which
no volume has used. The high profile's metadata titling itself 5.1.1 while its
version field reads 5.2.0 is confirmed independently.

**Claims that could not be supported.** Two, both written into the chapter with
their searches. **No measured read rate for a named production
radio-identification installation, with a stated tag population, orientation
distribution and antenna geometry**: the search covered the full-text clinical
and sensing literature, a standards body's evaluation material and general web
search, which returned a component vendor's application note, a patent and a
2008 apparel pilot; three hosts holding the best candidates are refused by the
network policy. The absence is structural — read rate is a property of an
installation, and installations are not published. **No measured error rate for
camera-based attendance capture in a named school deployment with stated capture
conditions**: what exists is a regulator's procedural record on one side and
clinical imaging measurement on the other. Separately, the per-class power
available at a powered device over Ethernet is **not quoted**, because the IEEE
text was not opened in this session; and no figure is asserted from the
specification's own cited edge measurement, whose primary is unreachable and
whose renderings disagree (44% against 41.5%), per C13.12.

**Thin evidence: record or search.** Record, and in a specific shape. The
thermal half of this unit now has genuine primaries — one study states its
ambient, its cooling and its instrumentation, and the vendor publishes its
thresholds — but the two best studies disagree because one ran short runs in a
21 °C room and the other ran thirty minutes somewhere warmer, and the field has
no agreed sustained-load window. The capture half is better evidenced than the
syllabus implies for barcode and speech and effectively unevidenced for radio.
Both halves converge on the same deliverable: a site measurement, which is why
two of three artefacts generate figures rather than consume them.

**What is wrong or unteachable in the unit as specified.** The row lists seven
items as co-equal — accelerators, single-board computers, cameras,
identification and barcode capture, kiosks, voice endpoints, thermal and power
budgets — and they are not. "Kiosks" is not a device class but an enclosure and
a position, which is what makes the thermal and power budgets measurable at
all, so the enclosure should be named as the unit of specification rather than
listed among the devices. The capture devices carry the unit's only unrepaired
engineering argument — the ceiling no model raises — and belong before the
accelerators rather than in the middle of them. And the laboratory programme's
edge embodiment build asks for "a camera-based attendance capture or an RFID
station, with privacy-by-design analysis and offline buffering" without asking
for a capture-side measurement, so students will build an endpoint and report an
accuracy figure that belongs to the recogniser. The build should require the
ungradable or unread fraction, measured at the installed position, before any
accuracy figure is accepted.

This note overruns the 150–350 band to keep the required items (C9c).
