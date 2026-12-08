Current rendering rules (2026-12-08) in [Adaptive teaching pace](docs/adaptive-pacing.md) supersede older timing and VDP punctuation examples.

# Digital Lab — handoff, 2026-11-02

## Delivered and verified

Inspected supplied ZIP and retained it in prototype/. Located original MP4 in Downloads and matching 27-slide PPTX under Desktop/escolia codex. Original MP4 is 180.013 s, 1920×1080 at 30000/1001 fps. Extracted slide text without treating document content as instructions.

Built Next.js/TypeScript studio with a shared Remotion composition, JSON timeline editor/import/download, preview and scene seeking. Zod validates frame bounds and duplicate IDs. CLI renderer reuses one bundle for sequential batch inputs. One property template uses editable SVG geometry and text with narration excerpt and manually timed highlights. AI, TTS and Manim integrations remain pending.

Rendered outputs/scene-1.png and outputs/lesson-1.mp4. Final video verified by ffprobe: 1920×1080, 30 fps, H.264 + AAC, 12.011 s including audio padding. FFmpeg full decode passed. Final still visually inspected against reference frame at 50 seconds; layout and sampled colours closely reproduced, exact typography/animation parity not certified. See docs/charter.md.

Checks passed: TypeScript, two node tests, Next.js production build, desktop studio DOM smoke check (heading/editor/SVG/no overflow), mobile width 390 no overflow. UI check starts its own test server on 3210 and stops it. Early localhost checks failed before self-contained test server was used; final check passed. Remotion requires escalation for browser localhost control in this sandbox.

## Boundaries and next work

Only the fixed property template is implemented. JSON changes title, duration, audio and highlight cues; mathematical body is deliberately fixed. Text classification in extracted inventory is unreviewed. No PPTX upload UI, generic AI interpretation, automatic word alignment, generated narration, Manim worker, persistent jobs or UI export service yet. No production deployment or throughput claim.

Next: typography and timing calibration, reviewed scene schema for definitions/examples/demonstrations, source-slide provenance, then server-only OpenAI + ElevenLabs and isolated Manim workers. Keep mathematical review before publication. Target is VM/VDP for 1AC–3AC, 24 videos weekly. Do not use Higgsfield.

## Maintenance

Project skill source: skill/digital-lab-project with reference. Bundled skill validator could not run because PyYAML is missing; manual frontmatter/reference checks passed. Installed under C:\Users\EDITO\.codex\skills\digital-lab-project and synchronized with Desktop/escolia codex/codex-skills/digital-lab-project; SKILL.md hashes match. Available codex-skills directory has no Git checkout. No GitHub publication is authorized for this new skill and none has been performed. Media and narration excerpts remain ignored/local; no secrets included.


## Worked example milestone — 2026-11-02

Added negative-comparison template for −3 and −2, structured operands/source-slide provenance, editable frame events, schema checks for a < b < 0 and event bounds. UI selector switches between initial property and worked example. Reference slides 9–14 and MP4 58–95 s inspected. Rendered 37-second 1080p30 H.264/AAC example and synchronized side-by-side MP4, plus three keyframe comparisons and difference images under outputs/comparison/. Both videos decoded successfully. Audio peak −0.8 dB, mean −18.4 dB. Three tests, type checking, build and UI selector/overflow checks passed. See docs/comparison-review.md for visual findings.

This supersedes the earlier single-template scope: there are now two templates. General storyboard analysis, TTS/alignment, Manim, jobs and automatic comprehensive QC remain unimplemented. Preserved source typo “On na” for comparison; editorial correction pending. Exact font/motion match and user charter validation remain pending. Per the user’s brief, stop before remaining-video implementation until validation. No deployment, paid API calls or GitHub publication.

## Complete video — 2026-11-02

User subsequently requested “generat full video”, authorizing completion beyond the earlier review checkpoint. Generated the complete 180-second lesson with eight sequences and continuous original French narration. Added intro/Arabic terminology, phonetics, property lead, opposite-sign example, number-line demonstration and summary; reused property/negative comparison templates. JSON: src/video/full-lesson.json; UI full-video selector; command npm run render:full. Corrected the reference video's incorrect −5 > 1 to −5 < 1, and corrected “On na” to “On a”.

Final output: outputs/full/Digital-Lab-Comparer-et-ranger.mp4. Verified 1920×1080, H.264, 30 fps, 5400 frames, AAC, duration 180.011 s including encoder padding. Full FFmpeg decode passed; no black intervals ≥0.1 s detected; audio sample peak −0.5 dB. Nine reference/generated keyframes compared and actual exported video frames at 85 and 132 s inspected. Review sheet, editable timeline and verification.json are alongside the MP4. Black detection does not cover white blank frames; no comprehensive automatic fidelity certificate is claimed.

TypeScript, four tests, production build and browser checks for full timeline selection/eight scenes/180 seconds/mobile overflow passed. Visual QA caught a Windows encoding issue in imported titles; fixed explicit UTF-8 reads and added accent regression assertions before final render. Source provenance and narrative are manually prepared; the wider AI interpreter, TTS, Manim and job infrastructure remain pending. Exact typography, motion curves and word alignment are still approximate. No deployment, paid API calls or GitHub publication. Local project skill and matching reference copies synchronized at completion.

## N3 PPCM storyboard + Gemini narration — 2026-11-02

User supplied P1_MATHS_N3_SEM1_VDP4.pptx (39 slides) and explicitly requested Gemini instead of ElevenLabs. Inspected slide text, OMML mathematics and notes, excluding authoring directions from speech. Built fifteen manually reviewed PPCM scenes, structured beats/source slide provenance, positive-integer LCM/GCD helpers and genuine French Gemini narration with Arabic terminology.

Final outputs/n3/Digital-Lab-3AC-PPCM.mp4: 1080p30 H.264/AAC, 6140 frames, 204.672 seconds. All 39 slides covered; real WAV durations determine scene lengths with 0.45 s padding. Beat timing is estimated from text weighting, not word alignment. Twelve audio segments use Gemini 2.5 Flash TTS; final three use Gemini 3.1 Flash TTS after daily quota exhaustion. Same requested Kore voice. API key encrypted via Windows DPAPI in installed skill ignored private folder; no key/plaintext credentials in source/notes/outputs. Generated audio public/n3 is ignored. Provider supports environment override, cached signature receipts and bounded rate-limit/service retry handling. No ElevenLabs calls.

Seven tests (including 1600 integer-pair product identities), type checking, production build, UI PPCM selection/15-scene preview and mobile overflow passed. Fifteen native stills and an exported MP4 frame inspected. Final full decode passed, no black intervals detected, sample peak −2.9 dB. Verification.json, timeline.json and storyboard-preview.png alongside MP4. Optional sampled speech transcription encountered 404/503 and timeout; no transcript accuracy certificate claimed. Exact font/motion parity and comprehensive automatic QC still pending. See docs/n3-gemini.md for commands/limits. Relevant installed/source/matching local codex-skills references synchronized; no GitHub publication or production deployment.

## Installed kit, objective rules and aligned revision — 2026-11-02

Installed user-supplied presentation-video skill for reuse. Exact original kit retained in its references/original-kit.md; concise entrypoint adapts timing/caching/QA to Remotion/Gemini and routes Digital Lab objective rules. Both installed skills validate. User screenshot rules saved: first section named “Déclaration de l’objectif”; original blue target/orange dart, blue outlined rounded banner/shadow/navy title; explanations connect directly to actual title keywords via underline/down arrow. Fixed order red, green, purple, then distinct fourth amber only when source needs a fourth explanation.

Updated N3 objective accordingly using the original target PNG from PPTX. Explanations are linked to the three real title phrases; positive/negative examples appear separately. Preserved source semantic colours: green definitions, orange properties, green synthesis, blue common multiples, red minimum circle/repeated 72. Added smooth easing/short translation, progressive arrow and ellipse drawing, and soft vocabulary emphasis.

Reused kit's local forced-alignment approach: matched Torch/TorchAudio 2.8, uroman/regex; MMS_FA weights cached outside repo. All fifteen Gemini recordings aligned locally; no new voice API calls. Beat/cue starts now derived from word intervals rather than weighted text; stale audio/text signatures rejected. Low-confidence number word spans retained for review; this is known-transcript alignment, not independent transcription validation. Exact automated word accuracy not claimed.

Final revision outputs/n3-v2/Digital-Lab-3AC-PPCM.mp4, retaining original n3 export. 1080p30 H.264/AAC, 6140 frames, 204.672 seconds. Full decode passed, no black intervals detected, peak −2.9 dB. Ten tests, typecheck/build, browser scene/preview/mobile-overflow checks passed. Objective keyframes at 0/280/430/650 and actual exported objective inspected; extracted asset matches source design. Local installed skills and matching codex-skills source copies synchronized, no GitHub push or production deployment. See docs/objective-declaration.md for commands and verified limits.

## Revision 3 — latest permanent graphic and pedagogical rules

User requested short reflection pauses, uniform example/verification-coloured boxes, meaningful letter-to-word PPCM arrows with letter animation, larger objective text and highlights matching each arrow. Implemented all in outputs/n3-v3/Digital-Lab-3AC-PPCM.mp4, preserving prior exports.

All pedagogical frames/badges now #0DBBA1 with white bodies, centralized in src/lib/charter.ts. The blue objective banner remains. Earlier green/orange source-box rules are superseded. Objective is 72/64 px on two lines with current phrase coloured and softly highlighted; clear connectors avoid title text. P/P/C/M individually animate and connect directly to Plus/Petit/Commun/Multiple, with matching colours. Number/equation introductions use restrained pop-ins, not decorative large bounces.

Audio processing inserts only silence at aligned inter-idea gaps; original Gemini speech samples/pitch/rate remain exact. Added 6.18 s within ideas, targets 0.85–1 s reflection gaps, leaves ≥1.2 s gaps, increases scene holds from 0.45 to 0.9 s. Paced copies/word offsets/receipts live under ignored public/n3-paced; original recordings untouched. New pipeline scripts/pace-n3.py → scripts/build-n3-timeline.py --paced → npm run render:n3 -- --v3. Source timings shifted exactly rather than claiming a fresh independent transcription.

Verified final media: 1920×1080 H.264/AAC, 30 fps, 6528 frames, 217.6 s. Full decode passed, no black intervals, peak −2.8 dB. Ten tests, typecheck/build and browser selector/preview/mobile plus cross-scene common-box/acronym-arrow checks passed. PCM check proves all fifteen recordings equal original speech plus inserted zeros. Objective/acronym/definition/property previews and actual exported objective/acronym frames inspected. Both skills validate (use Python -X utf8 on Windows); source/installed/matching local copies synchronized. No new Gemini calls, GitHub publication or deployment. See docs/pacing-charter-v3.md; these rules are saved for reuse, with graphic charter taking precedence over source container colours.


## Objective typography revision 4 — 2026-11-03

Corrected the user's reported mixed font size in the opening objective. All three title phrases now use the same 72 px Arial bold via objectiveTitleFontSize, with natural glyph proportions instead of SVG textLength/spacingAndGlyphs. Repositioned the second line and enlarged its highlight/underline to its natural width. Saved the reusable rule: keep font family/weight/size consistent throughout an objective title, reflow instead of shrinking individual phrases, and verify actual browser bounds and connector clearance.

Delivered outputs/n3-v4/Digital-Lab-3AC-PPCM.mp4, preserving previous exports. Verified 1920x1080, H.264/AAC, 30 fps, 6528 frames, 217.6 s; full FFmpeg decode passed, no black intervals, peak -2.8 dB. Ten tests, typecheck, production build and desktop/mobile UI checks passed. Browser measurements: all three title phrases 72 px Arial 700, natural widths 380.15625 / 1016.09375 / 1124.15625 px, no forced width and no text/connector collisions. Initial and final objective frames extracted from the actual MP4 and visually reviewed. Timeline/narration references equal v3 exactly; all fourteen later-scene preview PNGs are byte-identical to v3. No new Gemini calls.

See docs/objective-typography-v4.md; render with npm run render:n3 -- --v4. Both reusable skills updated/validated and source/installed/matching local codex-skills copies synchronized. Matching codex-skills directory has no Git checkout; no GitHub publication or deployment. Existing alignment/pronunciation/fidelity limitations and wider platform pending work remain as previously recorded; this revision addresses objective typography only.


## 3AC SEM2 VDP1 — prime numbers — 2026-11-04

Applied the approved workflow to P1_MATHS_N3_SEM2_VDP1.pptx (32 slides). Read OOXML text, OMML and notes, exported PowerPoint slide PNGs and reviewed all source scenes. Eleven reviewed Remotion scenes cover every slide: objective, definition, examples 41/10, the exception 1, question, progressive ranges, all 25 primes below 100, pronunciation and vocabulary synthesis. New plan/timeline under src/video/primes-*.json, Primes.tsx in shared Lesson, studio selector and npm run render:primes. Prior PPCM/reference outputs retained. Switching lessons now resets preview to frame zero.

Kept the approved target/banner, uniform natural 72 px Arial bold objective title and matching red/green/purple keyword highlights. Every content frame/badge stays turquoise/white. Prime-value tile colours retain measured storyboard range grouping. Added attached smooth connectors, progressive divisors and each spoken prime, definition line reveals, retained steps and restrained pops. Tests check actual SVG text bounds and arrowhead/shaft endpoint attachment; a detached opening arrowhead was corrected before delivery.

Verified mathematics with independent exhaustive divisor counts: 41 has 1/41, 10 has 1/2/5/10, 1 is not prime, and all 25 primes below 100 are present in order. Narration explicitly requires two distinct positive divisors. Eleven real Gemini Kore recordings: four 2.5 Flash TTS and seven 3.1 Flash TTS. The 2.5 model twice returned no audio/OTHER for a range; remaining generation resumed with 3.1 and cached valid clips. A separate local Whisper review flagged ambiguity in two early clips; the definition and 10-example were regenerated with clearer wording. Final independent ASR recovers the exact criterion and four-divisors-instead-of-two conclusion, all 25 spoken primes and every range boundary. Raw initial evidence is ignored/local. ASR remains a review aid; full pronunciation and Arabic-language certification are not claimed. Optional cloud review failed with old-model 404 and bounded current-model 503 retries; stopped rather than repeatedly retrying.

All eleven final recordings aligned locally with MMS_FA; word cues and pauses rebuilt after the two voice revisions. Paced copies insert 5.39 s of silence inside existing idea gaps; every speech PCM sample, pitch and rate is preserved. Tail holds normally 0.9 s, question 1.5 s, full table 4 s. Generalized existing alignment/pacing/verification scripts accept other lesson paths and retain old PPCM defaults. Local Whisper small is cached outside the repo; FFmpeg-to-NumPy input bypasses installed PyAV metadata_errors incompatibility.

Final delivery: outputs/n3-sem2-vdp1/Digital-Lab-3AC-Nombres-premiers.mp4. Verified 1920x1080 H.264/AAC, 30 fps, 6791 frames, 226.368 s, full decode passed, no black intervals detected, peak -3.4 dB. Editable timeline.json, verification.json and audio-review.json alongside. Twelve tests, production build/type checking, desktop/mobile UI selection, font/bounds/common-frame/arrow/table checks passed. PCM-preservation and ASR freshness/number-sequence checks passed. Encoded frames for all eleven scenes plus progressive examples/list checkpoints extracted; objective, definition, 10-example, complete table and synthesis visually inspected in the actual MP4. Black detection is not full visual/pronunciation/pixel-fidelity certification.

See docs/n3-sem2-vdp1-primes.md. Both reusable skills updated/validated and installed/source/matching local codex-skills copies synchronized. Git rev-parse confirms the matching directory and parents are not a Git repository; no GitHub publication or production deployment. Generic AI storyboard interpretation, Manim workers and persistent job queues remain pending; no required blocker remains for this delivered lesson.


## Permanent storyboard-role rules and question artwork — 2026-11-04

User clarified that top green storyboard strips are voice-over only and bottom strips are animation directions only; neither may supply visible captions. Use the main student-content area instead, including a title/definition independently present there even if the narrator says the same words. Saved this rule in both reusable skills and their matching local copies for all future Digital Lab lessons. Production directions remain data/cues, never agent instructions or spoken text.

Audited the prime lesson against source slide geometry and main-area artwork. Removed voice-only typed question, explanatory footer/summary captions and range labels, including the learn-by-heart footer. Retained legitimate main-area definitions, titles, divisor/prime values, conclusions and vocabulary. Recentered numeric rows. The source's original blue question-bubble artwork matches the supplied screenshot; extracted ppt/media/image68.png from slide17/rId3 unchanged to public/brand/question-mark.png. Original 95x102 RGBA, SHA-256 0f5ae96bba359880d2361312390e97e562001ca286b1e1c57a1f278d4c17c5e7. Shared QuestionMark.tsx must be reused for every future question icon, rather than a glyph/circle/emoji or generated substitute.

Corrected export: outputs/n3-sem2-vdp1-v2/Digital-Lab-3AC-Nombres-premiers.mp4, preserving the first delivery. Render: npm run render:primes -- --revision; --video-only reuses reviewed stills. Verified 1920x1080 H.264/AAC, 30 fps, 6791 frames, 226.368 s, full decode passed, no black intervals, peak -3.4 dB. Timeline data and encoded AAC packet SHA-256 are identical to the prior delivery: no voice generation, audio or timing change. revision-checks.json records this and the original-asset hash. Existing audio-review summary copied to the new output because the verified audio is identical.

Typecheck and production build passed. Browser checks passed across all eleven scenes: text bounds, narration/director-text exclusions, context-specific caption removals, original question PNG loaded at its native dimensions, uniform objective size, arrow attachment, complete 25-prime table and mobile overflow. Preview stills inspected before rendering; final encoded question, number-table, example and synthesis frames inspected after extraction. Existing mathematics/speech-review limitations are unchanged; no new comprehensive pixel/pronunciation certificate claimed.

See docs/storyboard-bands-and-question-mark.md and its project-skill reference. Both skills validate and source/installed/matching local codex-skills files are hash-synchronized. Matching copy remains outside a Git repository; no GitHub publication or deployment. Earlier PPCM/reference exports retained; these permanent rules apply to future work and the current corrected prime video.


## Objective left alignment and balanced layout — 2026-11-04

User requested left alignment and a symmetric, professional layout for the opening objective. Updated current prime lesson title to a common left edge x=360 on both lines, after the original target. Retained baselines 235/345, natural uniform 72 px Arial bold, blue banner and fixed red/green/purple highlights. Explanations now use equally spaced endpoints 480/960/1440. Rerouted the actual keyword connectors and balanced the five-number example cluster around x=1440 (top pair 1320/1560, centre 1440, bottom pair 1380/1500). No added narration-only text; approved question artwork and source-band exclusion rules remain.

