# MCP production workflows added in v1.1

## intelligent-audio-review

Inputs: completed clip ID, requested criteria, approved lyrics/direction and source if comparing. Read audio-retrieve, ask audio-listen targeted questions about audible phrasing, mix, arrangement, diction and boundaries; get audio-listen-wait. Request structured output when useful. Distinguish the service's judgment from direct audition. Ask the user to audition when exact pronunciation or subtle joins cannot be established. No credits documented for these reads; stop rather than silently iterating.

## musical-timing-analysis

Inputs: completed clip and desired deliverable. Use audio-analysis for measured beats/downbeats, tempo, key, sections and labels; poll processing, stop on complete/unavailable. Use audio-lyrics-alignment for word spans, inspect success flags; do not invent missing timestamps. Preserve clip ID, units (seconds), confidence/availability and actual duration. Use this for edit location, captions or beat-synced video; keep the original lyrics and audio unchanged.

## sung-lyrics-repair

Inputs: parent clip ID and exact title, current and corrected words, occurrence/time and protected music. Retrieve original; use one reference_audio_ids entry with audio-create in Simple mode and precise description identifying only the change. Omit incompatible settings and preserve the original; more than five distinct places may re-sing the entire song. The contract identifies this route as Replace Section, not a guarantee of a separate Edit Lyrics product endpoint. Wait for finished candidates; compare new phrase and surrounding music with audio-listen/alignment and user audition where needed. Reject collateral changes, record lineage and stop at authorized budget. Never use audio-edit for sung-audio repair.

## music-video-production

Inputs: chosen complete song, intended look, cast/sets, whether any performer sings on screen, aspect and budget. Ask only missing creative decisions; use audio-analysis and audio-lyrics-alignment to map sections, beats and sung words. Query visuals-models at runtime for actual task support, aspect, duration, resolutions, reference caps, sound/lip-sync compatibility and pricing. Make a shot list (plan at most 40 even though sequence-create accepts up to 200); use sequence-create with style and named characters/sets, 1–3 images per reference entry. Use authorized image assets/characters or uploads, quote keyframes and clips with dry_run; batch up to 8 shots, inspect actual frames with visuals-show before approving clips, keep continuity via first/last frames or permitted adjacent-shot references. Do not promise lip sync; disable where no sung words in the segment or preceding four seconds as documented. Check actual catalog for lip-sync capability. Poll visuals-wait and reconcile partial/rate-limited results. Use sequence-get/update for take swaps, trim/split/move/add operations and recheck beat sync; export a free animatic before costly video when useful. Sequence-export or video-assemble renders MP4, then visuals-wait and visuals-download; a music-video download may require unlocking the song with explicit download-credit approval. Keep separate Visuals and music budgets and return real Suno links. No publication implied.
