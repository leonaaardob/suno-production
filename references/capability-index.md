# Capability routing index

All 161 source-corpus capability IDs are retained. A route is a documented or proposed decision path, not an authenticated account test. Use `python3 scripts/lookup.py get feature CAPABILITY_ID` for the complete evidence, limitations and routing record.

## creation

| Capability ID | Operation | Workflow or inspection route |
|---|---|---|
| `model-core` | v6 controlled generation | complete-song |
| `model-wild` | v6-wild exploration | complete-song |
| `model-mini` | v6-mini generation | rapid-sketch |
| `model-selection` | Choose and retain a model | complete-song, rapid-sketch |
| `older-song-iteration` | Continue an older-model song | v6-migration |
| `simple-mode` | Natural-language task routing | rapid-sketch |
| `custom-fields` | Separate style and lyrics fields | complete-song |
| `instrumental-generation` | Create without a lead vocal | instrumental-track |
| `generation-duration` | Generate up to eight minutes | strict-short-song |

## lyrics

| Capability ID | Operation | Workflow or inspection route |
|---|---|---|
| `user-lyrics` | Supply original lyrics | complete-song |
| `lyric-co-writing` | Co-write and revise lyrics | complete-song |
| `lyric-writing-style` | Reuse a saved writing style | complete-song |
| `lyric-variants` | Explore rhyme and lyric alternatives | complete-song |

## references

| Capability ID | Operation | Workflow or inspection route |
|---|---|---|
| `multimodal-text` | Use written intent as a reference | reference-analysis, demo-development |
| `multimodal-audio` | Use uploaded audio | reference-analysis, demo-development |
| `multimodal-image` | Create from an image | reference-analysis |
| `multimodal-video` | Create from a video | cinematic-cue |
| `multisong-reference` | Combine multiple song references | multi-source-mashup |
| `playlist-reference` | Use a playlist as inspiration | playlist-inspiration |

## controls

| Capability ID | Operation | Workflow or inspection route |
|---|---|---|
| `variety-control` | Allow or prevent style rewriting | complete-song |
| `weirdness-control` | Adjust exploratory behavior | complete-song |
| `style-influence` | Adjust style adherence | complete-song |
| `audio-influence` | Adjust audio-reference influence | complete-song |
| `max-mode` | Use extra compute for consistency | complete-song |
| `duration-target` | Request a target duration | strict-short-song |
| `exclude-field` | Exclude unwanted elements | complete-song |
| `vocal-gender` | Request a vocal-gender direction | complete-song |
| `remaster-variation` | Choose remaster variation | remaster-candidate |

## editing

| Capability ID | Operation | Workflow or inspection route |
|---|---|---|
| `word-level-edit` | Change one word or lyric line | one-word-repair |
| `section-language-edit` | Change a section in plain language | section-rewrite |
| `replace-section` | Replace a selected section | section-rewrite |
| `extend-song` | Continue from a chosen point | new-ending |
| `assemble-whole-song` | Use Get Whole Song | new-ending |
| `crop-song` | Trim an unwanted region | radio-edit |
| `editor-fades` | Apply song-editor fades | radio-edit, new-ending |
| `editor-add-section` | Add an arrangement section | section-rewrite |
| `editor-reorder` | Reorder arrangement sections | radio-edit |
| `cover-song` | Reinterpret a song with a cover | style-cover |
| `reuse-prompt` | Reuse inputs for a new generation | complete-song |
| `remaster-song` | Generate a revised rendering | remaster-candidate |
| `add-vocals` | Add a vocal to an instrumental | add-vocal |
| `add-instrumental` | Add instrumentation to existing material | add-backing |
| `mashup` | Combine roles from several sources | multi-source-mashup |
| `sample-isolate-build` | Isolate a passage and build around it | demo-development |
| `remix-speed` | Adjust speed in a remix workflow | timing-repair |

## identity

| Capability ID | Operation | Workflow or inspection route |
|---|---|---|
| `inspire-playlist` | Inspire from a coherent playlist | playlist-inspiration |
| `persona-create` | Capture a song's reusable identity | persona-continuity |
| `persona-use` | Create with a saved Persona | persona-continuity |
| `voice-create` | Create a verified own-voice profile | own-voice-setup |
| `voice-verification` | Verify an own-voice recording | own-voice-setup |
| `voice-conditioning` | Create with an own-voice profile | own-voice-setup |
| `custom-model-create` | Build a private Custom Model | custom-model-curation |
| `custom-model-migration` | Use automatically upgraded Custom Models | v6-migration |
| `my-taste` | Apply account personalization | album-identity |

