# TODO

## Open

- [ARJ] On 17 December 2026 the site loaded without any interactivity: GitHub Pages served `_assets/rolldown-runtime-B0Z9INg1.js` as an empty file although the `gh-pages` branch holds it in full (901 bytes), so the module import failed. A Pages rebuild of the unchanged branch fixed it. Option: a post-deploy step in the workflow that fails if any `_assets/*.js` the front page imports is served empty. Ten `_assets/*-BvRk9kiK.js` stubs are empty in the build itself and are harmless.

## Done 2026-12-13

- Acoustics: new subsection "Colour and change over time" (anchor `noise-over-time`), with the
  vertical (spectrum, colour) and horizontal (change over time) dimensions of noise, stationarity,
  and a figure of one pink noise with three envelopes (steady, swelling, bursts). Written so that
  Alexander can point a journalist to it.
- Listening: standing still during a soundwalk, linked to the micromotion section, and a fourth
  step in the soundwalking exercise.
- Glossary: Stationary.
- App: `timbre-in-time` now has all five noise colours of the acoustics chapter (white, pink,
  brownian, blue, grey), generated in the frequency domain as in the chapter; octave-band slopes
  measured in node.
- App: `apps/timbre-in-time/`, one source shaped by an envelope, three LFOs and random events,
  with a scrolling level trace and spectrogram; linked from acoustics (exercise after "Colour and
  change over time") and electroacoustics (after the ADSR figure), listed in `apps/README-content.md`.
  Checked headless in Chromium through all presets, no script errors; not yet heard on speakers.
- Listening: the Deichman library performance (Still Standing, "Standing still together") as
  evidence that walking and standing differ between people too.

## Done 2026-12-11

From the harmonisation review of the MUS1053V Motion Capture and MUS1054V Pupillometry courses
(`Undervisning/2027v/Pupillometry/drafts/2026-12-10-ssm-harmonisation.md`):

- The body: five categories of music-related body motion. Sound-modifying actions (shaping a
  sound once it sounds, such as vibrato) are separate from sound-producing ones (selection and
  excitation); sound-facilitating actions include positioning the elbow. The figure has five
  boxes, and the summary and glossary follow. The two courses' dictionaries use the same five.
- The body: markerless capture jitters by more than standstill sway, so it does not suit
  micromotion, and the model version should be reported. The Musical Gestures Toolbox is named
  after videograms and motiongrams.
- Vision: the tracker table gives glasses 60–200 Hz and 1–1.5°, as MUS1054V step 4.5 does, and
  a row and a paragraph on VR and MR headsets (`Schuetz2022`, checked on Crossref).
- Machine listening: FAIR principles (`Wilkinson2016`, checked on Crossref), licences and
  pseudonymised data. Glossary: FAIR principles, Licence, Markerless motion capture, Metadata,
  Paradata, Pseudonymised data, Sound-modifying actions; Micromotion says motion; Sampling rate
  covers motion and pupil size.
- The HTML build is clean. Committed, not pushed.
- [ARJ] Push and deploy.
- [ARJ] The body says "around 5 mm/s of head sway" for the 700 people in the Championships of
  Standstill; MUS1053V step 5.7 gives 6.5 mm/s for the first study with 91 participants. Where
  does 5 mm/s come from? Recommendation: cite the source, or add the 6.5 mm/s of the first study.
- [ARJ] Is "After Jensenius2022" still right for the five-category figure, or should it read
  "Adapted from"? Recommendation: "Adapted from", if the 2022 book has four categories.

## Done 2026-12-06

- The hand synth (`book/apps/hand-synth/`) has six modes: Simple, the default the book describes,
  and Additive, Vowel, Ten strings, FM and Wind, which use every tracked point of both hands; a
  live spectrum, snap to scale, a limiter, and a camera-free self-test (`?selftest`) that passes
  in all six modes. A clause on the modes in `README-content.md`, `intro.ipynb` and
  `the-body.ipynb`.
- All 35 apps follow the book theme (MyST book-theme tokens for the interface, matplotlib's default
  colour cycle for plots, as in the chapter figures); the spec is `book/apps/STYLE.md`. Checked in
  headless Chrome at 1280 and 390 px, light and dark: no console errors, no sideways scrolling.
  The eye tracker no longer throws when the colour scheme changes at load. Pushed and deployed.
- [ARJ] Try the new hand-synth modes with a camera.

## Done 2026-12-03

- The brain: a figure "Each method trades time for space" (EEG, MEG, ECoG, fNIRS, fMRI, PET on log axes of temporal and spatial resolution, drawn in the notebook, after Churchland and Sejnowski 1988) and a paragraph that adds PET and ECoG, in "Comparison of brain activity measurement methods". Prompted by the slide "Every method trades time for space" in the HumanLab PhD course deck of 3 December 2026 (EEG and fNIRS part). [Credit the slide's author in the caption? Recommendation: ask David Thornton and Franziska Köder who made it, and add "and a slide by …" if they wish.]
- Vision: a subsection "Reading a pupil signal" under Pupillometry (slow response, light against effort, baseline, tonic and phasic, blinks and foreshortening) with a simulated figure, from Franziska Köder's pupillometry slides in the same deck; Mathôt et al. 2018 and Kret and Sjak-Shie 2019 added to `references.bib` (checked on Crossref). The HTML build passes and the citations render.
- New app `book/apps/body-tracker/`: MediaPipe Pose Landmarker (tasks-vision 1.1.1, lite model
  5.8 MB) on the webcam or a local video file, with spatial (trails), temporal (speed or height)
  and spatiotemporal (posegram) views and CSV export. Linked from the markerless section and the
  Explore box of `the-body.ipynb` (exercise `exercise-body-tracker`) and from the intro's app list.
  The HTML build passes; a headless Chromium test found the dancer in 30 of 30 frames of
  `dancer.avi`. The book ships no example video, so there is no "Use the example video" option;
  [I recommend adding a short clip of one person to `book/apps/` if you want that option.]
  The chapter does not use the spatial/temporal/spatiotemporal terms; the app explains them itself.

## Added 2026-11-07, from a doctoral thesis on social dynamics of musical interaction

Three entries at the end of `book/references.bib`, none cited yet.

- [ARJ] `the-body.ipynb` or `time-and-rhythm.ipynb`: a worked example of measuring ensemble
  coordination, a string quartet's head sway compared with windowed cross-correlation and Granger
  causality (`Wood2022`), with `Dean2016` on what cross-correlation cannot separate, for instance
  two people each following the music rather than each other.
- [ARJ] `time-and-rhythm.ipynb`: timing measured by hand-annotated beats snapped to MIDI onsets
  from a Disklavier, with inter-rater agreement reported (`Wood2026Audience`, a preprint).

## Done 2026-11-21

- Virtual pitch, after a student who hears the partials as chords rather than "Fader Jakob":
  `harmony-and-melody.ipynb` (Pitch intro, the paragraph after the third demo, the figure
  caption) and `psychoacoustics.ipynb` ("Missing fundamental") now say "most listeners" and name
  the fundamental/spectral listener difference; `Schneider2005` added to `book/references.bib`.
  The HTML build passes and the citation resolves in both chapters. Committed as fc22dbf5.
- Note and tone, after the same student: `harmony-and-melody.ipynb` now says "tones" for the heard
  sound in Pitch class, Chords, Gestalt, the tuning comparison and the harmony introduction, and
  the definition box adds that everyday English uses "note" for both, and that a score indicates timbre only as a category. The HTML build passes.

## Done 2026-11-07

- `listening.ipynb`, "Concert listening": Turino's presentational and participatory performance in one sentence after the moving-audience sentence, and a closing question added to the sitting-still exercise; `Turino2008` added to `book/references.bib`. The HTML build passes and the citation resolves. Uncommitted, together with the Wood entries above.
