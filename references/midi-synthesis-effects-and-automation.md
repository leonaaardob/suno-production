# MIDI, synthesis, effects and automation

> The original 2026-10-08 application knowledge below is retained. For official MCP execution, use the newer [contract and surface-specific limits](mcp/README.md) and [execution overlay](mcp/execution.md). The MCP does not expose every UI feature; its live signature and grants govern actual calls.

## MIDI as editable musical intent

Studio supports MIDI tracks, piano-roll note editing, drawing/moving/resizing notes, quantization and velocities. Musical typing, external controllers, chord tools and an arpeggiator allow note entry without uploading a finished recording. MIDI Learn connects supported hardware controls to parameters. [studio-midi](source-register.md#studio-midi)

Audio can be transcribed into MIDI, and MIDI can condition generated audio. Transcription is an interpretation of the audio, not proof that the source contained those exact notes. Verify octave, note onset, duration, extra notes, missing notes and chord voicing. Polyphonic material needs particular care. [studio-overview](source-register.md#studio-overview)

Proposed note workflow: compose a small phrase, inspect the pitch and rhythm, create a simple instrument playback, and only then generate a stylistic audio interpretation. This separates errors in the composition from errors in sound realization. Retain the MIDI even when the rendered instrument is accepted.

## Piano-roll decisions

For melody, preserve phrase contour, anchor notes, repeated motifs and rests. For bass, inspect overlap with the kick and chord roots. For chords, inspect voicing and register rather than relying only on chord names. For rhythm, distinguish deliberate swing from inaccurate quantization.

Quantize only the notes that need it. A fully quantized performance can be appropriate for one request and inappropriate for another. Move the minimum required notes, then audition with the complete arrangement. A visually tidy piano roll can still sound lifeless.

## Keyboard, controllers and permissions

The documented playable keyboard has octave and velocity controls, and external MIDI depends on browser/device support. MIDI Learn can bind hardware knobs; controller messages can also operate transport. Exact mapping should come from the current MIDI guide or the visible mapping UI, not from a guessed controller preset. [studio-midi](source-register.md#studio-midi)

Proposed diagnosis when a controller fails: determine whether the browser sees the device, whether permission was granted, whether the correct track/input is selected, whether an instrument is loaded, and whether the track is audible. MIDI has no sound on its own. Do not solve an instrument-routing failure by rewriting a generation prompt.

## Wavetable synthesis

The built-in Wavetable instrument includes two main oscillators, wavetable scanning/warping, unison/spread, a sub oscillator, a multimode filter, envelopes, LFOs and a modulation matrix. The guide describes mono/poly/legato behavior, glide/tuning, presets, uploaded waveforms and capturing a waveform from timeline material. Chat can assist with patch creation. [studio-wavetable](source-register.md#studio-wavetable)

A proposed sound-design method is to define the audible target before selecting controls. For a pluck, begin with a short amplitude envelope and a filtered bright source. For a pad, use slower motion and a longer envelope. For a bass, establish pitch stability and low-frequency weight before adding width. These are general synthesis strategies, not fixed Suno presets.

Work in stages: source waveform, amplitude shape, filter shape, pitch/glide, modulation, stereo behavior and final level. Change one stage at a time when diagnosing. A complex modulation matrix can create a compelling texture while making repeated notes inconsistent; decide whether that variability is intentional.

## Effects and custom plugins

Studio provides native EQ, compression, reverb, convolution, delay, distortion and gate effects. Order, bypass, presets and parameter changes are part of the workflow. Chat can construct a native custom effect from a description and save it for reuse; this is not installation of a third-party VST/AU. The documented free-at-launch plugin creation should not be hard-coded as a permanent tariff. [studio-effects](source-register.md#studio-effects)

Proposed custom-plugin brief: describe the audio behavior, exposed controls, safe ranges, wet/dry control, bypass behavior and intended input. Request moderate defaults. Audition first on a duplicate or low-level test clip. A generated plugin that loads successfully has not thereby passed audio-quality, stability or level-safety checks.

Example: “Build a subtle tape-color effect with separate saturation, slow wow, faster flutter, high-frequency roll-off, wet/dry and output trim. Start with restrained settings. Keep the bypass loudness close to the processed level.” Treat every requested characteristic as something to verify.

## EQ as a production decision

Suno's EQ guide recommends listening rather than optimizing the shape of a curve, considering subtractive changes before adding energy, and treating early-chain EQ as a useful starting point rather than an absolute rule. Its example frequencies are examples, not a preset for every singer. [eq-guide](source-register.md#eq-guide)

Proposed sequence: identify the audible problem in context; locate the competing role; make a modest change; level-match the comparison; and stop when the problem is solved. A broad request for “clarity” might require less low-mid competition in another instrument, not more treble on the lead. Do not remove useful fundamentals just because a generic chart recommends a high-pass setting.

## Compression and sidechain

The compressor guide explains threshold, ratio, attack, release and makeup gain, and notes sidechain use. Compression can improve consistency while excessive processing can destroy useful dynamics. [compression-guide](source-register.md#compression-guide)

Proposed setup: begin with a clear purpose—contain peaks, stabilize a vocal, add rhythmic pumping or create sustain. Listen to attack/release against the musical rhythm. Match output level when comparing bypass. Do not infer improvement from loudness alone. For sidechain work, identify the detector source explicitly and verify it actually drives the intended processor.

## Automation

Automation can vary track volume/pan and supported effect parameters over time. The guide describes editable points and curves, parameter automation from a control's context menu, and the fact that automated controls follow their lanes. Automation is included in the relevant exports. [studio-automation](source-register.md#studio-automation)

Proposed uses: lift the end of a quiet phrase, reduce delay during dense words, widen only the final chorus, open a filter into a transition, or reduce a competing pad under narration. Begin with a few meaningful points. Check the segment before and after the edit for accidental jumps. A stationary knob may be following automation rather than malfunctioning.

## Working with baked effects

Remove FX / Get Dry generates an alternative intended to reduce effects already embedded in audio. It is useful before applying a new spatial treatment, but the result must be auditioned and selected like any other candidate. [studio-dry](source-register.md#studio-dry)

Do not call it a perfect inverse. Compare consonants, breath, note tails, cymbals and instrument tone. If a dry result loses the performance's character, keep the original or make a smaller intervention. A noisy source and a reverberant source are not the same restoration problem.