## sounds

| Capability ID | Operation | Workflow or inspection route |
|---|---|---|
| `sounds-one-shot` | Generate an individual sound event | one-shot |
| `sounds-loop` | Generate a musical or sound loop | seamless-loop |
| `sounds-tempo-key` | Request loop BPM and key | seamless-loop |

## speech

| Capability ID | Operation | Workflow or inspection route |
|---|---|---|
| `speech-generate` | Generate spoken performance | speech-script; explicit verification gap |
| `speech-direction` | Direct spoken tone and delivery | speech-script; explicit verification gap |
| `speech-delivery` | Prepare spoken output for a project | speech-script, final-delivery; explicit verification gap |

## studio

| Capability ID | Operation | Workflow or inspection route |
|---|---|---|
| `studio-project` | Build a multitrack project | replace-instrument, complete-song |
| `studio-chat` | Direct Studio with contextual Chat | replace-instrument |
| `studio-chat-history` | Use project-scoped Chat history | replace-instrument |
| `studio-chat-arrangement` | Request arrangement changes | section-rewrite, section-automation |
| `studio-chat-generate` | Generate musical parts with Chat | replace-instrument |
| `studio-takes` | Audition alternative takes | replace-instrument |
| `studio-take-feedback` | Provide take-specific feedback | replace-instrument |
| `studio-commit-take` | Commit a selected take | replace-instrument |
| `studio-library` | Search and place library material | demo-development |
| `studio-audio-import` | Import audio to the timeline | demo-development |
| `studio-record-audio` | Record a microphone or instrument | demo-development |
| `studio-record-preroll` | Use a count-in before recording | demo-development |
| `studio-latency` | Calibrate recording latency | timing-repair |
| `studio-tempo-meter` | Set session tempo and time signature | timing-repair |
| `studio-clip-loop` | Loop a clip | seamless-loop |
| `studio-clip-reverse` | Reverse a clip | replace-instrument |
| `studio-clip-warp` | Stretch or warp audio | timing-repair |
| `studio-clip-quantize` | Quantize clip timing | timing-repair |
| `studio-clip-pitch` | Change audio pitch | replace-instrument |
| `studio-clip-formant` | Change vocal or tonal formants | vocal-mix |
| `studio-clip-speed` | Change clip playback speed | timing-repair |
| `studio-clip-gain` | Set clip level | vocal-mix |
| `studio-clip-split` | Split at the playhead | section-rewrite |
| `studio-lineage` | Inspect clip source metadata | replace-instrument |
| `studio-dry` | Generate a drier take | vocal-mix |

## midi

| Capability ID | Operation | Workflow or inspection route |
|---|---|---|
| `midi-import` | Import MIDI | audio-to-midi, midi-to-audio |
| `midi-record` | Record a MIDI performance | audio-to-midi, midi-to-audio |
| `midi-piano-roll` | Edit notes and lengths | audio-to-midi, midi-to-audio |
| `midi-velocity` | Edit note velocities | audio-to-midi, midi-to-audio |
| `midi-quantize` | Quantize MIDI notes | audio-to-midi, midi-to-audio |
| `midi-chords` | Use chord editing tools | audio-to-midi, midi-to-audio |
| `midi-arpeggiator` | Create arpeggiated note motion | audio-to-midi, midi-to-audio |
| `midi-computer-keyboard` | Play using the typing keyboard | audio-to-midi, midi-to-audio |
| `midi-controller` | Use a connected MIDI controller | audio-to-midi, midi-to-audio |
| `midi-learn` | Map controller inputs | audio-to-midi, midi-to-audio |
| `audio-to-midi` | Convert audio into editable notes | audio-to-midi |
| `midi-to-audio` | Condition new audio on a MIDI clip | midi-to-audio |
| `midi-export` | Export MIDI | final-delivery |

## synthesis

| Capability ID | Operation | Workflow or inspection route |
|---|---|---|
| `synth-wavetable` | Design a wavetable instrument | wavetable-patch |
| `synth-oscillators` | Balance oscillators and sub oscillator | wavetable-patch |
| `synth-unison` | Use unison, spread and wavetable motion | wavetable-patch |
| `synth-filter` | Shape the synthesizer with filtering | wavetable-patch |
| `synth-modulation` | Route envelopes and LFOs | wavetable-patch |
| `synth-playing-mode` | Choose mono, poly, legato and glide | wavetable-patch |
| `synth-own-wave` | Use an uploaded or captured waveform | wavetable-patch |

## effects