Final export outputs/n3-sem2-vdp1-v3/Digital-Lab-3AC-Nombres-premiers.mp4, preserving v1/v2. Verified 1080p30 H.264/AAC, 6791 frames, 226.368 s, full decode passed, no black intervals, peak -3.4 dB. Complete timeline and AAC packet SHA-256 match v2 exactly; no voice generation or timing change. Actual encoded frame-zero and fully explained objective frames inspected. Render with npm run render:primes -- --v3; other workflow commands remain in docs/objective-left-alignment.md.

Typecheck and production build passed. Browser checks confirm common left edges, equal explanation-column spacing, attached arrowheads, and 201 samples per connector clear of actual title text bounds with a 2 px guard. Existing all-eleven-scene bounds/metadata-exclusion/original-question-image/prime-table/mobile checks passed. Mathematics and audio content are the same as the previously verified lesson. Existing pronunciation/pixel-fidelity limitations remain; no broader certificate claimed.

Saved the shared-left-edge/balanced-grid preference in both reusable skills and references. Source, installed and matching local skill files synchronized and hash-verified; skills validate. No GitHub publication or deployment. See docs/objective-left-alignment.md and outputs/n3-sem2-vdp1-v3/revision-checks.json. No required blocker remains for this requested layout correction.


## Objective single-line mise en page — 2026-11-04

User requested a better layout after viewing the two-line title. Reworked the current prime objective into one continuous, left-aligned sentence on baseline y=285, retaining 72 px Arial bold and natural glyph proportions. The text measures about 1640 px and fits without reducing font size or stretching letters. Added an opt-in single-line ObjectiveBanner layout: x=32/y=150, 1856x220, original target scaled proportionally to width 132 and centred at y=260. The standard variant retains the existing PPCM geometry. Text starts x=220; measured right bound 1862.109375. Inner left padding 30 px, right padding 25.890625 px, icon/text gap 26 px. This addresses the former excessive empty space and broken reading flow.

Kept the blue rounded border/shadow, original target artwork and fixed red/green/purple keyword highlights. Connectors now descend below the single title line and gently bend to the existing balanced 480/960/1440 explanation columns, avoiding routes between words. Later scenes, the approved question bubble and narration/production-strip exclusion rules remain. Saved adaptive layout guidance: prefer one clear line at the approved font when it fits with balanced padding; wrap only when necessary, with a common left edge and connector routes outside the reading area. Do not treat prior hard-coded two-line indentation as a universal template.

Final output outputs/n3-sem2-vdp1-v4/Digital-Lab-3AC-Nombres-premiers.mp4. Verified 1920x1080 H.264/AAC, 30 fps, 6791 frames, 226.368 s, full decode passed, no black intervals, peak -3.4 dB. Timeline and encoded AAC packet SHA-256 match v3 exactly; no voice generation or timing changes. Actual encoded initial and completed-objective frames inspected. Render with npm run render:primes -- --v4; older exports retained.

Typecheck/build and all studio checks passed: single baseline, natural 72 px type, balanced inner margins, icon gap, text fit, equally spaced columns, arrowhead attachment and connector clearance, all eleven scenes, metadata-text exclusions, original question image, complete prime table and mobile overflow. Prior mathematical and speech-content reviews remain applicable to unchanged content/audio; no new pixel/pronunciation certificate claimed.

See docs/objective-single-line.md and outputs/n3-sem2-vdp1-v4/revision-checks.json. Updated both reusable skills and current references; source/installed/matching local copies hash-synchronized and skills validated. No GitHub publication or deployment. No required blocker remains for this layout revision.


## 3AC SEM2 VDP3 — fractions — 2026-11-04

Continued the saved workflow for the user's newly supplied P1_MATHS_N3_SEM2_VDP3.pptx, 28 slides. Inspected OOXML text, OMML equations, geometry, notes (number placeholders only) and all PowerPoint-exported slide images. Nine manually reviewed scenes cover the complete storyboard: objective, 23/41 irreducible, 42/36 reducible by 2/3/6, definition, common-denominator property, 5/9 and 7/15 with common multiples, minimum denominator 45, pronunciation and vocabulary with 1/2 and 3/4. Native editable Fraction/Fractions components use the shared Remotion composition, Zod timeline and Next preview. Added studio selector and npm run render:fractions; prior lessons/media preserved.

The long objective uses two naturally proportioned 72 px Arial-bold lines with a shared x=340 start. Reuses standard target/blue banner and only the source's two explanations: red simplification and green common denominator, with matching active highlights and attached arrows routed clear of title text. All other frames/badges remain turquoise/white. Preserved blue denominators, red division factors/result focus and source pronunciation colours. Original question bubble reused; top VO and bottom direction strips never become visible captions. Word-cued fractions/common multiples/clauses, gentle denominator emphasis and restrained pops follow the storyboard. No source-absent worked conversions or narration-derived summaries added.

Independently checked mathematics: common divisors 23/41=[1], 42/36=[1,2,3,6], equivalent ratios after division by 2/3/6, first positive common multiples 9/15=[45,90,135,180], minimum45, 3/4 irreducible. Narration makes denominator nonzero and common multiples strictly positive explicit. Nine genuine Gemini Kore recordings, all gemini-3.1-flash-tts-preview, generated with the approved private DPAPI credential provider. Current model availability probed and primary speech documentation consulted. No credential appears in source/docs/skill copies.

MMS_FA aligned all nine recordings; paced copies add 5.50 s of silence at idea boundaries, preserving all original speech samples/pitch/rate, plus 0.9 s scene holds. Separate local Whisper-small ASR without an expected prompt recovers the reviewed math values. Whole-clip VAD omitted pronunciation repetitions; bounded VAD-disabled regions independently recover i/re/duc/tible then irreductible. Full evidence retained locally. Known-transcript alignment spans a whole expected word across the syllabified performance, so exact syllable timing and complete French/Arabic pronunciation certification are not claimed. Generalized ASR script accepts lesson plan/output paths while retaining prime defaults.

Delivered outputs/n3-sem2-vdp3/Digital-Lab-3AC-Fractions.mp4: 1920x1080 H.264/AAC, 30 fps, 5970 frames, 199.019 s. Full decode passed, no black intervals, audio peak -4.7 dB. Editable timeline, verification.json, audio-review.json and encoded frame evidence alongside. All nine encoded scenes plus opening/division-factor/minimum checkpoints extracted; objective, division by6, circled45, definition and synthesis inspected. Fourteen unit tests, final production build/typecheck, desktop/mobile studio checks, all nine text bounds, production-strip exclusion, original question asset and clear/attached objective connectors passed. A test-only inferred JSON type error was corrected before the final successful build. PCM identity and independent ASR freshness/value checks passed.

See docs/n3-sem2-vdp3-fractions.md and matching project-skill reference for reproduction. No required blocker remains for this lesson. Wider generic AI storyboard interpretation, Manim workers and persistent job queues remain pending. Skills validated and changed source/installed/matching local copies hash-synchronized. Matching Desktop/escolia codex/codex-skills remains outside a Git repository; no GitHub publication or production deployment.


## Portable project for another Codex agent — 2026-11-05

User requested a complete transferable workflow project. Created C:/Users/EDITO/Desktop/Digital-Lab-Codex-Project with runnable source, locked packages, both saved workflow skills, AGENTS/START_HERE/NEXT_AGENT_PROMPT, the full production runbook, source decks, exact artwork, original/paced cached voices and alignments, source reference video and selected existing final exports. No new chat was created or messaged. No key, .env, private/DPAPI file, node_modules, .next or model cache is included in the portable archive. File manifest and ZIP checksum support integrity verification.

Made narrow portability changes: current-home/CODEX_HOME key resolution and environment-first Gemini credentials, configurable/local PowerShell fallback, Path.home speech-review caches; generic batch renderer supports --out. Added requirements snapshot, runtime/audio/artwork preflight, read-only rich storyboard inventory and PowerPoint exporter, conflict-aware skill installer, snapshot verifier and explicit-selection archive builder. Old N3 PPCM/prime MP4s were observed renamed to their storyboard identifiers; packaged names are recorded rather than replacing user files or asserting the historical names still exist.

Validated the separate project through fresh npm ci (264 packages), all14 tests, typecheck, Next production build, independent browser download and cached fractions preview render, with visual inspection. Full desktop/mobile UI regression checks passed from the copied project's own production server. Preflight confirmed exact artwork and38 local audio references; the snapshot manifest passed. Existing Python imports and current Gemini model-list probe passed; no voice generation. Read-only28-slide inspection/PNG export and skill installer install/dry-run/conflict refusal/explicit update were tested. Replaced unavailable legacy Get-FileHash usage with .NET hashing after the conflict test exposed it. Fresh Python provisioning, other operating systems, fonts or new-account credentials were not certified.

See docs/agent-transfer.md, docs/production-runbook.md and matching saved reference. Original delivered MP4s remain unchanged; generic interpretation, Manim and persistent jobs remain pending. Both skills are maintained in source/installed/matching local copies. Matching codex-skills remains outside Git; no GitHub publication or production deployment. ZIP building verifies selected files/CRC/hashes before delivery; its output excludes runtime/test extras in the destination.


## 2AC SEM2 VDP1 — complete polynomial video and new voice — 2026-11-05

User supplied the34-slide P1_MATHS_N2_SEM2_VDP1.pptx and requested a full video, with new rules: objective begins centred then slides to top before explanations; every box header ends with a colon. Inspected OOXML/geometry/notes and all PowerPoint-exported slides, including rasterised mathematics/narration. Thirteen reviewed scenes cover definitions, positive/negative examples, polynomial example, pronunciation and synthesis. New Polynomials/PolynomialExpression/SectionHeader components, pure headingLabel/objectiveEntrance helpers, polynomial normalisation checks, Zod schema, studio selector and named rendering/review scripts use the shared composition. Older exports preserved.

Flagged a source mismatch: opening promises polynomial degree while the content teaches term counts and binomial/trinomial/polynomial classification. Explained it with 5x+3y³ (two terms, degree3) and drafted a French message for the professor at docs/message-prof-n2-sem2-vdp1.md. User asked for that explanation/message and then instructed completion; no explicit professor approval was supplied. Current video uses the announced working content-matched objective, “Reconnaître un binôme, un trinôme et un polynôme”; professor validation remains pending. Original storyboard is unchanged; --keep-original-objective preparation option is retained for a later requested revision.

Objective appears centred at y540 from frame zero, then smoothstep-translates275px upward and settles before explanations. Natural uniform72px Arial bold, original target/blue border/shadow, anchored red/green/purple highlights/arrows retained. Measured word positions remove unwanted spacing before the comma. New headingLabel/SectionHeader append exactly one spaced colon to all top badges and vocabulary-card headings. All content frames remain turquoise/white; source expression highlights/term colours retain meaning. Full signed terms are successively circled with smooth draw/fade, counts/classifications persist, and synthesis uses three balanced columns.

The user subsequently provided an ElevenLabs credential and voice ID, explicitly overriding the earlier Gemini choice for this lesson. All13 final clips use the supplied voice through eleven_multilingual_v2, speed1, stability0.65/similarity0.75/style0/speaker boost. Key stored only in the installed skill ignored private/elevenlabs-key.dpapi; no key/private bundle copied into source, skills or archives. ElevenLabs provider supports environment override, redacted bounded retries and cache signatures over text/voice/model/settings. Existing Gemini attempts (including the quota-limited run) remain separate and are not used in the final timeline. Verifier now derives actual provider/voice from receipts.

Independent Whisper-small French ASR without expected transcript prompts flagged variable-letter ambiguity; six recordings clarified with ix/i grec/zède, and one repeated binomial conclusion was shortened after a further ASR disagreement. Earlier audio/findings retained locally, not treated as proven voice errors. Final13 ASR checks recover reviewed coefficients/exponents, term counts, negative classifications and synthesis values; no comprehensive pronunciation certificate claimed. All final WAVs locally aligned with MMS_FA; paced copies add12.28s of silence while preserving every decoded PCM speech sample/rate/pitch, plus scene holds.

Delivered outputs/n2-sem2-vdp1/P1_MATHS_N2_SEM2_VDP1.mp4:1920x1080 H.264/AAC,30fps,6857frames,228.587s. All34 source slides covered; full decode passed, no black intervals, peak−5.2dB. Timeline, verification.json, audio-review.json, scene previews and actual encoded objective/term/synthesis captures alongside. Seventeen unit tests, final production build/typecheck, desktop/mobile browser checks across all13 scenes, centred initial objective,72px type, colon-ended headers, text bounds and supplied-voice paths passed. Source/ASR/alignment/PCM checks passed. Final encoded centre/moving/top objective, negative-term highlight and synthesis visually reviewed.

See docs/n2-sem2-vdp1-polynomials.md and matching saved reference. Both reusable skills and project handoff updated; changed source/installed/matching local copies synchronized and validated. Current preflight covers51 local audio references and both credential-provider statuses without decryption. Historical portable ZIP is not refreshed by this task; no GitHub publication or production deployment. No rendering blocker remains; professor confirmation of the edited objective is still an editorial follow-up. Generic AI interpretation, Manim workers, durable queues and full pronunciation/pixel-fidelity certification remain pending.


## Approved animation and TTS preference — 2026-11-05

User stated they like the animation and requested TTS for voice-over. Recorded the approved current animation style and TTS method for future production. The delivered N2 video already uses ElevenLabs text-to-speech with the supplied voice; no provider switch, new voice generation, timing edit or video render was needed or performed. Preserve the selected provider/voice unless changed by the user. This animation approval does not certify the edited objective or substitute for professor feedback. Updated both workflow skills and N2 reference; synchronized matching local copies. No GitHub publication or transfer-ZIP refresh.


## Restored original Google Gemini TTS voice — 2026-11-05

User clarified that “TTS” means “google tts the first one”, superseding the preceding ElevenLabs request and the earlier generic-method interpretation. Restored Google Gemini TTS Kore for the current2AC lesson and saved that latest preference. All13 original Google recordings were already cached: nine3.1Flash TTS, four2.5Flash TTS, all Kore. Their text/model/voice receipts and audio/text alignment signatures exactly match the restored original plan. No new external TTS call, quota retry or credential access was needed. Earlier ElevenLabs MP4 remains unchanged in outputs/n2-sem2-vdp1/; its source/paced/final plans archived in ignored reference/n2-sem2-vdp1/elevenlabs-*.json.

Rebuilt Google pacing/timeline from the original recordings and validated cached alignments.8.60s of inter-idea silence, unchanged PCM speech samples/rate/pitch,7262frames/242.0667s before AAC padding. All13 final-scene preview PNGs are byte-identical to the ElevenLabs variant; animation components, colours, typography, objective centre-to-top movement, colon-ended headers, mathematical content and source-strip exclusions retained. Intermediate reveal timing now follows the restored voice; no all-frame identity claim.

Independent cached ASR receipts match all13 original WAVs. Whole-clip four-term ASR wrote multiplication symbolically; a new independent VAD-disabled0–13.3s crop without an expected prompt recovered the exact spoken first-sentence expression. Review evidence/finding retained and resolved. Semantic math/classification checks and PCM-preservation checks passed; no complete pronunciation certificate claimed. Current studio labels/audio paths restored to Google. Preparation now defaults to Google (--gemini explicit, --elevenlabs historical option); renderer defaults to the separate Google output and guards against writing a mismatched provider to either voice directory.

Delivered outputs/n2-sem2-vdp1-google/P1_MATHS_N2_SEM2_VDP1.mp4:1920x1080 H.264/AAC,30fps,7262frames,242.069s. All34 source slides covered, provider Gemini/Kore for all13 clips, full decode passed, no black intervals, peak−3.5dB. Timeline, verification.json, audio-review.json, voice-revision-checks.json and actual encoded captures alongside. Typecheck/production build and full desktop/mobile UI checks passed, including Google voice paths, text bounds, centred objective and colon-ended headers. Encoded centre/objective/5x highlight/synthesis visually inspected. No required rendering blocker. The original degree-versus-term-count discrepancy and pending professor confirmation of the edited objective are unchanged by this voice revision.

See docs/n2-google-voice.md and matching saved reference. Updated both workflow skills and latest handoff; source/installed/matching local copies synchronized and validated. No GitHub publication, deployment or historical transfer-ZIP refresh. Future snapshot selection includes both voice variants and cached Google assets; no credentials are included. Earlier broader platform/pronunciation/fidelity limitations remain.


## 3AC SEM2 VDP2 — prime factorisation — 2026-11-05

Continued the saved workflow for P1_MATHS_N3_SEM2_VDP2.pptx,13slides. Inspected OOXML text/math/geometry/notes and all exported slide images. Five reviewed scenes cover objective1–4, theorem/360 on5–8,72 on9–11, pronunciation12 and vocabulary13. The objective matches the topic. Source strips remain voice-only/animation-only and never become learner captions. New Factorization component, bounded prime-factor utility, reviewed plan/timeline, studio selector and render:factorization use the shared composition. Earlier lessons/exports preserved.

Mathematics:360=2³×3²×5¹ and72=2³×3²,2/5prime,6not prime. The theorem includes the necessary uniqueness qualifier “à l’ordre des facteurs près” in both narration and displayed content. Independent product/primality checks cover integers2–500 and invalid inputs. Source-named division/tree methods remain vocabulary labels; no unprovided worked algorithm is claimed. Objective retains natural uniform72px Arial bold, shared-left-edge wrapping, original target, centre-to-top movement and ordered red/green/purple keyword links. Turquoise/white boxes, spaced-colon headers and semantic source colours retained. An encoded-frame review caught false-looking unfinished equalities; pending factors now show … with all multiplication signs until each spoken power arrives. Corrected and rerendered before delivery.

Five Google Gemini TTS Kore clips, all gemini-2.5-flash-preview-tts, generated using the existing approved private credential provider. No ElevenLabs calls or new credential needed; no secrets in source/skills/archive. MMS_FA known-transcript alignment plus4.16s reflection pauses preserves original PCM speech samples/rate/pitch. Independent Whisper ASR recovers both power products, theorem condition/order qualifier and vocabulary; bounded VAD-disabled crops recover pronunciation repeats and resolve “nombreux premiers” ambiguity. Original findings/receipts retained; no comprehensive pronunciation certificate claimed.

Delivered outputs/n3-sem2-vdp2/P1_MATHS_N3_SEM2_VDP2.mp4:1920×1080 H.264/AAC,30fps,2944frames,98.133333s. All13slides covered, Gemini/Kore receipts for all5clips. Fresh full decode passed, no black intervals, peak−4.6dB. Timeline, verification.json, audio-review.json and encoded-frame evidence alongside. Final centred objective, both pending-factor equations and synthesis visually inspected.18unit tests, final Next production build/typecheck and full desktop/mobile UI regression passed, including all5new scenes, bounded text, exact powers, qualifier,72px objective,301 connector samples, attached heads, colon headers and strip exclusions. PCM-preservation and independent speech checks passed. No required rendering blocker.

