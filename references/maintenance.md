# Maintenance and evidence updates

## Refresh only the affected knowledge

Read current primary documentation for the claim that affects the decision. Use
the retained source IDs and URLs rather than a new broad search by default. Check
model releases, limits, prices, identity enrollment and release rights before
relying on them for an actual current action. This is a just-in-time requirement,
not a requirement to browse before every lyric draft.

Compare subject, update date, surface, plan and jurisdiction where relevant.
A newer general page does not automatically override a specific older source.
Retain conflicts and their resolution conditions. Account observations prove only
the observed account/surface/date, not a universal entitlement.

## Controlled update procedure

1. Preserve the original claim and the production records it informed.
2. Add the new source metadata and a dated change entry. Never mark an unread video
   as reviewed or promote a source-discovery record into full-content evidence.
3. Update the affected claim, capability limits, route and conflict record together.
4. Update expected behavior cases when the product rule has genuinely changed.
5. Run the package validator and regression tests. Rebuild checksums for a release.
6. Evaluate the affected LLM behavior separately. Run product experiments only with
   explicit authorized account access, rights and spending.

Do not replace an old fact with a locally pleasing result. Keep an observation's
model, input conditions, selection method, sample count and limitations. An
experiment can support a local practice without becoming a Suno guarantee.

## Release versioning

Use semantic versions for this skill, separate from the Suno model version.
Increment patch for corrections and packaging fixes, minor for compatible new
routes or capabilities, major for breaking session/tool contracts. Update the
frontmatter metadata, changelog, package metadata and validation report together.
A newer package version does not itself mean the knowledge has been reverified.

## Source-corpus provenance

The supplied corpus is a research snapshot dated 2026-10-08. The knowledge modules,
102 source records, 161 capability records, 62 atomic claims, 51 workflows, 32
prompt templates, 72 behavior cases and 18 experiment designs are retained.
Local links were normalized; workflow Markdown was split by family; feature
`knowledge_file` paths were relocated. No paid content mirror, unseen transcript,
model weights or external skill implementation was copied into this package.

The original corpus implementation brief was used as a design requirement, not
shipped as executable instructions. Its unrun results remain unrun. Original corpus
archive hash and package transformations are recorded in quality/provenance.json.

## MCP contract maintenance

The MCP snapshot is a separate, dated overlay. On a contract change, rediscover
every actual tool, capture complete host descriptions and signatures (including
nested parameters, defaults, bounds, enums and documented outputs), normalize
names consistently, and export as a JSON array of name/contract records.
Use python3 scripts/mcp_reference.py diff NEW_SNAPSHOT.json to report missing,
new or changed tools. This compares complete contract text, not just names.
Refresh Visuals catalog separately; query live grants and pricing at execution.
Review changed routes, conflicts and tests before updating the snapshot and its
manifest. Do not regenerate a fingerprint to hide a semantic change. Never log
tokens, upload credentials or account/library data in the reusable skill.
The helper performs offline comparison only; the host must supply current schemas.