| Capability ID | Operation | Workflow or inspection route |
|---|---|---|
| `fx-chain` | Build and reorder a native effect chain | vocal-mix |
| `fx-eq` | Shape tone with equalization | vocal-mix |
| `fx-compressor` | Control dynamics with compression | vocal-mix |
| `fx-sidechain` | Duck one signal from another | sidechain-groove |
| `fx-reverb` | Add algorithmic reverb | vocal-mix |
| `fx-convolution` | Use convolution and impulse responses | vocal-mix |
| `fx-delay` | Add delay | vocal-mix |
| `fx-distortion` | Add distortion or saturation | vocal-mix |
| `fx-gate` | Gate a signal | vocal-mix |
| `fx-presets-bypass` | Compare presets and bypass states | vocal-mix |
| `fx-custom-plugin` | Design a native plugin through Chat | custom-effect |

## automation

| Capability ID | Operation | Workflow or inspection route |
|---|---|---|
| `automation-lanes` | Draw parameter automation | section-automation |
| `automation-curves` | Shape automation curves | section-automation |
| `automation-volume-pan` | Automate level and panorama | section-automation |
| `automation-effects` | Automate effect parameters | section-automation |
| `automation-knob-lock` | Resolve an automation-controlled knob | section-automation |

## stems

| Capability ID | Operation | Workflow or inspection route |
|---|---|---|
| `stems-auto` | Automatically separate a mix | targeted-stem |
| `stems-target` | Split a target source from a mix | targeted-stem |
| `stems-advanced` | Use advanced instrument separation | targeted-stem |
| `stems-external-audio` | Separate an authorized external recording | targeted-stem |

## export

| Capability ID | Operation | Workflow or inspection route |
|---|---|---|
| `export-song-mp3` | Download an MP3 song | final-delivery |
| `export-song-wav` | Download a WAV song | final-delivery |
| `export-song-video` | Download the available song video | final-delivery |
| `export-song-stems` | Download available song stems | final-delivery |
| `export-studio-full` | Export a full Studio mix | final-delivery |
| `export-studio-range` | Export a selected timeline range | final-delivery |
| `export-studio-multitrack` | Export synchronized multitracks | final-delivery |
| `export-studio-stem` | Export an individual Studio track | final-delivery |
| `export-redownload` | Download the same song again | final-delivery |

## library

| Capability ID | Operation | Workflow or inspection route |
|---|---|---|
| `library-search` | Find and filter saved material | album-release |
| `workspaces` | Organize creation workspaces | album-release |
| `playlists` | Collect and sequence songs | album-release |
| `playlist-to-album` | Convert an eligible playlist into an album | album-release |
| `song-trash` | Move a song to Trash | album-release; explicit verification gap |
| `song-restore` | Restore a trashed song | album-release; explicit verification gap |
| `song-permanent-delete` | Permanently delete a song | album-release; explicit verification gap |

## publication

| Capability ID | Operation | Workflow or inspection route |
|---|---|---|
| `album-create` | Create an album draft | album-release |
| `album-sequence` | Add and reorder album tracks | album-release |
| `album-publish` | Publish an album | album-release |
| `album-edit` | Edit album presentation | album-release |
| `song-link-share` | Share a song by link | album-release |
| `song-publication` | Make a song public | album-release |
| `remix-permission` | Manage whether others can remix | album-release; explicit verification gap |
| `hooks-post` | Post a Hook with song and video | hook-presentation |
| `cover-art-edit` | Revise cover artwork | album-release; explicit verification gap |

## mobile

| Capability ID | Operation | Workflow or inspection route |
|---|---|---|
| `mobile-create` | Use creation on a mobile device | complete-song, final-delivery |
| `mobile-library` | Browse the mobile library | album-release |
| `mobile-offline` | Listen to offline playlists | final-delivery |

## account

| Capability ID | Operation | Workflow or inspection route |
|---|---|---|
| `mobile-subscription` | Manage store-billed subscriptions | Current-account inspection; explicit verification gap |
| `credits-generation` | Track generation credits | Current-account inspection; explicit verification gap |
| `credits-downloads` | Track song-download allowance | Current-account inspection; explicit verification gap |
| `credits-topup` | Use purchased top-up credits | Current-account inspection; explicit verification gap |

## rights

| Capability ID | Operation | Workflow or inspection route |
|---|---|---|
| `commercial-own-output` | Assess commercial eligibility of own work | final-delivery |
| `commercial-other-remix` | Check another creator's remix | final-delivery |
| `input-rights` | Review uploaded asset permissions | final-delivery |
| `voice-rights` | Review own-voice eligibility | own-voice-setup |