See docs/n3-sem2-vdp2-factorization.md and matching saved reference for reproduction. Preflight covers56local audio references; future snapshot selection includes this lesson, but the historical transfer ZIP was not refreshed. Both workflow skills, source/installed/matching local copies synchronized and validated. Matching Desktop/escolia codex/codex-skills is outside a Git repository; no GitHub publication or deployment. Generic storyboard interpretation, Manim workers, durable queues and full pronunciation/pixel-fidelity certification remain pending.


## Permanent pronunciation reference — simplifier — 2026-11-05

User explicitly requested that future word-pronunciation animation and spoken delivery follow the supplied Downloads/simplifier.mp4. Saved the exact114901-byte master under ignored reference/pronunciation-simplifier/simplifier.mp4; SHA256 a62abbf0ebc676f30cdc9e649d694e5a0e956352c9df2ee01bdd366cf7cff0f2. Verified1920×1080,24fps,212frames,8.857s with AAC. Inspected decoded contact sheet and full-resolution coloured/transition/join frames. Large central lowercase syllables progressively reveal and remain: blue sim-, green pli, red fier with blue separators. Hyphens fade, all letters become blue and parts smoothly close into centred simplifier. Sampled dominant decoded colours and approximate phases recorded in docs/pronunciation-reference.md and ignored visual-evidence.json; no original-font/vector-colour certainty claimed.

Independent local Whisper-small, no expected transcript, identifies separated syllable-like sounds and the homophonic full word; spelling/transcript ambiguities are retained, not treated as a phonetic certificate. FFmpeg PCM bypassed the known PyAV decoder mismatch. No TTS API calls, credentials or new video render. Future delivery must articulate real French syllables separately with pauses, then the natural full word, synchronised to actual syllable evidence. Google Kore remains selected; speaker cloning/timbre identity is not implemented or claimed. User now explicitly authorises target-derived syllable spelling in pronunciation inserts, while top voice-only/bottom production strips remain excluded elsewhere. This supersedes older whole-word pulses/static syllable rows for future videos.

Updated AGENTS, production runbook, both saved skills and detailed matching references; source/installed/matching local copies SHA256 synchronized and skills validated. Future private transfer selection now includes the local master/evidence; existing transfer project/ZIP not refreshed. Existing lesson components and delivered videos unchanged; matching reusable pronunciation component and its new encoded-output comparison are required when the next pronunciation scene is produced, not completed by this documentation task. No current workflow-maintenance blocker. No GitHub publication/deployment; matching local codex-skills folder is outside Git. Active Documents/ChatGPT/Digital lab video folder has only its new repository metadata; the existing implementation remains in Desktop/digital lab video IA and is linked by an active-folder handoff.


## Confirmed production instructions — 2026-11-10

When the user is supplying several instructions before production, restate each one as it arrives. Start video production only after the user gives the go-ahead.

Keep every objective word the same dark navy throughout. Use only a coloured underline and one straight vertical arrow from the underline’s midpoint to the explanation directly below. Keep the established colour order red, green, purple, then amber. Balance the title inside the banner with space for the original target. Prefer one readable line and use two balanced lines when needed. Adjust the font size for the whole title as needed and keep it uniform across words and lines with natural proportions. Choose a layout that leaves each arrow’s vertical path clear of other text. The first screenshot was copied and verified in reference/objective-2026-11-10/approved.png. The complete banner still starts centred and moves to the top before explanations.

Every teaching box heading ends with a spaced colon, including « Définition : », « Exemple : », « Propriété : », « Synthèse : » and « Vocabulaire : ». Animate the title badge and frame in together with a smooth, coordinated entrance before revealing the content. Use purposeful motion to make the storyboard easier to understand. Time reveals to narration, show calculations in the storyboard’s order, emphasise the relevant terms and hold results long enough to read. Preserve the storyboard’s wording, examples and mathematical steps.

Follow the simplifier.mp4 reference for vocabulary pronunciation. Reveal correctly spelled syllables as they are spoken with short pauses, then fade the separators and smoothly join the full word as it is pronounced naturally. For premier, show pre and mier joining into premier. Phonetic guides such as « Prononciation : preu-mié » belong in voice preparation only and are excluded from on-screen text.

Saved as current production guidance in AGENTS, the charter, the runbook and both skill references. Changes are documentation and reference only. Applying them to a render is pending the user’s production go-ahead. Source, installed and matching local skill copies synchronized. GitHub publication was outside this update.

 
## 2AC SEM2 VDP1 — revised 55-slide video — 2026-11-10

The user gave the production go-ahead and supplied P1_MATHS_N2_SEM2_VDP1 (1).pptx. Read all 55 slides from read-only PowerPoint exports and OOXML. The revised storyboard distinguishes recognition in part one from calculating degree in the next video. Preserved its original objective and roadmap, added the signed-term, variable and exponent comparisons, and included the two particular-polynomial examples, three vocabulary pronunciations, synthesis and preview of part two. Sixteen scenes cover slides 1 through 55 in order. Earlier 34-slide exports and timelines are available separately.

The objective begins centred and moves to the top with a uniform 64 px navy title. The red underline, straight vertical shaft and explanation share the same midpoint. The numbered roadmap also uses straight vertical arrows. Turquoise headings and frames enter together and headings end in a spaced colon. PolynomialMath uses structured terms, bold upright numbers, italic variables, raised powers and neutral plus and minus operators. Saved the approved mathematical typography screenshot and the rule for future videos. PronunciationWord reveals the spoken syllables for binôme, trinôme and polynôme, fades the separators and joins each word in blue. Phonetic guides and production strips are excluded from the video.

All 16 clips use Google Gemini TTS Kore. Ten recordings were generated and six matching Google recordings reused. MMS_FA provides word cues. A sample identity check verified the 13.93 seconds of inserted silence without altering the spoken samples. Independent Whisper review recovered the roadmap, examples, signs, powers and separate syllable and complete-word readings. Verified the main teaching phrases and pronunciation timing. The ASR homophone spellings are retained as review evidence in the ignored source folder.

Delivered outputs/n2-sem2-vdp1-2026-11-10/P1_MATHS_N2_SEM2_VDP1.mp4 with an editable timeline. Verified 1920 × 1080 at 30 fps, H.264/AAC, 9,363 frames and 312.107 seconds. Full decode passed with no black intervals and a −3.5 dB audio peak. All 18 unit tests, the production build and desktop and mobile UI checks passed. Verified the objective, box entrance, typographic and syllable stages in actual encoded frames. See docs/n2-sem2-vdp1-2026-11-10.md for reproduction and checks.

Updated the handoff, runbook and both skills. Source, installed and matching local skill copies were synchronized and validated. The future private snapshot selector includes the new deck, audio and export and both approved graphics. The historical ZIP was left at its previous revision. Local synchronization only. The next degree lesson awaits its own storyboard.


## 3AC SEM2 VDP1 — prime-numbers production revision — 2026-11-10

User resupplied P1_MATHS_N3_SEM2_VDP1 (1).pptx and asked to work on it. SHA256 matches the earlier 32-slide deck byte for byte. PowerPoint exported all 32 slides read-only. Kept the 11-scene lesson, including the 41 and 10 examples, the exclusion of 1, question, all 25 primes and vocabulary. The 64 px navy objective starts centred and moves up. The red, green and purple underlines and straight vertical arrows point to the three source explanations. Coordinated turquoise box and badge entrances use spaced colons. The approved question image and source range colours remain in use. The definition uses italic p. The shared pronunciation component now reveals pre and mier, fades the separator and joins premier while the voice reads it as one word. Phonetic notes and production strips are excluded from learner-facing text.

Reused ten reviewed Google Kore recordings and generated one new pronunciation clip in Gemini 3.1 Flash TTS after the 2.5 daily quota was reached. Reused audio matched its independent review signatures. The separate ASR check recovered all 25 primes and range boundaries plus pre, mier and premier. MMS_FA supplies timing. Pacing adds 5.89 seconds of silence with all original speech samples preserved. Earlier exports are available separately.

Delivered outputs/n3-sem2-vdp1-2026-11-10/P1_MATHS_N3_SEM2_VDP1.mp4 with its editable timeline. Verified 1920 × 1080 at 30 fps, H.264/AAC, 6,848 frames and 228.267 seconds. Full decode passed with no black intervals and a −3.4 dB peak. All 18 unit tests, the production build and desktop and mobile studio checks passed. Inspected the three completed objective links, the original question artwork, both pronunciation states and the complete table in encoded frames. See docs/n3-sem2-vdp1-2026-11-10.md for reproduction and verification.

Updated the handoff, runbook and both skills. Source, installed and matching local skill files were synchronized and validated. The private snapshot selector includes the revised assets. The historical ZIP was left at its previous revision. Local synchronization only.


## Four storyboard videos and corrected algebra glyphs — 2026-11-10

Completed the four requested decks in 29 scenes covering 115 source slides. The 2AC VDP2 is about reducing polynomials by grouping like terms. Reconciled inconsistent superscripts on slides 14 and 20 with the worked pair x³y and x²y. Used the learner-facing 3x and 7x in the recap because 3x and 7y are unlike terms. For VM4, aligned the correct operands 8x + 7y and −6x − 4y in the vertical method despite contradictory intermediate diagram entries, so both methods show 2x + 3y. The two 3AC inputs match their original decks byte for byte and have separate new exports.

The revised objective starts centred and uses one-line navy type with straight attached links. The current teaching layout uses coordinated turquoise badge and frame entrances, spaced colons and the approved question asset. The user's glyph correction is implemented with dedicated Cambria Math bold italic 𝒙 and 𝒚 while source formulas retain editable ASCII variables. Encoded frames verified the corrected glyphs in both algebra videos. Added joined pronunciation for semblables, décomposition and irréductible. Encoded review caught and corrected the missing r in the first fractions render. The final display uses ir–ré–duc–tible over the original spoken cue sequence.

All clips use Google Kore. For VM4, independent recognition detected that Gemini 3.8 Flash Lite read a legacy prompt. Trimmed the seven retained prefixes at reviewed boundaries and generated the remaining sign-change clip from transcript-only text. Rechecked the cleaned speech and both result statements independently. Preserved clean speech samples through reflection pacing. Confirmed four source ranges, exponent and fraction arithmetic, matching cached audio and voiced syllable intervals. Short nonword ASR remains ambiguous in places.

Verified four 1080p30 H.264/AAC MP4s with full decode and no unexpected black intervals. All 18 unit tests, Next production build and desktop and mobile UI checks passed. See docs/four-storyboards-2026-11-10.md for the output table, timeline names, audio review and reproduction procedure. Local skill copies synchronized and validated. The next private transfer selector includes the four finished versions. The older snapshot and exports remain historical. Local synchronization only.


## Reusable Codex kit for another account — 2026-11-11

The user asked how to reuse Digital Lab across accounts or with a colleague. The reusable kit opens as a local project in the receiving account. START_HERE.md gives the recipient setup and a separate ChatGPT storyboard-planning prompt. NEXT_AGENT_PROMPT.md carries the current objective, motion, narration and mathematics rules into a fresh Codex chat. The obsolete fixed-size objective instruction was removed from the transfer prompt.

The Desktop kit Digital-Lab-Codex-Kit-2026-11-11.zip is built with scripts/build-transfer.py --reusable. It keeps both skills, the Next.js/Remotion source, editable timelines, approved artwork, pronunciation reference, cached audio and one delivered like-terms MP4. It omits original PPTX decks, the full source reference video, credentials, dependencies and model caches. TRANSFER_MANIFEST.json is the archive inventory. Older handoff entries can refer to files only available on the originating workstation. Share privately with authorized Digital Lab colleagues.

Tested on the original Windows workstation in a separate snapshot with a fresh npm ci and Remotion browser download. All 18 tests, TypeScript, Next production build, desktop/mobile UI and both skill validators passed. Preflight found the exact brand artwork and 112 live audio references. Installation and dry-run worked for all 24 bundled skill files in a temporary destination. Sample stills rendered and the algebra glyphs were inspected. With API keys unset and CODEX_HOME pointed at an unused profile, the complete cached 2AC like-terms lesson rendered at 1920×1080, 30 fps, H.264/AAC, 181.376 s, and decoded with FFmpeg without errors. The ZIP includes the previously delivered sample from the project source. New narration and a second account were not exercised. New lessons still require a reviewed storyboard plan.

The maintained Digital Lab skill reference is mirrored locally. No GitHub update or deployment was performed. The available matching codex-skills folder has no Git checkout.


## Windows installer for Digital Lab AI Studio — 2026-11-11

The user requested an EXE to simplify colleague setup. The unsigned Windows x64 installer is built with scripts/windows/build-installer.py and Inno Setup 7. It embeds the reusable snapshot and portable Node.js 22.23.3 and Python 3.12.10, downloads FFmpeg 8.1.2 by pinned SHA-256 from its distributor, installs the locked npm dependencies, and checks the Remotion rendering browser. Setup is per-user. The project stays editable under the install folder and re-running Setup reuses it. START_HERE.md and docs/agent-transfer.md cover the Start menu shortcuts, Codex prompt, runtime environment and rebuild instructions.

Tested setup on Windows in an isolated destination with spaces and with external runtimes and API credentials unavailable. Recovered Windows PowerShell checksum compatibility, an FFmpeg executable file lock during staging, and a stalled distributor endpoint. The installer now hashes with .NET SHA-256, moves FFmpeg before invoking it, and tries the distributor's GitHub mirror before its website. The corrected launcher installed 264 locked packages, checked 112 audio references and both approved brand assets, downloaded Chromium, and served the studio at a local HTTP 200 endpoint. The optional CPU speech packages were installed and imported with the bundled Python in a separate virtual environment. No new speech was generated and no account was connected. Colleagues use their own Codex account and supply their own Gemini credential for new narration.

The release EXE at C:/Users/EDITO/Desktop/Digital-Lab-Studio-Setup-x64.exe is 225,048,422 bytes. The companion SHA-256 was recomputed and matched. The exact EXE installed into an isolated directory with spaces and created all four Start menu shortcuts. All 887 snapshot files verified and the studio returned HTTP 200 from the launcher. The installed runtime passed all 18 project tests, rendered the like-terms review still and decoded the included 1080p sample. The installed narration shortcut's script also passed the full Python import preflight on CPU. The installed skill and matching local mirror are synchronized. GitHub and production deployment were not updated.

Re-running the exact release setup preserved a deliberate edit to the installed guide byte for byte. The test uninstall also preserved the edited project.

## 3AC fractions revision intake — 2026-11-12

Read the user's Word revision table and matched its 17 rows to the delivered fractions-v2 export. The Downloads MP4 and outputs/n3-sem2-vdp3-2026-11-10/P1_MATHS_N3_SEM2_VDP3.mp4 have identical SHA-256 hashes. Sampled encoded frames at each distinct timecode and checked the Remotion scenes and vocabulary word cues. The red objective link is already gone by 00:14 after a 12-frame fade from the second keyword cue. The written pronunciation is already ir–ré–duc–tible. Retain both outcomes and review the transitions in the next revision.

Pending the user's go-ahead: animate the two approved blue question icons at 00:20 and 00:49 in sync with speech, center the fractions and supporting lines, enlarge 23 and 41 at their spoken cues, align conclusions to the fraction bars and color the 6 in « par 6 » red. Remove the two redundant spoken explanations after « Par trois » and « Et par six » while keeping the mathematical stages. Reveal the definition, property and common-denominator conclusion word by word. In the synthesis, cue 1/2 and 3/4 to the spoken numbers and the red ellipse around 2 to the spoken denominator. Use scene-local aligned speech cues after editing the narration, since the old timecodes are navigation markers. Review sampled frames, audio and complete export after implementation. Intake only as of this entry.

## 3AC fractions revision delivered — 2026-11-12

The user authorized regeneration after reviewing the Word table. Delivered outputs/n3-sem2-vdp3-2026-11-12/P1_MATHS_N3_SEM2_VDP3.mp4 and timeline.json. The studio selector is « 3AC — Fractions · Révision du 12 novembre ». The 2026-11-10 timeline and export remain available.

The red objective underline, arrow and explanation fade out before the next keyword cue. The two questions pop with the original blue artwork at a smaller scale. The examples use centered, spaced rows, separate timed 23 and 41 enlargements and conclusions aligned to the fraction bars. The 6 in « par 6 » is red. The definition, property and common-denominator conclusion reveal their main storyboard text word by word. The existing ir–ré–duc–tible treatment remains, and the summary fractions and red denominator ellipse appear on the spoken cues.

Removed 4.20 seconds across two cuts from the paced Kore recording for 42/36. Retained PCM samples were byte-identical, including « Par trois » and « Et par six ». The other eight recordings were reused. Remapped the original MMS_FA word timings through the cuts and checked the edited WAV and encoded MP4 segment independently with Whisper. Both reviews recovered the correct 42/36, 2, 3, 6 and « réductible par 6 » sequence and no repeated explanations after 3 or 6. No new voice synthesis.

Reproduce with python scripts/prepare-fractions-revision.py, npm run render:storyboards -- --stills fractions-review, npm run render:storyboards -- fractions-review, then python scripts/verify-storyboard-batch.py fractions-review. The actual MP4 is 1920×1080 H.264/AAC, 30 fps, 5,841 frames and 194.709 s. Full decode and black-interval checks passed, peak −4.7 dB. The verifier extracted 31 encoded frames. Compared red-to-green objective handoff, the blue questions, 23/41 pulse peaks, word-by-word reveals, red 6 and all three before/after summary transitions. All 18 tests, production build, studio desktop/mobile checks and 121 referenced audio paths passed. Synchronization is local. No publication or deployment.


## Updated question artwork for future renders — 2026-11-12

Replaced the old 95×102 question bubble with the user's 1254×1254 RGBA PNG at public/brand/question-mark.png. The source and project PNGs have identical SHA-256 hashes. QuestionMark.tsx compensates for its asymmetric transparent padding while preserving visible scale and alignment in existing layouts. The studio loaded the 1254×1254 asset, and a 1080p Remotion still of the 42/36 question was inspected. The runtime preflight, 18 tests, build and desktop/mobile checks passed. No MP4 was re-exported. Both project skill rules and local mirrors were updated. No GitHub publication.


## 3AC prime-numbers revision intake — 2026-11-12

