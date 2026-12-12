# Suno MCP reference

Snapshot: 2026-12-12. The authenticated connector exposed 61 tools. The complete host-visible descriptions and typed signatures, including nested inputs, defaults, bounds, enumerations, documented outputs and error semantics, are preserved in the JSON files indexed by [manifest](../../assets/mcp/manifest.json). Names are normalized to hyphenated operation identifiers; resolve the actual host-specific name through tool discovery. The raw wire-level JSON Schema and undocumented outputs are not asserted. A Promise<unknown> or Promise<object> is an unspecified output schema, not a guarantee of fields. Where narrative mentions a setting absent from the input signature (for example Visuals takes), do not send it. Live schema takes precedence over snapshot; account entitlement and actual results take precedence over assumptions.

- [Audio generation and uploads](../../assets/mcp/audio-production-1.json)
- [Audio inspection and operations](../../assets/mcp/audio-inspection-1.json)
- [Account, speech, sounds, voices, MIDI and custom models](../../assets/mcp/account-and-other-1.json)
- [Library, albums, playlists and workspaces](../../assets/mcp/library-1.json)
- [Visuals tools, part 1](../../assets/mcp/visuals-1.json) and [part 2](../../assets/mcp/visuals-2.json)
- [Sequence tools](../../assets/mcp/sequence-1.json)
- [Observed Visuals model catalog](../../assets/mcp/visuals-model-catalog.json)
- [Workflow routes](../../assets/mcp/workflow-routes.json) and [capability routes](../../assets/mcp/capability-routes.json)
- [Execution rules](execution.md), [new workflows](workflows.md), [configuration](configuration.md)

Use the local read-only helper to load exactly one tool or workflow rather than loading every large contract. No client, authentication or connector is bundled. This snapshot does not certify actual operation success or music quality.

## Standalone account and library actions

For an explicit account identity request, use account-me; account-usage returns
plan/grants/balances rather than personal identity. For an explicit like,
dislike or clearing either, use audio-like (dislike=true where requested)
or audio-unlike; never interpret selection of a favorite candidate as permission
to mutate the user's likes. To find a previously created video project use
sequence-list, then sequence-get; to find existing images/clips use
visuals-library with appropriate filters. These actions are available independently
of the 51 original music-production workflows. Read the exact tool contracts first.