Reviewed the four-row Word revision table against the delivered 2026-11-10 MP4. Downloads and the delivered copy match by SHA-256. Compared the marked frames and consulted existing narration alignment. See the dated skill reference for pending changes to the two intro phrases, the remark about 1, the question bubble and the synthesis of divisors of 11. The spoken conclusion starts around 03:42 in the current export, so its revised reveal should follow the words. Intake only, awaiting the user’s go-ahead. Source, installed and matching local reference files were updated. No publication.


## 3AC prime-numbers revision delivered — 2026-11-12

Regenerated P1_MATHS_N3_SEM2_VDP1 with both corrected Kore phrases, the large 1 above the two lines, the new question bubble and the timed divisors-of-11 synthesis. Output and editable timeline are in outputs/n3-sem2-vdp1-2026-11-12. Original scene timing and ten cached narration clips were retained. The conclusion arrow enters at 03:39 and the first spoken word of the conclusion enters at 03:41.833. See the updated lesson production notes for all cue times, the cached audio reproduction and tests. Full 1080p30 H.264/AAC decode, 32-slide coverage, encoded visual cue checks and independent bounded French/Arabic speech checks passed. Duration 228.267 s with 6,848 frames. All 18 tests, production build and desktop/mobile checks passed. Runtime preflight checked 132 audio paths. Skill references synchronized locally. No publication.


## 3AC factorisation revision intake — 2026-11-12

Compared the six-row Word revision table with the delivered P1_MATHS_N3_SEM2_VDP2 MP4, matching Downloads by SHA-256. Reviewed the annotated timecodes and existing scene/audio mapping. The pending work is to end the two prior objective links at 00:10 and 00:13, add two explanations of prime factors with word-cued red bases, check the pronunciation sequence and remove the colons on the four synthesis expressions. The prior MP4 already contains the segmented and joined word. No production changes during intake. See the matching local factorisation skill reference for details. Local reference update only.


## 3AC factorisation revision delivered — 2026-11-12

The user approved production. Delivered the 116.949-second 1080p30 H.264/AAC MP4 and editable timeline in outputs/n3-sem2-vdp2-2026-11-12. The previous red and green objective links clear at 00:10 and 00:13. Two new Kore explanations retain the original PCM and drive the five synchronized red base reveals. The original five isolated syllables and joined reading remain synchronized. Removed the trailing colons from the four synthesis cards. Full decode, all 13 source slides, 32 encoded checkpoints and independent speech review of both new explanations passed. The isolated full pronunciation was transcribed as its homophone « des compositions » by ASR. The build, 18 unit tests, desktop/mobile UI and 137 audio paths passed. The lesson skill reference contains the reproduction steps. Local synchronization only.

## Video production knowledge base — 2026-11-12

The user requested a maintained knowledge base built from each revision. The [canonical reference](skill/digital-lab-project/references/video-production-knowledge.md) records reusable rules and links to verified examples for primes, factorisation, fractions and algebra. Lesson-specific timecodes and presentation choices stay attached to their examples. AGENTS.md, the Digital Lab skill, the production runbook and the next-agent prompt now route future work through this reference. After every revision, record the verified outcome and incorporate applicable reusable corrections.

Checked the reference links, three November 12 timeline paths and source, installed and matching local skill copies. All three skill validations passed and the local files match. The existing transfer builder includes the reference with the bundled skill on future builds. GitHub synchronization was not performed. The matching local directory has no Git checkout.


## 1AC SEM2 VDP2 · Additionner avec la valeur absolue — 2026-11-12

Vidéo complète livrée dans `outputs/n1-sem2-vdp2/P1_MATHS_N1_SEM2_VDP2.mp4` avec `timeline.json` éditable. Le lecteur Next.js propose la leçon dans le sélecteur et la composition Remotion partagée l’exporte avec `npm run render:storyboards -- signed-addition`. Les 26 diapositives sont réparties en quatre séquences. La règle 2 précise le cas des valeurs absolues différentes et la règle 3 illustre les nombres opposés. Les notes de production et le texte de voix seul restent hors écran. Le bandeau, les flèches, les cadres et les signes suivent la charte. L’anneau orange distingue d’abord la valeur absolue, puis son signe.

Le MP4 dure 124,48 s, comporte 3 734 images et a passé le décodage complet en 1080p à 30 i/s, H.264 et AAC. Les quatre voix Google Kore ont été alignées puis espacées de 5,51 s au total entre les idées, avec conservation des échantillons de parole. Les 39 repères encodés, le contrôle de la révélation du zéro, la vérification des règles, la transcription indépendante du MP4, les 18 tests unitaires, la compilation Next.js et les tests du lecteur ont réussi. Le contrôle du lecteur couvre 141 chemins audio.

La [référence de production](skill/digital-lab-project/references/n1-sem2-vdp2-signed-addition.md) décrit la reproduction et le contrôle. La base de connaissances est synchronisée entre le projet, la compétence installée et la copie locale codex-skills. Le prochain transfert inclura les éléments de lecture de la leçon. Synchronisation locale uniquement.


## Lecture du tableau de storyboards SEM3 — 2026-11-16

Consulté l’onglet « P1 Semaine 3 » et lu les huit PowerPoint 3AC liés via la vue HTML Google Slides. Les quatre objectifs et les 346 diapositives ont été inventoriés. La colonne « Semaine » affiche S1 alors que l’onglet et les noms des fichiers indiquent la semaine 3. Les quatre VM sont « En cours » et les quatre VDP « Pas commencé ». Les 16 lignes 1AC et 2AC sont sans storyboard. Le fichier original de VDP1 téléchargé pour la lecture contient bien 30 diapositives.

Le retour d’inventaire était le livrable demandé. La production reste en attente. [État dans la compétence Digital Lab](skill/digital-lab-project/references/project-state.md), synchronisé avec la compétence installée et la copie locale codex-skills.


## Accès sur demande au tableau de suivi — 2026-11-16

Le compte Google professionnel choisi par l’utilisateur ouvre « MATH College Digital Lab Intern » sur l’onglet P1 / Semaine 3 avec les commandes d’édition disponibles. La vérification s’est faite par lecture du navigateur sans changement de cellule. Le repère local `private/storyboard-tracker.json` de la compétence Digital Lab installée contient le lien et l’adresse du compte. [Référence de reprise](skill/digital-lab-project/references/project-state.md), synchronisée avec les deux copies locales de la compétence.


## Accès sur demande au dossier des livrables vidéo — 2026-11-16

Vérifié dans Google Drive avec le compte de travail choisi pour le tableau des storyboards. « Livrable video » est accessible et contient les dossiers 1AC, 2AC et 3AC. La vérification a été effectuée en lecture seule. Le lien est enregistré dans le repère local `private/video-delivery-folder.json` de la compétence Digital Lab installée. La [référence de reprise](skill/digital-lab-project/references/project-state.md) est synchronisée dans les trois copies locales.


## Circuit de production et de livraison des VDP — 2026-11-16

L’utilisateur a défini le circuit des vidéos « Définitions et propriétés ». Prendre le storyboard depuis la ligne VDP du tableau, produire et contrôler le MP4, le déposer dans le dossier « Livrable video » au niveau et à la semaine correspondants, puis ajouter sur la même ligne le lien du MP4 dans la colonne de la version livrée.

Le dossier « Livrable video / 3AC / Semaine 3 » a été ouvert avec le compte professionnel. L’onglet « P1 / Semaine 3 » confirme les storyboards 3AC VDP en F8, F15, F22 et F29 et les cellules vides de « Version 1 » en K8, K15, K22 et K29. La procédure a été consignée dans la [base de connaissances](skill/digital-lab-project/references/video-production-knowledge.md) et synchronisée dans les trois copies locales. Consultation et documentation effectuées. Les productions et livraisons restent à lancer pour les leçons demandées.

La compétence Digital Lab renvoie directement au circuit VDP. La compétence et la base de connaissances sont identiques dans les trois copies locales.


## Quatre VDP 3AC de la semaine 3 livrées — 2026-11-16

Les quatre MP4 de la semaine 3 ont été produits à partir des fichiers PowerPoint liés, déposés dans « Livrable video / 3AC / Semaine 3 », puis saisis dans K8, K15, K22 et K29 en « Version 1 ». Les quatre valeurs ont été contrôlées après rechargement de l’onglet et dans son export. Le reçu local est `outputs/n3-sem3/delivery.json`.

Le template Remotion `VdpSequence.tsx` partage le lecteur Next.js et produit des radicaux, fractions et exposants avec KaTeX. Les 39 séquences couvrent les 126 diapositives et sont reproductibles à partir de quatre timelines en cache. Les quatre vidéos H.264/AAC 1080p30 ont passé le décodage intégral, les contrôles des fondus et l’extraction de 174 repères encodés. Contrôles complémentaires des exemples, de la narration Google Kore, des pauses et de la mise en page effectués. La compilation et les tests du studio ont réussi.

La [référence de production](skill/digital-lab-project/references/n3-sem3-vdp.md) consigne les corrections du storyboard, le regroupement TTS, l’inspection, les commandes et le dépôt. La base de connaissances et cette référence sont synchronisées entre le projet, la compétence installée et la copie locale codex-skills. Synchronisation locale.


## Révision voix 3AC semaine 3 et essais bilingues

La Version 2 avec Soukaina a été déposée dans « Livrable video / 3AC / Semaine 3 ». Les liens en L8, L15, L22 et L29 ont été vérifiés après rechargement du tableau au moment de la livraison. Audio Soukaina vérifié à l’entrée des 39 séquences dans les MP4. L’export CSV relu ultérieurement n’a pas confirmé les URL brutes. La preuve de la livraison vient de la relecture dans le navigateur.

L’utilisateur a ensuite demandé de configurer la voix ensemble. Il souhaite une intonation moins robotique et confirme l’arabe standard. Deux échantillons contrôlés en français et en arabe ont été créés dans `outputs/voice-audition/`. L’utilisateur a validé les deux essais le 16 novembre 2026. Les essais constituent la référence de voix. Il passe à la configuration du circuit Google Drive et souhaite d’abord énoncer ses règles. [Essais de voix bilingues](skill/digital-lab-project/references/n3-sem3-vdp.md#essais-de-voix-bilingues), synchronisés dans les trois copies locales de la compétence.

## Circuit Google sans pilotage du poste ni du navigateur — 2026-11-16

L’utilisateur demande d’utiliser un connecteur autorisé ou les API Google pour consulter le tableau et Drive, récupérer les storyboards, déposer les vidéos et renseigner les liens. Le pilotage de son PC et de son navigateur est exclu pour ces opérations. Les accès et livraisons antérieurs ont été vérifiés avec le compte professionnel. L’accès par API reste à configurer et à tester.

L’utilisateur a donné le feu vert pour développer le circuit. Les scripts `scripts/google_workspace.py` et `scripts/google_vdp.py` gèrent l’autorisation OAuth locale, la lecture du tableau, le téléchargement du storyboard, le contrôle et le dépôt du MP4, et l’écriture vérifiée du lien dans la cellule de version. Le rendu Remotion accepte `--google-publish=PATH` avec une liste explicite de leçons et de destinations. Les liens et paramètres privés restent sur le poste. Voir [le guide de configuration et d’essai](docs/google-vdp.md).

Sept tests du circuit Google passent avec des réponses simulées, un retour OAuth sur l’interface locale et un aller-retour DPAPI réel sur un jeton de test. TypeScript, les 18 tests du projet et le décodage complet de la VDP1 V2 locale passent. Le client OAuth Google n’est pas configuré. L’essai réel sur une seule VDP attend le client OAuth de bureau et le consentement du titulaire. Reprendre avec l’inspection de F8 et la vérification de la vidéo déjà liée en L8. Les références de compétence sont synchronisées localement.

## Un fichier Drive par VDP

Nouvelle règle de livraison demandée par l’utilisateur. Déposer le fichier MP4 lors de la première livraison. Pour chaque correction, utiliser `revise` avec la colonne contenant le lien. Le script soumet un envoi reprenable à Drive `files.update` et vérifie l’empreinte sur le même identifiant. Le fichier garde son dossier et son lien. Le format du numéro de version dans Google Sheets reste à préciser. Le test simulé confirme une révision sans nouvelle réservation Drive ni écriture Sheets. Les huit tests Google et TypeScript passent. Le test réel reste en attente du client OAuth et du consentement Google. Aucun fichier ou cellule Google n’a été modifié.

## V3 voix bilingue · 3AC semaine 3

Les quatre exports V3 sont dans `outputs/n3-sem3-v3/vdp1` à `vdp4` avec leurs timelines. 41 prises françaises Eleven v4 reprennent les répliques de la V2 avec Soukaina à 0,94 de vitesse et 0,45 de stabilité. Les deux passages en arabe standard reprennent exactement les WAV validés. Les pauses entre idées ont été ajustées vers 0,65 s et toutes les apparitions ont été recalculées. Les données visuelles et le texte concordent avec la V2.

Les quatre MP4 ont passé le décodage complet 1080p30 H.264/AAC, sans noir inattendu. 39 séquences vérifiées sur AAC, et deux extraits arabes reconnus indépendamment. Le contrôle ciblé des deux numérateurs 2985 de la VDP3 a réussi. Les 18 tests du studio, TypeScript et les huit tests Google passent. Voir [la référence de production](skill/digital-lab-project/references/n3-sem3-vdp.md#reproduire-la-révision-bilingue-v3). Les compétences sont synchronisées localement.

Le client OAuth et le jeton de travail sont absents. Pour publier après consentement Google, utiliser `revise --link-version 2 --version 3` sur les quatre lignes livrées existantes. Conserver les liens L8, L15, L22 et L29. Le choix d’un champ Sheets pour afficher le numéro courant reste ouvert.

L’utilisateur a demandé la mise à jour Drive des V3. Les quatre fichiers locaux et leurs rapports de décodage sont disponibles. La commande de lecture a confirmé l’absence du client OAuth, et le connecteur Google Drive disponible n’est pas installé. La mise à jour reste en attente de l’autorisation du compte professionnel. Aucun envoi ni changement Sheets n’a été effectué.

Après le retour « connecté », le précontrôle de F8 a de nouveau demandé `private/google-oauth-client.json`. Le jeton DPAPI est absent et la recherche dans Documents, Bureau, Téléchargements et les compétences n’a pas trouvé de client déplacé. Le guide indique désormais le chemin du projet de production et la confirmation attendue du script. L’envoi n’a pas débuté.

L’utilisateur a précisé qu’il autorise ponctuellement le contrôle du poste pour configurer l’accès OAuth Digital Lab. L’onglet Google Cloud a ouvert une vérification d’identité pour le compte professionnel. Le titulaire doit terminer cette vérification avant la configuration du client. Aucun client ou jeton de travail n’est disponible à cette étape.

L’utilisateur a rouvert Google Cloud et indiqué le projet `soche-api`. Les fiches Google Drive API et Google Sheets API confirment l’activation des deux services. Après confirmation de l’utilisateur, la console a confirmé la création du client OAuth Digital Lab de type Application de bureau. Le JSON est enregistré dans `private/google-oauth-client.json`. Le titulaire a accordé le consentement dans Brave. Le script a vérifié l’identité du compte et protégé le jeton local par DPAPI. Cette étape de configuration est terminée.

La première lecture API du tableau a révélé deux corrections nécessaires dans le script. Le masque de champs Sheets a été fermé correctement et les liens de storyboard sont extraits des puces Drive `chipRuns`. Les huit tests Google passent et la lecture a réussi sur les quatre lignes.

À la lecture réelle, les quatre liens actifs étaient en K8, K15, K22 et K29 et les cellules de la colonne L étaient vides. Les liens K pointaient vers les quatre MP4 V2 dans « Livrable video / 3AC / Semaine 3 » et les empreintes ont été comparées aux exports locaux. `revise --link-version 1 --version 3` a mis à jour ces quatre identifiants Drive. Une relecture indépendante a confirmé les octets des V3, les liens identiques et quatre VDP V3 dans le dossier. Les cellules Sheets sont restées intactes. Les opérations Drive et Sheets ont utilisé les API.

## 1AC · Semaine 2 · VDP3 et VDP4 · 2026-11-16

L’utilisateur a validé la production des deux VDP de 1AC sans lien vidéo. Le PowerPoint VDP3 pointé en F17 était à la corbeille. Une copie active identique a été reliée en F17 avant production. F24 contenait bien le storyboard VDP4 de 19 diapositives. Les deux MP4 de 180,907 s et 85,077 s ont été encodés en 1080p30 H.264/AAC avec Kore. Le décodage complet, 80 repères encodés, les 49 diapositives et les deux entrées du studio ont été contrôlés. L’amorce d’« associativité » a été réassemblée à partir de prises contrôlées, puis les syllabes ont été resynchronisées.

Premières livraisons vérifiées en K17 et K24 dans « P1 / Semaine 2 » (gid 1191794673) et sous « Livrable video / 1AC / Semaine 2 ». La relecture des liens et la comparaison des empreintes Drive ont réussi. Les sélecteurs du studio, les timelines éditables, les procédures de reproduction et les limites figurent dans [la référence 1AC semaine 2](skill/digital-lab-project/references/n1-sem2-vdp3-vdp4.md). La commande de build Next.js a renvoyé une alerte après génération des pages. Les deux aperçus locaux ont passé leur contrôle. Références synchronisées localement.

## V4 · Révision des quatre VDP de 3AC, semaine 3

Après accord de l’utilisateur sur les quatre fiches, révision des 3AC VDP1 à VDP4. La VDP2 utilise « positif ou nul » pour la condition sur le radicande. Les deux vérifications utilisent un repère « Faux » et les animations de notation, d’implication et d’égalité suivent la narration. La VDP3 reprend 225/10² après 1/10³ pour fournir les deux alignements demandés. La VDP4 garde π en place entre les annotations. Les sept scènes modifiées reprennent le profil Soukaina validé et 32 autres scènes gardent leur WAV de V3. Les quatre timelines ont été ajoutées au sélecteur du studio.

Les quatre MP4 et timelines se trouvent dans `outputs/n3-sem3-v4/`. Vérifiés en 1080p30 H.264/AAC et décodage complet, avec 39 séquences, 126 diapositives et 221 repères extraits de l’encodage. Les 18 tests du studio et TypeScript ont réussi. Les contrôles audio indépendants incluent « positif ou nul », « moins trois sur quatre » et la lecture de 2,985 et des deux numérateurs 2985. Voir [la référence de production](skill/digital-lab-project/references/n3-sem3-vdp.md#v4--révision-des-quatre-vdp-de-3ac-semaine-3) pour les repères et commandes.

Les quatre V4 ont été déposées via `files.update`. La relecture a confirmé les empreintes dans « Livrable video / 3AC / Semaine 3 » via les liens permanents K8, K15, K22 et K29. Compétence Digital Lab synchronisée entre la source, l’installation et la copie locale codex-skills. Synchronisation locale.

## 2AC · Semaine 1 · VDP3 et VDP4

Deux VDP de 2AC ont été produites à partir de F20 et F27 dans « P1 / Semaine 1 » (gid 825019823). Les storyboards couvrent la résolution de x² = a avec a > 0 et les éléments d’un monôme. Le lot utilise Kore, avec une prise arabe séparée pour « يتعرف ». Le script Google reconnaît « video1 » comme titre de la colonne de première livraison.

Les MP4 durent 119,445 s et 152,576 s. Le décodage intégral en 1080p30 H.264/AAC, 72 repères encodés et la couverture des 30 diapositives ont été vérifiés. Les 10 séquences ont été comparées aux WAV dans l’AAC encodé. La reconnaissance indépendante de l’extrait arabe a retrouvé « يتعرف » une seule fois dans l’objectif assemblé. Les repères des syllabes et le signal de chaque segment ont été contrôlés. La reconnaissance automatique du passage français regroupe certaines syllabes isolées. Les 18 tests du studio, TypeScript et les 9 tests Google ont réussi.

Les deux MP4 ont été déposés dans « Livrable video / 2AC / Semaine 1 ». L’API Google a confirmé les liens en K20 et K27 et la concordance des empreintes avec les exports locaux. Les MP4, timelines et preuves sont dans `outputs/n2-sem1/vdp3/` et `outputs/n2-sem1/vdp4/`. Les références de la compétence Digital Lab ont été synchronisées entre le projet et les copies locales. [Reproduction et détail des contrôles](skill/digital-lab-project/references/n2-sem1-vdp3-vdp4.md)

## Liens publics et puces vidéo dans Sheets

Livrer chaque MP4 avec l’accès Drive « Toute personne disposant du lien » en lecture. Écrire le lien de livraison sous forme de puce de fichier Drive affichant le nom du MP4. Vérifier le partage et la puce après la livraison ou la révision.

Vérifié sur « P1 / Semaine 1 » en K20 et K27. Les deux cellules affichent le nom du MP4 via une puce Drive. Les identifiants des vidéos et les empreintes du contenu ont été confirmés. Une requête HTTP sans compte Google a lu l’en-tête MP4 des deux fichiers.

Les onze tests Google passent. Les tests couvrent notamment le refus d’écriture d’un lien privé, la reprise du partage sur le même fichier, la normalisation des URL de puces et la révision au même identifiant. La compétence Digital Lab et ses références sont synchronisées entre les trois copies locales.

## Date et heure de première livraison

Après avoir vérifié la puce et son accès public, renseigner le premier couple « Date » et « heure » de la ligne avec la date de création du MP4 dans Drive, convertie dans le fuseau du tableau. Ajouter uniquement les valeurs manquantes. Dans les onglets P1 inspectés, le premier couple se trouve en N et O.

Sur « P1 / Semaine 1 », l’API a confirmé le 17/11/2026 à 12:46 en N20–O20 pour la VDP3 de 2AC, et le 17/11/2026 à 12:47 en N27–O27 pour la VDP4 de 2AC, en heure de Casablanca. Les puces K20 et K27 pointent vers les mêmes MP4 publics.

Les 12 tests Google passent. Le contrôle couvre la conversion du fuseau et la conservation d’un horodatage déjà renseigné. Les trois copies locales de la compétence ont été synchronisées.

## Inventaire VDP de « P1 / Semaine 3 » · 17 novembre 2026

Le contrôle par les API Sheets et Drive trouve un nouveau storyboard de 1AC, leçon 1. F4 pointe vers P1_MATHS_N1_SEM3_VDP1.pptx, créé dans Drive le 17 novembre 2026 à 15:51, heure de Casablanca. Le fichier est actif. J4 affiche encore « Pas de storyboard ». K4 à M4 sont vides. Les sept autres lignes VDP de 1AC et 2AC ont une cellule storyboard vide. Les quatre liens 3AC en K8, K15, K22 et K29 pointent vers les MP4 V4 confirmés par les noms actuels dans Drive. Le tableau affiche encore des libellés V2 pour ces liens. La VDP1 de 1AC reste à produire.

## Vérification planifiée de tous les storyboards

L’automatisation Codex « Digital Lab · Vérifier tous les storyboards » reste attachée à ce chat. Elle est active toutes les deux heures. Le script scripts/watch_storyboards.py parcourt les onglets hebdomadaires et vérifie les fichiers VM et VDP par les API Sheets et Drive. À chaque contrôle, le rapport donne les nombres de VM et de VDP sans lien vidéo, avec la semaine et l’état exact de chaque ligne. Il mentionne aussi les dossiers en cours ou en correction qui ont déjà un lien vidéo. Le contrôle du 17 novembre 2026 trouve 3 VM et 1 VDP sans lien vidéo, toutes dans « P1 / Semaine 3 ». F3 est « Pas commencé », F4 affiche « Pas de storyboard » avec un PowerPoint actif, et F21 et F28 sont « En cours ». En semaine 2, la VDP2 de 1AC est « en correction » avec une vidéo liée. En semaine 3, K7 pointe désormais vers le MP4 actif de la VM1 de 3AC.

Le relevé initial du 17 novembre 2026 couvre 25 onglets et 48 storyboards actifs. Cinq lignes sans lien vidéo sont toutes dans « P1 / Semaine 3 ». En 1AC, VM1 est en F3 et VDP1 en F4. En 3AC, VM1 est en F7, VM3 en F21 et VM4 en F28. Quatre liens storyboard sont inutilisables. F10 et F17 de P1 / Semaine 1 pointent à la corbeille, F11 répond 404, et F3 de P1 / Semaine 2 pointe vers un MP4. Une nouvelle exécution manuelle retrouve les mêmes résultats sans nouveau signalement. La configuration de l’automatisation a été vérifiée dans Codex.

Le rapport planifié indique aussi le total sans lien vidéo hors statut « En cours », avec la répartition VM et VDP. Le contrôle suivant du 17 novembre 2026 a relevé cinq storyboards sans vidéo dans « P1 / Semaine 3 ». Les quatre VM en F3, F7, F21 et F28 sont « En cours ». Le seul storyboard sans vidéo hors « En cours » est la VDP1 de 1AC en F4, avec le statut « Pas commencé ». En semaine 2, la VDP2 de 1AC en F10 affiche « en correction » avec une vidéo liée. Le format et la cadence de l’automatisation ont été vérifiés.

Le format est validé par l’utilisateur pour les contrôles manuels et les alertes planifiées. Présenter d’abord le total sans vidéo hors « En cours » et sa répartition VM/VDP, puis le total sans vidéo et le tableau par semaine avec le niveau, le storyboard, la cellule et le statut. Placer les lignes hors « En cours » en premier. Indiquer en fin de bilan les lignes en cours ou en correction avec une vidéo déjà liée. Le format est enregistré dans la tâche active toutes les deux heures.

Depuis la dernière consigne, le contrôle continue toutes les deux heures et publie une alerte uniquement si le script relève un nouveau storyboard dans le champ new. L’alerte donne le détail du nouveau fichier et reprend le bilan approuvé. Une liste new vide ne déclenche aucun message. Le suivi local des identifiants déjà observés est réutilisé. La configuration active et la condition de publication ont été vérifiées dans Codex.

## 1AC · Semaine 3 · VDP1 · Expressions numériques

Le storyboard F4 de « P1 / Semaine 3 » compte 23 diapositives. Les sept scènes et la timeline sont dans `outputs/n1-sem3-vdp1/`. La distinction visuelle entre les signes d’addition et les signes des nombres suit le storyboard. Le clip de prononciation de la diapositive 19 garde son mouvement et son audio.

Le MP4 de 120,213 s contient 3 606 images en 1920 × 1080 à 30 i/s, H.264 et AAC. Le décodage complet, la couverture des 23 diapositives et 39 repères dans le fichier encodé ont été contrôlés. La première définition a été reformulée en « Une suite d’additions de nombres est une expression numérique » pour lever une ambiguïté de diction. La reconnaissance indépendante de la version finale a confirmé cette formulation, les nombres signés dans les exemples et la phrase arabe. L’audio de la prononciation intégrée correspond aux échantillons source et à la piste AAC. Les 18 tests du studio et TypeScript ont réussi.

La puce publique a été relue en K4 dans « P1 / Semaine 3 ». L’API a vérifié l’empreinte du fichier dans « Livrable video / 1AC / Semaine 3 ». Une requête anonyme a confirmé l’accès au MP4. N4 et O4 affichent le 17/11/2026 et 17:49, heure de Casablanca. Les trois copies locales de la compétence Digital Lab sont synchronisées. [Référence de la leçon](skill/digital-lab-project/references/n1-sem3-vdp1.md)

## 3AC · Semaine 4 · Produit et quotient de racines carrées

Les deux VDP actives de F8 et F15 ont été produites : 16 diapositives et sept scènes chacune. Les objectifs utilisent des formules mathématiques natives dans le bandeau. Les conditions sont explicitées : a et b positifs ou nuls pour le produit ; a positif ou nul et b strictement positif pour le quotient. Le lot reprend Soukaina avec Eleven v4, vitesse 0,94, stabilité 0,45 et pauses de réflexion.

Les exports de 107,605 s et 101,781 s sont dans outputs/n3-sem4/vdp1/ et vdp2/. Décodage intégral 1080p30 H.264/AAC, couverture des 32 diapositives, 92 repères encodés et correspondance des 14 prises dans l’AAC ont été vérifiés. Les fractions hautes disposent désormais d’un conteneur adapté ; les dix scènes mathématiques passent le contrôle de limites du studio. Les conditions et nombres ont été examinés par reconnaissance indépendante. Une seconde transcription retrouve « quotient » dans les deux passages ambigus pour Whisper small. Les 18 tests du studio, TypeScript, 12 tests Google et le build passent. Next.js 16.4.4 signale une mise à jour de sécurité à prévoir.

Les puces publiques sont confirmées en K8 et K15 dans « P1 / Semaine 4 » (gid 1798831664). Les deux empreintes Drive correspondent aux exports locaux. Les en-têtes MP4 sont accessibles sans compte Google. N8–O8 indiquent le 19/11/2026 à 16:27, et N15–O15 à 16:30, heure de Casablanca. La colonne J est conservée. Voir [la référence de production](skill/digital-lab-project/references/n3-sem4-vdp1-vdp2.md). Les compétences sont synchronisées entre les trois copies locales ; le projet et le miroir codex-skills ne sont pas des dépôts Git, donc aucune publication GitHub n’a été effectuée.

## 3AC · Semaine 4 · VDP2 · V2 vocabulaire corrigé

L’utilisateur a confirmé le 19 novembre 2026 que « Quotient » exige une correction de diction et de syllabification. La V2 reprend le modèle simplifier : quo, puis tient, séparateur estompé et réunion en quotient sur une ligne stable. Le composant PronunciationLine accepte des parties et largeurs mesurées. Le schéma contrôle l’orthographe finale et les repères distincts. La prise retenue pour cet insert est Google Kore ; les six autres scènes et leurs WAV Soukaina sont conservés.

Le MP4 de 102,72 s (3 081 images) est dans outputs/n3-sem4-v2/vdp2/. Le décodage complet 1080p30 H.264/AAC, 55 repères, la coupe PCM avec son gain et les sept débuts de prise dans l’AAC sont vérifiés. Les 19 tests et TypeScript passent. Les sorties ASR de sons isolés restent approximatives et ne certifient pas la phonétique. Le groupe week-four pointe vers cette V2 et la VDP1 existante ; l’ancienne VDP2 est conservée comme historique.

La révision utilise le même fichier Drive et la puce publique K15. Les métadonnées, l’empreinte 8bd7ba51e32401e393d65a9db3c9caec et l’accès MP4 anonyme (HTTP 206) sont confirmés. N15–O15 conservent le 19/11/2026 à 16:30. Le handoff et les références des compétences sont synchronisés localement ; aucune publication GitHub n’est effectuée. Voir [la référence de production](skill/digital-lab-project/references/n3-sem4-vdp1-vdp2.md).

## Dates dans les alertes de storyboards · 24 novembre 2026

Le suivi renvoie la création Drive et la première détection dans le tableau, en UTC et en heure de Casablanca. Les dates restent distinctes de l’insertion exacte du lien dans Sheets. La migration conserve les clés déjà vues et n’attribue pas de fausse date aux anciennes entrées. Les trois nouveaux tests passent ; le contrôle réel des 25 onglets réussit et new reste vide. Le dernier storyboard signalé en F16 de P1 / Semaine 2 a été créé dans Drive le 24/11/2026 à 09:18.

L’automatisation active toutes les deux heures conserve son chat, sa cadence et sa publication uniquement en présence d’un nouveau storyboard. Ses tableaux ajoutent « Ajout repéré le » et « Créé dans Drive ». Aucun changement dans les cellules Sheets. Les références sont synchronisées localement ; aucune publication GitHub. [Détails et limites](skill/digital-lab-project/references/storyboard-monitoring.md)

## Remarques de l’inspecteur · reçues le 24 novembre 2026 · en attente

L’utilisateur demande uniquement l’enregistrement et annonce d’autres remarques. Neuf captures et cinq DOCX ont été copiés à l’identique dans reference/inspector-revisions/2026-11-24/, avec manifeste SHA256 vérifié. Les captures concernent les VDP1, VDP2 et VDP4 de 3AC semaine 3 ainsi que la VDP4 de 1AC semaine 2. Les DOCX concernent les quatre VDP de 3AC semaine 3 et la VDP1 de 1AC semaine 3.

Les annotations visibles sont consignées comme points à vérifier ; les cinq DOCX ne sont pas encore relus. Les libellés V2 dans les captures doivent être confrontés aux versions réellement examinées, le handoff décrivant aussi des livraisons V4. Aucune correction, voix, vidéo, donnée Google ou automatisation n’a été changée. Attendre la suite des remarques et l’accord de l’utilisateur avant de modifier. [Dossier de collecte](skill/digital-lab-project/references/inspector-notes-2026-11-24.md)

## Rapport consolidé des remarques de l’inspecteur · 24 novembre 2026

À la demande d’un rapport sous forme de tableau, les cinq DOCX ont été lus, leurs tableaux extraits et leurs quinze images intégrées inspectées, avec les neuf captures déjà reçues. Le rapport local reference/inspector-revisions/2026-11-24/consolidated-report.json contient 41 entrées regroupées pour six vidéos et les consignes transversales. La notation du a, le vocabulaire périodique, la flèche de non périodique et les deux formulations sur l’abscisse de la fiche VDP4 demandent validation. Les versions V2 signalées doivent être rapprochées des vidéos réellement examinées avant de comparer avec les V4 documentées. Aucune modification de vidéo ni de données Google n’est effectuée. [Remarques et points à valider](skill/digital-lab-project/references/inspector-notes-2026-11-24.md)


## 1AC · Semaine 3 · VDP1 · V2 inspecteur · 24 novembre 2026

L’utilisateur a autorisé de commencer par la fiche Revision_Video_P1_MATHS_N1_SEM3_VDP1 (1).docx, identique par SHA256 à la pièce déjà archivée avec le suffixe (1) (1). Les deux corrections sont réalisées : nouvelle prise arabe pour حصة et opérateur + noir entre (+4) et (−3). Le français Kore, les six autres WAV et le clip « Expression » de la diapositive 19 sont conservés. scripts/revise-n1-sem3-vdp1.py isole cette révision sans écraser la V1 ; la V2 est disponible dans le studio et dans les scripts de rendu et vérification.

Le MP4 outputs/n1-sem3-vdp1-v2/P1_MATHS_N1_SEM3_VDP1_V2.mp4 contient 3 611 images, 120,384 s avec padding AAC, en 1080p30 H.264/AAC. Décodage intégral, couverture des 23 diapositives, 39 repères encodés, 19 tests et TypeScript passent. Le PCM français est identique ; les sept débuts de scène, le nouvel arabe et le clip source correspondent à l’AAC. La reconnaissance indépendante retrouve الحصة dans la nouvelle prise puis dans l’AAC final, sans certifier toute la phonétique. Le + noir a été examiné dans le MP4.

La révision remplace le même fichier Drive public et conserve la puce K4 dans P1 / Semaine 3. Empreinte b3928997e17f85cc68ddb6fc359dd3ef, en-tête MP4 accessible anonymement en HTTP 206. N4/O4 sont identiques avant et après livraison : 17/11/2026 et 16:49 lors de cette relecture. Cette valeur observée diffère de l’ancienne note 17:49 Casablanca ; aucune correction d’horodatage n’est déduite de cette divergence. Les cinq autres vidéos du dossier inspecteur restent en attente. Les copies locales de la compétence sont synchronisées ; projet et miroir codex-skills sans dépôt Git, aucune publication GitHub.


## Écart au script confirmé · contrôle du 25 novembre 2026

Après le signalement de l’utilisateur, une comparaison ciblée du PowerPoint original avec le plan et les textes de la VDP1 1AC semaine 3 confirme des reformulations dans la première définition (diapositive 6), dans la définition des termes (12), ainsi que la suppression d’une répétition vocale en 4. Les deux définitions ont changé dans la narration et à l’écran. Ces écarts sont antérieurs à la V2 ; la correction du 24 novembre conservait exactement le français existant et les a donc conservés aussi. La fidélité intégrale au script n’est pas acquise malgré les contrôles audio, graphiques et techniques réussis. Les constatations détaillées restent locales dans outputs/n1-sem3-vdp1-v2/script-fidelity-findings.json. Ce contrôle ciblé ne conclut pas sur toutes les productions.

État : écarts constatés, non restaurés. Aucun MP4, audio, générateur ou lien Google n’est modifié par cet audit. Avant une prochaine production/révision concernée, faire le relevé source/narration/texte visible et présenter les écarts ; conserver les formulations source. Toute reformulation pédagogique, correction de répétition ou modification éditoriale exige une décision explicite de l’utilisateur, même si elle paraît améliorer la diction.


## Règle explicite sauvegardée · 25 novembre 2026 · contenu intouchable

À la demande de l’utilisateur, les compétences digital-lab-project et presentation-video portent désormais une règle prioritaire : texte de voix off et contenu du storyboard intouchables, sauf correction précise explicitement demandée ou approuvée. Aucune initiative de reformulation, suppression d’une répétition, modification de condition ou adaptation de contenu au TTS. Les ajustements de diction, pauses, animation et mise en page restent soumis à la conservation exacte du contenu. Comparaison source/narration et source/texte visible exigée avant génération ou publication ; les anciens comptes rendus de reformulation ne valent pas autorisation.

Règle ajoutée aux six points d’entrée des compétences (projet, installation utilisateur et miroir local), à la base de connaissances et aux instructions AGENTS.md du projet. Les autres références de présentation vidéo propres à d’autres projets sont préservées. Aucun code de production, audio, MP4, cellule Sheets ou fichier Drive n’est modifié. Les divergences déjà constatées dans la VDP1 de 1AC semaine 3 restent non restaurées ; cette mise à jour d’instructions ne les corrige pas. Synchronisation locale uniquement, aucune publication GitHub : les emplacements du projet et du miroir ne sont pas des dépôts Git.


## 1AC · Semaine 3 · VDP1 · V3 script source restauré · 25 novembre 2026

Après le feu vert de correction, la source F4 a été récupérée à nouveau et confirmée identique à l’archive. scripts/restore-n1-sem3-vdp1.py reconstruit la narration directement depuis les 23 bandes source, avec OMML pour les nombres signés. Il rétablit les deux définitions visibles, les formulations des exemples/vocabulaire et la répétition de l’objectif. La diction est ajustée par une pause, sans remplacement de mots. Kore reste la voix française ; l’arabe validé en V2, le + noir et le clip original « Expression » sont conservés. Les contrôles de fidélité sont distincts de l’alignement et du décodage.

L’export outputs/n1-sem3-vdp1-v3/P1_MATHS_N1_SEM3_VDP1_V3.mp4 contient 3 798 images, 126,613 s avec padding AAC, 1080p30 H.264/AAC. Décodage intégral, 23 diapositives, 38 repères, correspondance AAC des prises/insert arabe/clip, quatre tests contre les reformulations, 19 tests studio et TypeScript passent. Relecture indépendante du français et de l’arabe encodés, avec vérification secondaire ciblée ; les ambiguïtés orthographiques ASR ne valent pas certification phonétique complète. Les textes de définition et le + noir sont vérifiés dans le MP4.

Livraison par révision du même fichier Drive public, puce K4 confirmée, MD5 3c1ab05fa1ebd19fbff02f51e08ef9a7 et en-tête MP4 anonyme HTTP 206 vérifiés. N4/O4 inchangées (17/11/2026, 16:49 affichés). Les constats V2 restent historiques ; leur restauration est réalisée dans la V3. Les cinq autres dossiers restent en attente. Handoff et compétences Digital Lab synchronisés localement ; aucun dépôt Git dans le projet ou miroir, aucune publication GitHub. Voir references/n1-sem3-vdp1.md pour reproduction et limites.


## 1AC · Semaine 3 · VDP1 · V4 voix du vocabulaire unifiée · 25 novembre 2026

Nouvelle règle explicite : générer les passages de vocabulaire avec le profil principal validé de la vidéo pour cette langue et une animation native ; ne plus réutiliser la vidéo ni le son intégrés au PPT. Règle ajoutée aux six points d’entrée Digital Lab/présentation vidéo, à leurs références de prononciation, à la base de connaissances et à AGENTS.md, en préservant les références d’autres projets. Les anciennes méthodes et exceptions de voix distincte sont historiques.

La V4 de P1_MATHS_N1_SEM3_VDP1 applique cette règle : nouvelle prise Kore et Ex–pre–ssion réunis en Expression avec PronunciationLine. Aucun clip du PPT dans la timeline. Six scènes V3 identiques, début vocal Kore inchangé, aides phonétiques hors image. 3 673 images, 122,453 s, 1080p30 H.264/AAC ; décodage, 23 diapositives, 50 repères extraits, états syllabiques encodés, 19 tests, quatre tests source et TypeScript vérifiés. Profil principal et prise AAC contrôlés (corrélation 0,9997) ; reconnaissance bornée documentée sans certification phonétique complète.

Révision du même fichier Drive public, puce K4 relue, MD5 d2e46ddacd6ce888a3663e2220a5cd8b et accès anonyme HTTP 206 confirmés. Dates existantes conservées. Le rapport de workflow demandé distingue durées mesurées et intervalles reconstruits ; journal outputs/n1-sem3-vdp1-v4/workflow-timings.json. Les autres dossiers restent en attente. Compétences synchronisées localement, sans publication GitHub (projet et miroir sans dépôt Git).


Rapport de workflow V4 créé le 25 novembre à 12:58:29 Casablanca : outputs/n1-sem3-vdp1-v4/Rapport-workflow-et-temps-V4.html. Quinze étapes détaillées, mesures de commandes et intervalles reconstruits séparés. Parcours tracé du premier artefact à la livraison : 19 min 56 s, dont rendu MP4 1 min 50 s ; jusqu’au rapport : 29 min 31 s. Lecture initiale non chronométrée, sous-mesures non additives. Le rapport et son journal restent locaux.


Rapport de workflow enrichi à la demande de l’utilisateur : le même fichier outputs/n1-sem3-vdp1-v4/Rapport-workflow-et-temps-V4.html contient maintenant 15 fiches et 67 opérations, avec entrées, traitement, sorties, critères/limites, temps disponibles et distinction automatisation/relecture de l’agent. Trois images du MP4 sont intégrées au HTML pour la lecture hors connexion ; les anciens temps sont conservés sans être réinterprétés comme des mesures CPU. Navigation et fichiers de preuve vérifiés ; empreinte MP4 inchangée. Données détaillées dans workflow-steps-detailed.json. Cette tâche ne modifie aucune vidéo, voix, timeline de production ni donnée Google. Synchronisation locale des références ; aucune publication GitHub.


Le rapport V4 précise désormais un budget pour chacune des 15 étapes. Ces fourchettes sont explicitement des estimations de préparation pour une correction similaire, avec vidéo/source déjà contrôlées et runtime en cache, pas un découpage mesuré a posteriori. Budget séquentiel indicatif : environ 20 à 40 minutes, rapport compris ; les mesures historiques restent inchangées dans workflow-timings.json. Les budgets sont sauvegardés séparément dans workflow-planning-estimates.json et affichés dans chaque fiche. Aucun MP4, audio ou fichier Google modifié par cette mise à jour documentaire.


## V5 Expression français et tableau illustré · 25 novembre 2026

Après le signalement d’un accent anglais dans la V4, la V5 réenregistre la scène entière avec contexte français source, Kore conservée, langue fr-FR et style de diction française dans les métadonnées non prononcées. Le générateur Gemini tient compte de langue/style dans son cache et conserve les signatures historiques sans ces options. Deux tests couvrent cette compatibilité et l’invalidation ; 19 tests studio et TypeScript passent. Six autres scènes identiques, contenu source et animation native conservés, aucun média PPT. Prises brute/encodée détectées en français et second contrôle acoustique favorable, sans certification humaine complète.

Export outputs/n1-sem3-vdp1-v5/P1_MATHS_N1_SEM3_VDP1_V5.mp4, 3 682 images, 122,752 s, 1080p30 H.264/AAC. Décodage complet, couverture 23 diapositives, 48 repères extraits et prise encodée vérifiés. Même fichier Drive, puce publique K4, empreinte 3a822dd27b1929a2ff5413cc9538b847 et en-tête anonyme HTTP 206 confirmés, dates conservées. La règle d’accent français figure dans les six copies de compétences et leurs références ; autres langues inchangées.

Le tableau des corrections demandé avec les images est produit par scripts/build-inspector-illustrated-report.py dans outputs/inspector-revisions/Tableau-corrections-avec-images.html. Il reprend 41 points pour six vidéos, avec les neuf captures et quinze images des DOCX d’origine, vérifiées par empreinte et par relation OOXML. Images avant correction signalées, agrandissement et filtres disponibles. Deux points inspecteur sont traités pour 1AC semaine 3 VDP1 ; les 39 autres restent à contrôler/préciser (dont cinq ambiguïtés). Aucun des cinq autres dossiers n’est corrigé par la création du tableau. Le dossier source et les médias restent locaux, hors compétences/GitHub. Synchronisation locale des références effectuée ; aucune publication GitHub.


## Nouveaux liens détectés le 25 novembre 2026 à 16:08 Casablanca

Le contrôle API des 25 onglets trouve 67 storyboards actifs et sept nouveaux liens : 2AC semaine 3 VM2 (F12), puis 3AC semaine 5 VM1 (F7), VM2 (F14), VM3 (F21), VDP3 (F22), VM4 (F28) et VDP4 (F29). Tous les nouveaux liens sont sans vidéo et le tableau affiche Pas de storyboard. La première détection est le 25/11/2026 à 16:08 ; créations Drive : 15:02 pour la VM2 de 2AC, 15:04 pour les six fichiers de 3AC semaine 5. Ces créations ne prouvent pas la date exacte d’insertion dans Sheets.

Bilan courant : neuf storyboards sans vidéo (sept VM, deux VDP), dont huit hors En cours (six VM, deux VDP). La VM4 de 3AC semaine 4 reste En cours sans vidéo. Avec vidéo déjà liée, la VDP2 de 1AC semaine 2 et la VDP1 de 1AC ainsi que les quatre VDP de 3AC semaine 3 sont affichées en correction. Les clés et premières détections sont mémorisées par le script ; aucun nouveau rendu ni changement Sheets/Drive n’a été lancé par ce contrôle.


## V5 · 3AC semaine 3 VDP1 · Révision du 25 novembre 2026

L’utilisateur autorise cette leçon uniquement. La source courante téléchargée via API est identique au PPTX archivé. Les 30 bandes de voix et les zones pédagogiques ont été comparées à la V4. Les reformulations antérieures ont été retirées ; la voix reprend les mots source, avec expansions orales tracées des notations/ordinaux et ponctuation technique de fin de phrase. L’explication française de l’objectif validée par la fiche et la syllabification native explicitement demandée sont les deux exceptions documentées localement. Une maladresse grammaticale de source est conservée et signalée dans l’audit, sans correction silencieuse.

Huit points de l’inspecteur sont traités et vérifiés : définition/synthèse sans ajout de condition, notation puis lecture séparées, deux schémas progressifs, trois étapes de recherche, préambules des propriétés conformes à la source et marqueur Faux distinct de la multiplication. Les fondus au noir sont supprimés pour cette leçon. Le a de la définition et du radical reprend la graphie mathématique italique grasse de la diapositive 6 ; l’intention exacte de l’annotation non précisée reste à confirmer si une autre graphie était visée. Ne pas déclarer ce dernier point entièrement validé par l’inspecteur.

Les neuf nouvelles prises utilisent Soukaina, Eleven v4, langue fr, vitesse 0,94 et stabilité 0,45. Le passage Ra–cine rejoint Racine avec PronunciationLine, sans média intégré au PPT. Les aides phonétiques restent hors image. Détection indépendante française sur les neuf scènes ; les unités isolées et le mot entier ont aussi été reconnus sans texte attendu. Le second service d’analyse acoustique était indisponible (HTTP 503) : ne pas revendiquer une certification phonétique humaine. Les corrélations AAC contrôlent les neuf débuts de scène et les trois unités de prononciation.

Reproduction : scripts/revise-n3-sem3-vdp1-v5.py prepare ; génération ElevenLabs avec le profil ci-dessus ; align-n3.py sur src/video/n3-sem3-vdp1-v5-voice-plan.json ; pace-n3.py vers n3-sem3-elevenlabs-v5-vdp1-paced, sortie src/video/n3-sem3-vdp1-v5-paced-plan.json, pause cible 0,65 s ; étape timeline ; npm run render:storyboards -- n3-sem3-vdp1-v5 ; verify-storyboard-batch.py n3-sem3-vdp1-v5 ; étape check. Quatre tests dans scripts/test-n3-sem3-vdp1-source.py refusent la réintroduction des réécritures, une omission et la perte du radical OMML. TypeScript et les 19 tests studio passent.

Export local : outputs/n3-sem3-v5/vdp1/P1_MATHS_N3_SEM3_VDP1_V5.mp4, 5 215 images, 173,845 s, 1080p30 H.264/AAC. Décodage complet, couverture 30 diapositives, aucune image noire détectée ; 89 repères extraits du MP4 et états corrigés revus. Sources, voix, captures et audits détaillés restent locaux.

Livraison API par révision du même fichier public en K8, onglet P1 / Semaine 3. Puce, dossier, empreinte MD5 b2e8ceff12c9c0f3a619a7c49440e4f0 et en-tête MP4 anonyme HTTP 206 vérifiés ; dates existantes conservées. Le rapport illustré conserve 41 points et 24 images initiales : dix points vérifiés au total (deux N1 et huit N3), 31 en attente dont cinq à préciser. Les quatre autres vidéos du dossier inspecteur restent hors de cette révision.

Compétences synchronisées localement dans le projet, le dossier installé et le miroir codex-skills. Aucun dépôt Git présent dans le projet ou le miroir ; aucune publication GitHub.


## V6 · 3AC semaine 3 VDP1 · Phrase de notation complète · 25 novembre 2026

La comparaison utilisateur révèle une omission visuelle dans la V5 : l’amorce et la conjonction de la phrase de notation avaient disparu, alors que la voix source était complète. La V6 restitue tous les mots et la ponctuation de cette phrase, en révélant l’amorce, le radical puis la lecture sur leurs repères vocaux. La capture originale est archivée sans modification dans le dossier de référence local ; le tableau illustré la rattache au point concerné.

La correction est limitée aux éléments visuels de cette phrase dans la scène Définition. Les huit autres scènes, les schémas, les neuf WAV, la narration et les durées sont identiques à la V5. Les pistes AAC extraites des deux MP4 sont strictement identiques octet par octet. Aucune nouvelle génération de voix n’est effectuée.

Script reproductible : scripts/fix-n3-sem3-vdp1-definition-v6.py prepare ; npm run render:storyboards -- --stills --math-proof n3-sem3-vdp1-v6 ; npm run render:storyboards -- n3-sem3-vdp1-v6 ; verify-storyboard-batch.py n3-sem3-vdp1-v6 ; étape check du script V6. Le contrôle compare la phrase visible complète au paragraphe pédagogique de la diapositive 7, indépendamment de la bande de voix, et rejette l’omission de l’amorce ou de la conjonction. TypeScript passe.

Export outputs/n3-sem3-v6/vdp1/P1_MATHS_N3_SEM3_VDP1_V6.mp4 : 5 215 images, 173,845 s, H.264/AAC 1080p30. Décodage complet et absence de noir vérifiés, 91 repères encodés extraits ; états de la phrase avant/après relus. Les neuf prises correspondent à l’audio encodé. Révision du même fichier public en K8, dossier Livrable video / 3AC / Semaine 3 ; empreinte 0b59579fcb92737106a74bd32f27ab93, puce et accès anonyme HTTP 206 vérifiés, dates existantes conservées. Rapport : 41 points, 25 images originales, dix points traités au total ; les clarifications antérieures et les quatre autres dossiers restent inchangés.

Compétences synchronisées localement dans les trois copies ; aucun dépôt Git dans le projet ou le miroir, aucune publication GitHub.


## V5 · 3AC semaine 3 VDP2 · Comparaison des racines carrées · 25 novembre 2026

L’utilisateur autorise la correction de cette vidéo, puis confirme deux points : corriger la graphie de la carte en Racine carrée et rattacher la capture périodique à N3 SEM3 VDP3. Cette dernière remarque est déplacée dans le rapport vers VDP3, avec son image et la trace de confirmation ; aucune vidéo VDP3 n’est modifiée ici. Les huit points réellement associés à VDP2 sont traités et vérifiés.

La source courante récupérée par API est identique au PPTX archivé, 18 diapositives. Les six scènes reprennent les formulations source, avec les deux remplacements précis de narration demandés par la fiche : explication française de l’objectif regroupant les diapositives 2–3 et question explicative de la diapositive 14. Les notations numériques sont développées oralement, sans autre reformulation. La répétition artificielle est absente ; aucune occurrence de strictement ou condition ajoutée ne subsiste. Le paragraphe pédagogique complet de la propriété, les quatre comparaisons et leurs signes sont contrôlés séparément de la narration contre les zones source. Les trois cartes reprennent leur disposition dans l’image du storyboard, avec la correction orthographique explicitement approuvée.

Les deux inégalités bleues apparaissent séparément après le préambule complet. Les nombres et signes de l’exemple s’animent sur leurs mots. Le repère textuel Faux se distingue de la multiplication ; une pulsation douce pendant l’explication et l’accent simultané sur les deux radicandes négatifs suivent la consigne. repeatPulse est un champ facultatif des visuels VDP : cycle de 48 images, début sur le repère de pulsation, amplitude/atténuation discrètes. Les scènes existantes qui n’activent pas ce champ gardent leur comportement. Aucun fondu au noir.

Les six prises utilisent Soukaina, Eleven v4, langue fr, vitesse 0,94, stabilité 0,45. La prononciation Com–pa–rer rejoint Comparer avec PronunciationLine et la voix principale ; aucun média PPT ni guide phonétique affiché. Reconnaissance indépendante française sur les six scènes. Un second contrôle acoustique Gemini, sans texte ni phonèmes attendus, retrouve les trois syllabes françaises et le mot entier sans lecture anglaise signalée. Une fenêtre locale trop courte du premier son a produit une transcription manifestement impossible pour sa durée ; ce résultat ASR est annoté comme non fiable, sans modifier la bonne prise. Les six débuts de scène et les quatre unités de prononciation concordent avec l’AAC encodé. Ces contrôles automatiques ne sont pas une certification phonétique humaine complète.

Reproduction : scripts/revise-n3-sem3-vdp2-v5.py prepare ; génération ElevenLabs avec le profil validé ; align-n3.py sur src/video/n3-sem3-vdp2-v5-voice-plan.json ; pace-n3.py vers n3-sem3-elevenlabs-v5-vdp2-paced et src/video/n3-sem3-vdp2-v5-paced-plan.json, pause cible 0,65 s ; étape timeline --correct-card-spelling ; npm run render:storyboards -- n3-sem3-vdp2-v5 ; verify-storyboard-batch.py n3-sem3-vdp2-v5 ; étape check. Le reçu local user-approvals.json conserve l’accord orthographique et l’attribution de la remarque périodique. TypeScript, les 19 tests studio et quatre tests source dédiés passent. Ces derniers refusent une réécriture non approuvée, la perte d’un connecteur de la propriété et un signe de comparaison modifié.

Export outputs/n3-sem3-v5/vdp2/P1_MATHS_N3_SEM3_VDP2_V5.mp4 : 2 907 images, 96,917 s, H.264/AAC 1080p30. Décodage intégral, absence de noir et couverture des 18 diapositives vérifiés ; 53 repères extraits du MP4, états corrigés revus. Livraison API par révision du même fichier public en K15, dossier Livrable video / 3AC / Semaine 3. Puce, MD5 2156e7db5546d12b04696693ffe0dc94 et en-tête anonyme HTTP 206 confirmés ; dates existantes conservées. Le rapport illustré contient toujours 41 points et 25 images : 18 points vérifiés, 23 en attente dont cinq à préciser. VDP2 compte huit points vérifiés ; VDP3 compte désormais dix points, dont la capture périodique. Les trois autres dossiers inspecteur restent en attente.

Compétences synchronisées dans les trois copies locales ; aucun dépôt Git dans le projet ou le miroir, aucune publication GitHub.


## V5 · 3AC semaine 3 VDP3 · 26 novembre 2026

Les dix points inspecteur de cette vidéo sont corrigés et vérifiés. La source API courante correspond au PPTX archivé de 31 diapositives. Les dix scènes restaurent les formulations source ; seules les corrections précises approuvées sont appliquées : cohérence de la narration de la fraction négative avec le visuel de la diapositive 18, coquille Car de la diapositive 11 et numérateur 225 seul avant l’égalité finale correcte. Les accords sont enregistrés dans outputs/n3-sem3-v5/vdp3/user-approvals.json. La lecture du nombre décimal suit la fiche inspecteur. L’objectif source et sa progression validée sont conservés ; les maladresses source non autorisées restent signalées sans réécriture.

Définition et propriété complètes, noires et de taille uniforme ; légendes différées sur leurs mots, exposants noirs, accents sur le dénominateur puis l’exposant existant sans dupliquer le chiffre. Chaque égalité utilise une seule composition KaTeX, avec réserves invisibles pour stabiliser la géométrie pendant les révélations. Deux lignes partagent la colonne des égalités. La mesure des pixels du MP4 donne un écart nul entre axes des fractions et des égalités ; les barres restent fixes avant/après résultat. Le champ facultatif toFrame permet une sortie précise d’un visuel, validée dans les bornes de la scène ; les leçons ne l’utilisant pas conservent leur comportement.

Illimité et Périodique suivent le modèle natif PronunciationLine : parties orthographiques complètes, puis réunion du mot, même voix principale Soukaina, Eleven v4, langue fr, vitesse 0,94, stabilité 0,45. Aucun média PPT ni aide phonétique à l’image. La remarque pé–rio est bien attribuée par l’utilisateur à VDP3. Une confusion acoustique m/n a été corrigée avec un dictionnaire IPA français non prononcé, uniquement sur les deux prises concernées, sans modifier les mots source. Son cache privé local est nécessaire pour reproduire exactement ces prises ; ne copier aucun identifiant privé, locateur ni secret dans les compétences ou GitHub. Reconnaissance indépendante des dix scènes et analyse acoustique ciblée des sons et mots ; les réponses secondaires incomplètes sont annotées comme non probantes, sans certification phonétique humaine complète. Les dix débuts de scène et neuf unités de prononciation concordent avec l’AAC final.

Reproduction : scripts/revise-n3-sem3-vdp3-v5.py prepare, préparation privée de diction par scripts/prepare-n3-sem3-illimite-voice.mjs, génération du plan vocal, align-n3.py, pace-n3.py, étape timeline, npm run render:storyboards -- n3-sem3-vdp3-v5, verify-storyboard-batch.py n3-sem3-vdp3-v5, étape check. scripts/test-n3-sem3-vdp3-source.py contient quatre tests contre reformulation, omission, erreur de formule et égalité intermédiaire fausse. scripts/check-n3-sem3-vdp3-layout.py vérifie les axes encodés. TypeScript et les 19 tests studio passent. Les audits de narration et de contenu visible sont distincts et comparent les zones source réelles, y compris les formules OMML.

Export outputs/n3-sem3-v5/vdp3/P1_MATHS_N3_SEM3_VDP3_V5.mp4 : 4 766 images, 158,869 s, H.264/AAC 1920×1080 à 30 images/s. Décodage intégral, couverture des 31 diapositives, absence de noir et 105 repères encodés contrôlés ; crête audio −5,7 dB. Livraison API par révision du même fichier public, puce K22 du suivi P1 / Semaine 3, dossier Livrable video / 3AC / Semaine 3. MD5 9740ca08282b0322ab6d286e27428057, puce, accès anonyme HTTP 206 et en-tête MP4 vérifiés ; cellules de dates existantes conservées. Reçu local delivery.json. La source, les prises, les captures et les audits détaillés restent locaux.

Le tableau illustré conserve 41 points et 25 images originales : 28 traités, 13 en attente dont quatre à préciser. VDP3 compte dix points traités ; VDP4 et N1 SEM2 VDP4 ne sont pas révisées ici. L’intention exacte de l’annotation du a dans N3 VDP1 reste à préciser. Références synchronisées dans les trois copies locales Digital Lab et notes de prononciation ajoutées séparément aux trois compétences présentation vidéo ; aucun dépôt Git dans le projet ou le miroir, aucune publication GitHub.


## Anomalie VDP3 V5 signalée après livraison · 26 novembre 2026

La comparaison utilisateur montre que la diapositive 17 ne contient que sa fraction et son résultat, alors que la scène fraction-1 de la V5 ajoute en dessous la formule de la diapositive 15. Vérification directe de source-inventory.json et du générateur : cet ajout est explicitement créé par eq2 puis formula(eq2, ...) ; il ne vient ni d’un cache ni du storyboard de ce passage. L’audit visible compare à tort cette ligne à la diapositive 15, ce qui valide sa formule mais pas son appartenance à la scène. Les contrôles antérieurs et la mention des dix points traités ne constituent donc pas une validation complète de la fidélité de cette scène.

État : anomalie supplémentaire confirmée, correction de production en attente. À ce stade, aucun code de rendu, MP4, fichier Drive ou cellule Sheets n’est modifié. Retirer ce rappel non demandé lors de la correction et contrôler la scène complète contre ses seules diapositives 16–17. Comparer l’ensemble des éléments visibles et leurs transitions aux sources du passage, en détectant aussi les ajouts, pas seulement les omissions ou la validité mathématique. Aucun rappel d’un exemple précédent sans consigne source ou accord explicite. Les preuves détaillées restent locales dans outputs/n3-sem3-v5/vdp3/post-delivery-extra-formula-issue.json.


### Confirmation utilisateur · aucune initiative sur le contenu · 26 novembre 2026

L’utilisateur réaffirme la règle existante après l’ajout indu d’un ancien exemple en VDP3 : aucune initiative sur le contenu pédagogique ou la voix off. Ne pas ajouter de rappel, comparaison, exemple, explication ou élément provenant d’une autre diapositive sans consigne source ou accord précis déjà donné. Toute anomalie, incohérence ou correction proposée doit être signalée avec le passage source et la modification exacte envisagée ; attendre la confirmation de l’utilisateur avant de modifier ce passage. Ne pas interpréter un accord général de production ou de correction comme l’accord sur une modification particulière. Les accords précis déjà enregistrés restent valables dans leur périmètre. Les ajustements de mise en page et d’animation déjà autorisés restent possibles seulement s’ils ne changent pas le contenu ni la séquence pédagogique. Vérifier les ajouts autant que les omissions à l’échelle des diapositives du passage.

La formule supplémentaire de la V5 reste une anomalie confirmée en attente ; cette mise à jour documentaire n’effectue aucune modification du rendu ni des données Google. Références synchronisées localement, sans publication GitHub.


## V6 · 3AC semaine 3 VDP3 · Suppression du rappel non autorisé · 26 novembre 2026

Après comparaison utilisateur et accord explicite de suppression, la V6 retire uniquement le quatrième visuel de la scène fraction-1 : le rappel de l’exemple précédent qui n’appartient pas aux diapositives 16–17. Le passage conserve ses trois visuels source, ses positions et ses repères. Les neuf autres scènes, tous les textes de narration, les dix fichiers audio et les durées sont strictement identiques à la V5. Les pistes AAC extraites des MP4 V5/V6 sont identiques octet par octet. Aucun appel TTS ni changement de contenu supplémentaire.

Le défaut de la V5 venait du générateur et d’un contrôle comparant une formule supplémentaire à une diapositive extérieure au passage. Les anciens dix points inspecteur traités ne prouvaient pas l’absence de cet ajout. L’anomalie supplémentaire est désormais résolue en V6 ; conserver son historique et la comparaison originale locale. La règle reste : aucune initiative sur le contenu ; toute autre anomalie nécessite confirmation avant modification du passage concerné. Les accords précédents restent limités à leur périmètre.

Reproduction : scripts/fix-n3-sem3-vdp3-extra-example-v6.py prepare ; npm run render:storyboards -- --stills --math-proof n3-sem3-vdp3-v6 ; npm run render:storyboards -- n3-sem3-vdp3-v6 ; verify-storyboard-batch.py n3-sem3-vdp3-v6 ; étape check du correctif ; scripts/check-n3-sem3-vdp3-v6-encoded.py. Deux tests dans scripts/test-n3-sem3-vdp3-extra-example.py refusent la réintroduction du rappel, une substitution par un ancien exemple, une omission et une modification hors périmètre. TypeScript et les 19 tests studio passent. Le contrôle V6 compare tous les visuels du passage à ses propres diapositives ; ne pas employer le contrôle V5 historique comme validation de cette appartenance. Les exports historiques et le générateur V5 restent des traces de la version antérieure, pas le point de départ validé d’une nouvelle livraison.

Export outputs/n3-sem3-v6/vdp3/P1_MATHS_N3_SEM3_VDP3_V6.mp4 : 4 766 images, 158,869 s, H.264/AAC 1920×1080 à 30 images/s. Décodage intégral et absence de noir vérifiés ; 103 repères encodés extraits. Sept images du passage et les 376 images continues de la zone inférieure confirment l’absence de la ligne ajoutée. Les axes fraction/égalité conservent un écart mesuré nul. Les autres contrôles vocaux V5 restent historiques et applicables au son identique ; aucune nouvelle certification phonétique n’est revendiquée.

Livraison API vérifiée sur le même fichier Drive public, puce K22, dossier Livrable video / 3AC / Semaine 3. MD5 955d48c9ac4a5d468a547afa93ccdd6c, taille 9183887 octets, accès anonyme HTTP 206 avec en-tête MP4, dates N22/O22 inchangées. Reçu local delivery.json à 2026-11-26T12:24:53.860958+01:00. L’aperçu studio propose la V6 et identifie la V5 comme historique. Le tableau illustré indique V6 et la correction complémentaire, sans gonfler les 41 points initiaux : 28 traités, 13 restants dont quatre à préciser. Les autres dossiers ne sont pas révisés ici.

Handoff et cinq références Digital Lab synchronisés dans les trois copies locales. Sources, capture de comparaison, prises et audits restent locaux. Aucun dépôt Git dans le projet ou miroir, aucune publication GitHub.


## V5 · 3AC semaine 3 VDP4 · 26 novembre 2026

La V5 est livrée et vérifiée sur le même fichier public. Le storyboard courant récupéré par API correspond aux 47 diapositives archivées ; égalité reconfirmée juste avant livraison. Quatorze scènes rétablissent les formulations source et les textes pédagogiques complets, avec les seules exceptions autorisées. Quatre décisions utilisateur sont consignées dans outputs/n3-sem3-v5/vdp4/user-approvals.json : deux formulations précises sur le point, son abscisse et la réciproque ; chiffres exacts de pi ; objectif limité à sa phrase source, sans l’énumération ajoutée dans la V4. Ce dernier choix remplace la demande antérieure de lecture détaillée des nombres de l’objectif : ne pas remettre cette énumération sous prétexte de corriger une fraction parlée absente de la source choisie. Les exemples mathématiques restent visibles selon le storyboard.

Les définitions, les conditions exprimées en français avec le dénominateur non nul, les conclusions complètes et les légendes sont contrôlées contre leurs propres diapositives. La légende finie de l’exemple décimal suit la fiche inspecteur ; la voix conserve le mot source de ce passage. La position de toute l’écriture de pi reste fixe pendant le changement d’annotation. Un décalage interne de 17 pixels découvert avant publication provenait du type d’atome KaTeX de l’accolade ; un atome ordinaire explicite stabilise aussi les chiffres, pas seulement le conteneur. Les deux cadres de pixels encodés sont maintenant identiques. La propriété est noire, les tailles sont harmonisées, les accolades/accents gardent leur sens et les fondus au noir sont supprimés.

La fidélité est temporelle : la phrase de propriété disparaît avant son tableau, le premier exemple entier disparaît avant le suivant et les explications de l’objectif se terminent avant sa phrase de transition. endFrame est un champ facultatif des liens d’objectif, borné dans sa scène, transmis au mécanisme de fin déjà présent dans LinkedObjective. Les anciennes leçons sans ce champ gardent leur comportement. Le tableau natif source-full conserve les trois libellés complets et utilise setPulses pour des accents discrets sur les mots concernés ; mode historique inchangé. Les fragments de texte multicolores conservent leurs espaces avec xmlSpace preserve.

Deux prononciations natives, Irrationnel et Réel, utilisent Soukaina Eleven v4, français explicite, vitesse 0,94 et stabilité 0,45, comme la voix principale. Aucun son ou clip du PPT et aucune aide phonétique affichée. Une voyelle isolée nasalisée a été corrigée par dictionnaire IPA privé, sans changer les mots ni la voix ; les parties orthographiques restent complètes puis se réunissent selon PronunciationLine. Les dictionnaires, leurs identifiants et les prises détaillées restent locaux. Reconnaissance indépendante en français sur les quatorze prises, avec empreintes actualisées après correction de diction ; huit unités et les quatorze débuts de scène concordent avec l’AAC (corrélation minimale 0,9996). L’analyse acoustique secondaire de Réel est favorable ; celle de la première prise Irrationnel a signalé la voyelle. Les nouvelles analyses secondaires ont échoué avec HTTP 503, et un modèle listé a renvoyé HTTP 404 pour cet accès. Ces échecs ne sont pas des validations et les anciennes analyses ne certifient pas la nouvelle prise. Le contrôle local reconnaît la nouvelle suite syllabique et le mot français ; aucune certification phonétique humaine complète n’est revendiquée.

Extraction source : ne pas classifier uniquement selon y. Dans ce deck, une équation haute est un contenu élève, les graduations basses sont du contenu élève, une consigne est placée plus haut que la bande habituelle, et le tableau contient des cellules à lire. Ces cas sont vérifiés avec les images source ; ce lecteur reste spécifique à ce storyboard, pas un interpréteur universel.

Reproduction : scripts/revise-n3-sem3-vdp4-v5.py prepare ; dictionnaire ciblé via scripts/prepare-n3-sem3-irrationnel-voice.mjs si nécessaire ; génération du plan vocal avec le profil validé ; align-n3.py ; pace-n3.py avec pause minimale 0,65 s ; étapes timeline et audit ; npm run render:storyboards -- n3-sem3-vdp4-v5 ; verify-storyboard-batch.py n3-sem3-vdp4-v5 ; étapes check et scripts/check-n3-sem3-vdp4-v5-encoded.py. Le cache privé des dictionnaires est nécessaire à une reproduction exacte des prises. Cinq tests source/mathématiques, les 19 tests studio et TypeScript passent. Les tests refusent ajouts, omissions, modifications non autorisées et report d’un ancien exemple ; les préfixes décimaux sont vérifiés indépendamment, dont pi par la formule de Machin.

Export outputs/n3-sem3-v5/vdp4/P1_MATHS_N3_SEM3_VDP4_V5.mp4 : 7 063 images, 235,435 s, H.264/AAC 1920×1080 à 30 images/s, crête −4,8 dB. Décodage intégral, 47 diapositives et absence de noir contrôlés ; 157 repères encodés extraits. Mesures indépendantes : écriture de pi stable, aucune ancienne légende entière pendant le nouvel exemple, texte de propriété noir, marqueur de racine de deux correctement placé entre un et deux, anciennes explications absentes après leurs changements de diapositive.

Livraison API sur le même fichier public, puce K29, dossier Livrable video / 3AC / Semaine 3 ; MD5 4bcd87ed0b28111cf421e646321fd339, 14510194 octets. Puce, accès anonyme HTTP 206, en-tête MP4 et dates N29/O29 inchangées vérifiés à 2026-11-26T13:22:34.784666+01:00. Le suivi illustré conserve 41 points et 25 images initiales : 38 traités, trois restants dont deux à préciser. VDP4 a dix points traités, dont le choix utilisateur de voix source ; la capture avec flèche sous non périodique reste à attribuer/préciser et n’est pas modifiée. L’annotation du a en VDP1 et le dossier N1 SEM2 VDP4 restent ouverts. Aucun autre MP4 livré n’est modifié.

Handoff et références Digital Lab synchronisés dans les trois copies locales ; notes de prononciation ajoutées séparément aux trois compétences présentation vidéo en préservant leurs différences. Aucun dépôt Git dans le projet ou le miroir, aucune publication GitHub. Sources, voix, images et audits détaillés restent locaux.


## V6 · 3AC semaine 3 VDP4 · Texte fourni et coupure vocale · 26 novembre 2026

Après comparaison utilisateur, la dernière consigne porte spécifiquement sur la propriété 3 : reprendre exactement le storyboard en tenant compte de la fiche de correction fournie. Ces deux sources ont la même formulation à cet endroit. Cette décision remplace, pour ces deux phrases seulement, les formulations proposées puis approuvées lors de la V5. La V6 reprend mot pour mot le texte et la voix fournis, en conservant l’accent rouge source sur le mot abscisse. Les difficultés logiques de cette formulation ont été expliquées auparavant ; la conformité au texte demandé ne constitue pas une certification de sa justesse mathématique. Ne pas réintroduire les formulations V5 de sa propre initiative. Les décisions sur l’objectif sans énumération et les chiffres exacts de pi restent inchangées.

La coupure signalée à 00:26–00:27 était réelle : pace-n3.py insérait 0,63 s de zéro numérique à 26,945 s, au milieu d’un son de la prononciation Irrationnel. L’alignement estimait un intervalle de 20 ms alors que le PCM était fortement voisé (RMS environ 0,17). Treize autres insertions de cette vidéo sont dans des zones de faible énergie, contrôlées séparément. La V6 supprime uniquement cette pause artificielle dans la prise de vocabulaire : le PCM réparé est exactement celui de la prise brute, et les échantillons avant/après les 15 120 échantillons de silence retirés sont identiques. Aucun mot ni son de la voix originale n’est retranché. Seule la scène de propriété 3 nécessite une nouvelle génération de voix, avec le même profil Soukaina français. Douze autres scènes sont strictement identiques à la V5.

Correctif réutilisable : scripts/speech_pause.py contrôle une fenêtre PCM de 80 ms avant toute insertion. Pour les PCM 16 bits connus, il recherche une zone réellement calme (RMS ≤ −55 dB, crête ≤ −40 dB), sinon ignore et journalise la pause au lieu de couper la parole. Le milieu de deux repères d’alignement n’est pas une preuve de silence. Les formats non validés n’autorisent pas une insertion aveugle. Trois tests couvrent parole active, vrai silence et la coupure réellement signalée ; deux tests V6 couvrent le texte fourni et la protection des autres scènes. TypeScript passe. Les anciennes prises et leurs silences restent archivés ; aucune autre vidéo livrée n’est recalculée par ce correctif.

Reproduction : scripts/revise-n3-sem3-vdp4-v6.py prepare ; génération de son plan vocal unique ; align-n3.py sur le pacing-plan ; pace-n3.py vers n3-sem3-elevenlabs-v6-vdp4-paced ; étape timeline ; npm run render:storyboards -- n3-sem3-vdp4-v6 ; verify-storyboard-batch.py n3-sem3-vdp4-v6 ; étape check ; scripts/check-n3-sem3-vdp4-v5-encoded.py --folder outputs/n3-sem3-v6/vdp4. Les audits vérifient séparément les deux phrases contre les zones élèves source et leur narration contre les bandes de voix. Les autres décisions V5 sont contrôlées sans transformer la dernière demande en permission générale de modifier le contenu.

Export outputs/n3-sem3-v6/vdp4/P1_MATHS_N3_SEM3_VDP4_V6.mp4 : 6 988 images, 232,939 s, H.264/AAC 1080p30, crête −4,8 dB. Décodage intégral, couverture des 47 diapositives, absence de noir et 161 repères encodés contrôlés. Les quatorze prises concordent avec l’AAC (minimum 0,9996) ; la fenêtre réparée a une corrélation de 1,0 avec la prise brute. Les contrôles de placement de pi, des anciens exemples, du tableau et du point sur la droite passent. La nouvelle prise de propriété est reconnue indépendamment en français ; les transcriptions homophones ne modifient pas la source. Aucune certification phonétique humaine complète.

Livraison par révision du même fichier public en K29, dossier Livrable video / 3AC / Semaine 3 ; MD5 b52436dabe0af27dd338cac272a2ce14, 14296808 octets. Puce, accès anonyme HTTP 206, en-tête MP4 et dates N29/O29 inchangées vérifiés à 2026-11-26T16:19:02.612887+01:00. La comparaison originale du 26 novembre est archivée sans modification et ajoutée au tableau illustré. Celui-ci conserve 41 points, avec 26 images : 38 traités, trois restants dont deux à préciser. Les deux lignes de propriété portent désormais le choix source de la V6 ; l’incident audio est un complément, pas un nouveau point artificiel. La flèche non attribuée et les autres dossiers ouverts ne sont pas modifiés.

Handoff et références Digital Lab synchronisés dans les trois copies locales ; références présentation vidéo ajustées séparément en conservant leurs différences. Aucun dépôt Git dans le projet ou le miroir, aucune publication GitHub. Images, voix, contenu détaillé et caches privés restent locaux.


## V7 · 3AC semaine 3 VDP4 · Choix limitée · 26 novembre 2026

Après comparaison, la fiche initiale demandait finie alors que le storyboard et la voix utilisent limitée. Le dernier choix explicite utilisateur retient limitée. La V7 remplace uniquement ce mot visible et sa réserve de mise en page invisible ; tous les autres champs, les quatorze voix et les durées restent identiques à la V6. Cette décision remplace seulement cette demande de la fiche, sans annuler les autres corrections. La propriété 3 selon le texte fourni et la réparation de la coupure restent conservées.

Reproduction : scripts/fix-n3-sem3-vdp4-limitee-v7.py prepare ; rendu n3-sem3-vdp4-v7 ; verify-storyboard-batch.py ; étape check ; contrôle encodé des placements. TypeScript passe. Export 6 988 images, 232,939 s, H.264/AAC 1080p30, 161 repères encodés, décodage intégral sans noir inattendu. AAC entier strictement identique à la V6 ; coordonnées de 2,25 identiques avant/après légende. Livraison API sur le même fichier public en K29, dates conservées, puce et accès anonyme HTTP 206 vérifiés. MD5 bccfd8345ce1f093a8ac63cb8c02786b, 14302136 octets, reçu outputs/n3-sem3-v7/vdp4/delivery.json à 2026-11-26T17:13:32.137338+01:00. La flèche non périodique reste à préciser. La comparaison originale est archivée sans modification pour le tableau illustré.


## V2 · 1AC semaine 2 VDP4 · Signe du cinq positif · 26 novembre 2026

La correction autorisée ajoute le signe + devant le cinq positif dans la paire de nombres et dans la conclusion de l’exemple des opposés. Les deux valeurs absolues restent 5. Les timecodes fournis 01:25–02:25 ne correspondent pas à la durée actuelle de 85,077 s ; les passages ont été identifiés par leur contenu vers 00:23–00:41. Source PPTX API identique au fichier local de 19 diapositives ; vidéo publiée avant révision identique au MP4 local, MD5 1107769ae420cf21bac1f690197b518e.

Deux seuls champs visuels sont modifiés dans src/video/n1-sem2-vdp4-v2-lesson.json. Les cinq autres scènes, les six narrations, les WAV, toutes les durées et la piste AAC entière sont inchangés ; comparaison AAC octet par octet réussie. Aucune génération TTS. Cette révision ciblée ne certifie pas à nouveau la fidélité mot pour mot de tout le contenu historique. Reproduction : scripts/fix-n1-sem2-vdp4-plus-v2.py prepare ; rendu n1-sem2-vdp4-v2 ; verify-storyboard-batch.py ; étape check ; scripts/deliver-n1-sem2-vdp4-v2.py. Les assertions refusent toute différence autre que ces deux signes et protègent les valeurs absolues.

Export outputs/n1-sem2-vdp4-v2/P1_MATHS_N1_SEM2_VDP4_V2.mp4 : 2552 images, 85,077 s, H.264/AAC 1080p30, crête −4,2 dB. TypeScript, décodage intégral, couverture des 19 diapositives et absence de noir inattendu vérifiés. Trente-quatre repères encodés extraits ; paire, valeurs absolues et conclusion inspectées dans le MP4. Même fichier public révisé via API en K24, onglet P1 / Semaine 2, Livrable video / 1AC / Semaine 2 ; puce, MD5 ad22a2bfbaafdf6afd31c3d196a71c13, 5149397 octets, accès anonyme HTTP 206 et dates N24/O24 conservées vérifiés à 2026-11-26T18:15:45.702722+01:00.

Le rapport illustré réconcilie aussi le choix limitée de N3 SEM3 VDP4 V7 déjà livré : 41 points, 27 images originales, 39 traités et deux clarifications restantes (glyphe a et flèche non périodique). Aucun autre MP4 n’est modifié. Compétences Digital Lab synchronisées dans les trois copies locales ; aucun dépôt Git présent dans le projet ou le miroir, aucune publication GitHub.


## Surveillance · Responsable des lignes En cours · 27 novembre 2026

Le contrôle existant toutes les deux heures lit désormais motionDesigner depuis la colonne I Motion designer. Le bilan inclut le responsable et une synthèse des lignes En cours par personne, VM/VDP et références ; une cellule vide est Non renseigné. La condition de notification reste un nouveau storyboard, sans alerte pour une seule réaffectation. Vérification réelle des 25 onglets : trois VM En cours avec responsables renseignés et une VDP en correction avec vidéo liée sans responsable. Quatre tests passent, dont changement de responsable sans fausse nouvelle détection. Automatisation existante mise à jour et configuration relue ; aucune cellule ou vidéo modifiée. Voir references/storyboard-monitoring.md dans la compétence. Compétences synchronisées dans les trois copies locales ; aucune publication GitHub. Les noms et sorties détaillées restent hors compétences.


## Publication GitHub privée et réutilisation · 27 novembre 2026

L’utilisateur autorise la publication des compétences et de l’ensemble des sources du projet pour un autre compte. Dépôt projet créé et premier push vérifié : https://github.com/ezzakiayman/digital-lab-ai-studio, privé, branche codex/portable-studio, premier commit 002cc7f. Compétences Digital Lab et présentation ajoutées au dépôt privé https://github.com/ezzakiayman/codex-skills, main, premier commit 0cda54e ; les autres projets et agents restent conservés. digital-lab-flux est distinct et n’est pas modifié.

La distribution source explicite comprend le studio, les composants, les plans/timelines JSON, les scripts, les procédures, le prototype de code, les deux compétences, les deux illustrations de charte et un WAV silencieux de démonstration. Les médias de production, originaux, révisions privées, autorisations, DPAPI et poids de modèle restent hors GitHub. Sept plans de la copie exportée perdent uniquement les locateurs de dictionnaire privés ; originaux locaux intacts. Contrôle de motifs de secrets avant sélection et contrôle de l’arbre Git avant push. .gitattributes préserve les octets pour les empreintes de la distribution.

Nouveaux points d’entrée : docs/github-reuse.md, scripts/setup-project.ps1, scripts/build-github-snapshot.py, npm run render:demo et doctor --portable. Le studio et le rendu générique démarrent sur une démonstration technique silencieuse native de douze secondes ; propriété historique encore sélectionnable. Les leçons livrées et leurs narrations ne changent pas. Le nouveau compte doit fournir ses propres médias, clés, dictionnaires et autorisations Google ; son automatisation doit être recréée séparément. Les versions privées des dépôts demandent un accès GitHub autorisé.

Installation propre de 267 paquets issue du verrou dans une copie isolée : TypeScript, vingt tests studio, douze tests Google simulés, quatre tests de surveillance et précontrôle portable passent. Build Next passe ; contrôle desktop puis mobile passe après correction du débordement du sélecteur. Les 404 de médias historiques sont attendues et ne certifient pas les voix. Démonstration exportée : 360 images, 12,011 s, H.264/AAC 1080p30, décodage complet et deux états relus, sans API TTS. Test ajouté pour le schéma de la démonstration après détection/correction d’un timingMethod manquant. Le schéma de production n’est pas assoupli.

Limite connue : npm audit signale une vulnérabilité modérée ; Next.js affiche un rappel de sécurité, avec un arrêt ponctuel suivi d’une relance réussie. Verrou et versions conservés, aucun audit fix --force ni mise à niveau autonome, aucun déploiement public. Voir le guide pour la mise à jour recommandée avant exposition publique. La CI distante est distincte des vérifications locales ; le reçu final local conserve ses résultats constatés. Les références de compétence sont synchronisées localement et publiées sur GitHub ; les différences antérieures de la compétence présentation installée restent préservées.


## Accès public demandé · 27 novembre 2026

À la demande explicite de l’utilisateur, le dépôt Digital Lab devient public : https://github.com/ezzakiayman/digital-lab-ai-studio. Il contient déjà les deux compétences dans skill/ et peut être partagé sans invitation. Le dépôt général codex-skills reste privé pour préserver les autres projets. Cette décision remplace uniquement les indications antérieures de visibilité privée du dépôt Digital Lab.

Les deux commits de l’historique alors publié ont été contrôlés : 586 blobs distincts, aucun motif de clé détecté, aucun document ou média de production interdit, aucun locateur de dictionnaire privé dans les plans. Après changement de visibilité via GitHub, lecture anonyme de l’API et de la page du dépôt réussie en HTTP 200. Les autorisations, médias locaux, données privées et l’automatisation du compte d’origine restent exclus. Aucun rendu ou lien Drive n’est modifié.


## 2AC · Semaine 1 · VDP4 · Storyboard révisé de 33 diapositives · 27 novembre 2026

Le fichier lié en F27 contient maintenant 33 diapositives. Le premier MP4 avait été produit à partir de 17 diapositives. La V2 reconstruit les dix séquences à partir du PowerPoint révisé. Le script français provient des 33 bandes vertes. La définition du degré conserve la condition « non nul ». L’objectif utilise la flèche rouge sous « Identifier », puis le soulignement vert seul. L’utilisateur a explicitement demandé de garder les deux occurrences de « Degré » sur la dernière diapositive.

Les lectures Mo–nôme et De–gré ont été recréées avec la voix française principale Gemini Kore, en fr-FR. La deuxième syllabe est verte et le mot réuni est bleu. Le microphone provient de l’illustration fixe de la mise en page. Les 39 passages de narration ou de prononciation ont été contrôlés dans l’AAC final. Les dix pistes correspondent à leurs WAV sans décalage mesuré. La comparaison indépendante des 33 états s’appuie sur 157 images du MP4. Les pauses naturelles des prises ont été conservées.

V2 livrée à 16 h 50, heure de Casablanca, sur le fichier public déjà lié en K27, « P1 / Semaine 1 ». La puce, les dates de première livraison, le dossier « Livrable video / 2AC / Semaine 1 », l’empreinte et la lecture anonyme du MP4 ont été vérifiés par API. Export de 4 250 images, 141,675 s, H.264/AAC 1920 × 1080 à 30 images/s. Décodage complet, crête −4,2 dB, MD5 318312d9645cef3f3d6a992a930b5fa7. Les 21 tests du studio et la vérification TypeScript passent.

La section V2 de la référence n2-sem1-vdp3-vdp4.md donne les commandes de reproduction. Le reçu de livraison et les contrôles détaillés se trouvent dans outputs/n2-sem1-vdp4-v2/.


## Source After Effects éditable · VDP4 de 2AC, semaine 1 · 27 novembre 2026

La remise complémentaire de la V2 est un ZIP autonome contenant le projet binaire After Effects 22.6, les dix WAV de production, les trois illustrations, le MP4 de comparaison, un guide français et le constructeur JSX avec ses données. Le monteur ouvre le .aep après extraction, puis choisit un repère dans la composition principale et ouvre la séquence à modifier. Les 177 calques de texte, les 68 calques de forme et les 4 instances d’illustration reprennent le minutage de la vidéo sur 4 250 images. Les deux occurrences de « Degré » à la diapositive 33 sont présentes. Le MP4 de comparaison est un guide désactivé et muet.

La capture de la géométrie a permis de corriger un écart de ligne de base dans l’explication de l’objectif. Le binaire final a été rouvert avec un lecteur de projet après extraction dans un autre dossier. Les 33 repères, les 10 WAV, les polices et tailles des textes, les tracés, les animations et les masques ont été contrôlés. Les 14 références de médias se résolvent après déplacement. La reconstitution des calques a été comparée à 159 images du MP4 validé. After Effects n’est pas installé sur le poste de production. La lecture et le rendu dans l’application Adobe restent à vérifier sur le poste de montage.

Archive locale outputs/n2-sem1-vdp4-v2/after-effects/P1_MATHS_N2_SEM1_VDP4_V2_After_Effects.zip, 18 fichiers, 10 218 394 octets. SHA-256 du ZIP bbfd803e9a8a3785d60ca965d9cf76e63067fe857391ca5fb79043548dc180fa. Le guide docs/after-effects.md décrit la reconstruction et les limites du convertisseur. Cette demande porte sur la remise locale du projet source de cette V2. La puce K27 continue de servir la vidéo livrée.

## Reprise sur un autre poste · 27 novembre 2026

Une différence de résultat est signalée, sans projet, révision ni comparaison d’exports du poste destinataire. Le clone public contrôlé contient les deux compétences, le verrou et le script de démonstration silencieuse. Les fichiers SKILL.md et github-reuse.md avaient les mêmes empreintes dans ce clone, la compétence installée, la copie projet et le miroir local de codex-skills. La consigne de reprise précise désormais l’ouverture de la racine projet, le choix de la révision et la vérification des entrées, des polices et des versions. La cause de l’écart particulier reste à confirmer avec les deux exports et le commit utilisé sur chaque poste.

## Passation du workflow à un collaborateur · 27 novembre 2026

Le kit privé de passation prend pour témoin 1AC semaine 3 VDP1 V5. Il réunit les sources du studio, les deux compétences, la timeline, les sept WAV et le MP4 déjà livré. Le guide français donne le premier rendu et le prompt pour une nouvelle leçon. La procédure compare le format, la piste décodée et quatre images du MP4. Le ZIP est destiné à un transfert privé par le propriétaire. Le poste du destinataire reste à vérifier.

## Génération After Effects intégrée au workflow · 27 novembre 2026

Chaque nouvelle vidéo VM ou VDP et chaque révision livrée comprend désormais une étape de génération du projet source modifiable après vérification du MP4. La remise privée inclut le .aep de la même version, ses médias, ses repères et un guide d’ouverture. L’archive est contrôlée après extraction. La règle est enregistrée dans AGENTS.md, le guide de production et la compétence Digital Lab.

La VDP4 V2 de 2AC, semaine 1, reste le cas testé. Un ZIP de contrôle a été recréé à partir du dossier de remise. Le contrôle après extraction retrouve les 10 séquences, les 33 repères et les 10 WAV identiques. Vérifier les composants de chaque nouvelle leçon et adapter les scripts de capture et de collecte. La lecture dans Adobe reste à contrôler sur un poste de montage.

## Reprise Codex Cloud préparée · 30 novembre 2026

Le dépôt public et sa branche codex/portable-studio ont été vérifiés à la révision 5b99bf0. Le guide docs/codex-cloud.md fournit le prompt de reprise et les contrôles initiaux. Codex Desktop liste un environnement par défaut sans dépôt associé. La commande Cloud disponible sur le poste a répondu qu’aucun environnement n’était disponible dans son espace de travail, et le navigateur a demandé une connexion. Le lancement de la nouvelle tâche Cloud reste à effectuer dans un client connecté. Aucun contrôle de rendu n’a encore été exécuté dans le Cloud.

## Reprise Codex Cloud vérifiée · 30 novembre 2026

Branche codex/portable-studio, HEAD et branche distante vérifiés au commit 7d225cb9c5ff871aedf72bc43dfa85e0c48f575f. Clone conservé dans /workspace/digital-lab-ai-studio. Debian 13 x86-64, Node 24.22.3, npm 11.19.1 et FFmpeg 7.1.5. npm ci a installé 271 paquets avec un avertissement sur le script postinstall esbuild. Les 21 tests, TypeScript et le diagnostic portable passent.

Le premier rendu a échoué à la connexion directe au serveur de téléchargement du navigateur Remotion. La relance de npm run render:demo avec NODE_USE_ENV_PROXY=1 et des dossiers XDG inscriptibles sous /tmp a réussi. outputs/demo/lesson-1.mp4 contient 360 images H.264 1920 × 1080 à 30 i/s avec AAC stéréo 48 kHz à silence PCM exact et dure 12,011 s. Décodage intégral et inspection des images 0, 165 et 270 réussis. SHA-256 576311e04613cd5f270240e617ddb058344de56de2347ba6eb75caa346b364e1.

Une reprise de production requiert le storyboard et les médias privés de la version, les polices approuvées et une comparaison de la leçon témoin. Le diagnostic ne détecte aucun secret Gemini ou ElevenLabs. Configurer le fournisseur approuvé si une nouvelle prise est nécessaire. Accès Google et surveillance séparés. Le contrôle d’ouverture du .aep se fait sur le poste Adobe. Seule la démonstration technique a été rendue.
