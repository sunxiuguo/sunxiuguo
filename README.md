![Lubai — practical tools, inspectable results. CI diagnostics, creative pipelines, and reproducible upstream fixes.](assets/profile-header.svg)

# Hi, I'm Lubai

I build inspectable tools for software and creative workflows, and contribute reproducible fixes upstream. My projects catch subtle regressions, preserve authored assets, and make repetitive handoffs easier to verify.

[Developer tools](#choose-a-tool) · [Genealogy plugin](#genealogy-census-workflow) · [Creative production](#creative-production) · [Document & CAD proofing](#document--cad-proofing) · [Upstream contributions](#selected-upstream-contributions) · [Report a problem](#working-with-these-projects)

## Genealogy census workflow

**[Census Ledger](https://github.com/sunxiuguo/gramps-census-ledger)** — Review English census transcriptions and create private new-person records in Gramps Web using an existing matching Source and Place.

[Available through the official Gramps Web plugin mirror](https://plugins.grampsweb.org/index.json) · [Version 0.3.1](https://github.com/sunxiuguo/gramps-census-ledger/releases/tag/v0.3.1) · [Catalog inclusion reviewed and merged by the maintainer](https://github.com/DavidMStraub/gramps-web-plugins/pull/7).

<a href="https://github.com/sunxiuguo/gramps-census-ledger/releases/tag/v0.3.1"><img src="https://raw.githubusercontent.com/sunxiuguo/gramps-census-ledger/da003ed03df0756a1209582c69db72dd2ef142ca/docs/committed-desktop.png" alt="Actual synthetic Gramps Web census transcription workflow, showing confirmed private records after commit." width="590" /></a>

*Experimental plugin, independently developed. The official mirror serves the same module hash verified in the local synthetic test. Use a disposable tree; existing-person linking and production genealogy are not certified. Catalog inclusion is not external installation or adoption.*

## Choose a tool

### 01 / Test-report integrity

**[junit-collision-check](https://github.com/sunxiuguo/junit-collision-check)** — Find duplicate JUnit test identities across shards and retries, including conflicting outcomes a report consumer could hide.

For teams combining XML reports in CI. Python 3.12+ with Expat 2.6.0+.

[Listed in awesome-testing under Test Report Diagnostics](https://github.com/TheJambo/awesome-testing/blob/1dd0a3270b7465af010207692c0a8ea63866c2fe/README.md#test-report-diagnostics).

[Reproducible upstream HTTP Release Gate integration example](https://github.com/ppsudipta/HTTP-Release-Gate/blob/bc3f96adf73774ebea31903caab613e6c4043078/examples/junit-identity-check/README.md) — merged into the maintained project on January 1, 2027; demonstrates a synthetic duplicate-versus-distinct identity check alongside the gate's real loopback HTTP outcomes. This is an accepted example, not evidence of production adoption.

[Broken/control demo](https://github.com/sunxiuguo/junit-collision-check#try-the-failure-in-30-seconds) · [pytest CI integration](https://github.com/sunxiuguo/junit-collision-check/tree/master/examples/pytest-ci) · [Jest/JUnit example](https://github.com/sunxiuguo/junit-collision-check/tree/cc8c82161f55c369d18d3fe408cc287c72b574bf/examples/jest-junit) · [Input/output contract](https://github.com/sunxiuguo/junit-collision-check/blob/master/docs/contract.md)

*A collision-free result is not a passing test run. Keep the test runner's failure gate.*

### 02 / Approval-history integrity

**[approval-history-kit](https://github.com/sunxiuguo/approval-history-kit)** — Check saved AI SDK approval histories and compare approval metadata before and after a declared lossless save/reload.

For application developers testing persistence. TypeScript library and CLI; Node.js 22/24; adapter pinned to ai@7.0.127 JSON ModelMessage.

[Save/reload regression demo](https://github.com/sunxiuguo/approval-history-kit/blob/master/examples/save-reload-regression.md) · [Choose a checkpoint](https://github.com/sunxiuguo/approval-history-kit#choose-the-checkpoint-you-actually-saved) · [Release archive](https://github.com/sunxiuguo/approval-history-kit/releases/tag/v0.1.0)

*History integrity is not authorization, provider acceptance, or validation of arbitrary conversation formats.*

### 03 / Observed concurrency

**[fanout-check](https://github.com/sunxiuguo/fanout-check)** — Check whether explicitly grouped tool or subagent calls overlap, using same-clock recorded intervals and a timing contract.

For developers adding regression checks to async workflows. Python 3.10+.

[Blocking/cooperative demo](https://github.com/sunxiuguo/fanout-check#try-it-in-a-checkout) · [Agents SDK component example](https://github.com/sunxiuguo/fanout-check/tree/master/examples/agents-sdk-regression) · [Trace format](https://github.com/sunxiuguo/fanout-check/blob/master/docs/format.md)

An [external replay report](https://github.com/NSPG13/agent-bounties/issues/1880#issuecomment-8116373198) reproduced the blocking/cooperative synthetic fixture verdicts on Python 3.13.5 (reported December 27, 2026).

[Listed in awesome-agent-observability](https://github.com/anhermon/awesome-agent-observability/pull/96).

*Overlap does not establish correct outputs, safe independence, or end-to-end speedup.*

All three are early-stage, MIT-licensed tools with runnable synthetic examples. They run locally without API keys or a hosted service. Start from each repository's source or GitHub release instructions; no npm/PyPI publication is assumed.

## Self-hosted workflow & licensing workbenches

Two MIT-licensed TypeScript tools with live client-side browser workbenches (zero login, no server upload of user files) and self-hostable CLI / edge runtimes.

- **[FlowStage](https://github.com/sunxiuguo/flowstage)** — Visual semantic node-graph diff, 10-rule production security gate, and Staging → Production promotion mapper for self-hosted n8n workflows, plus a zero-dependency Node CLI and GitHub Action (`v0.1.0`). [Live browser workbench](https://sunxiuguo.github.io/flowstage/) · [GitHub Action](https://github.com/sunxiuguo/flowstage#3-github-action) · [Release v0.1.0](https://github.com/sunxiuguo/flowstage/releases/tag/v0.1.0). *Independent open-source project, not affiliated with n8n GmbH; static checks do not replace manual review of workflow business logic.*
- **[KeyDock](https://github.com/sunxiuguo/keydock)** — Drop-in Lemon Squeezy License API replacement (`/v1/licenses/{activate,validate,deactivate}`) on Cloudflare Workers + D1 ahead of the March 31, 2027 Lemon Squeezy shutdown, with Ed25519 offline signing, Creem/Stripe/Paddle/Afdian webhooks, and a browser-local migration auditor (`v0.1.0`). [Live migration workbench](https://sunxiuguo.github.io/keydock/) · [Self-host on Workers + D1](https://github.com/sunxiuguo/keydock#self-host-on-cloudflare-workers--d1) · [Release v0.1.0](https://github.com/sunxiuguo/keydock/releases/tag/v0.1.0). *Seamless validation of existing installs requires exporting authentic Lemon Squeezy instance UUIDs (`/v1/license-key-instances`); keys without UUIDs require re-activation or a cutover grace seat.*

## Creative production

Three early-stage projects for artists and game developers. Each has a narrow, reproducible native-tool workflow rather than a promise of universal format compatibility.

- **[SpriteSlot Studio](https://github.com/sunxiuguo/spriteslot-studio)** — Turn separate layered PNG frames into fixed animation rows with reserved slots. Import a prior layout, add frames within reserved capacity, and retain the other actions' coordinates. Includes a local browser UI, CLI and a tested Godot 4.8 raw-file loader. [Start with the sample](https://github.com/sunxiuguo/spriteslot-studio#quick-start).
- **[Godot Timeline Slices](https://github.com/sunxiuguo/godot-timeline-slices)** — Convert paired Blender timeline markers into a reviewable Godot 4.8 import sidecar without changing the original GLB. [Native importer and synthetic rig acceptance](https://github.com/sunxiuguo/godot-timeline-slices#native-synthetic-acceptance).
- **[Atlas UV Copy](https://github.com/sunxiuguo/atlas-uv-copy/releases/tag/v0.1.0-preview)** — Copy supported static Blender material Mapping transforms into mesh UV coordinates while retaining the source atlas. Blender 4.3.2 native FBX and synthetic render tested; Toolbag and other target renderers are not certified. [Actual synthetic render comparison and limits](https://github.com/sunxiuguo/atlas-uv-copy#verified-native-test).

[![Native Blender synthetic render comparison: original mapping, unbaked control, and UV export copy.](https://raw.githubusercontent.com/sunxiuguo/atlas-uv-copy/b6d47e6c24f8a8233dc0501a041166d8199bf8d8/native-render-demo.png)](https://github.com/sunxiuguo/atlas-uv-copy#verified-native-test)

*The Atlas image above is an actual synthetic Blender render comparison. All three creative tools are previews validated on synthetic fixtures; outside artist adoption and other runtime environments remain unverified.*

## Document & CAD proofing

Two local, experimental proofing tools for people preparing publications or CAD handoffs.

- **[Folio Proof Check](https://github.com/sunxiuguo/folio-proof-check)** — Review printed table-of-contents locators against PDF pages and title candidates, and compare explicitly paired source image colors against PDF image samples. [Native Typst 0.15.1 Linux synthetic proof](https://github.com/sunxiuguo/folio-proof-check/blob/9c6d3c7f4b5bc3edb06ae56a083edd451639d86f/README.md#optional-source-image-color-semantics-check-experimental) distinguishes a preserved profile from a mislabeled one. It is not a general PDF/press certification.
- **[Plate Midsurface](https://github.com/sunxiuguo/plate-midsurface)** — Extract an exportable intermediate CAD shell from selected, supported uniform-thickness skins without modifying the source solid. [FreeCAD 1.0 native geometry demo](https://github.com/sunxiuguo/plate-midsurface/blob/aedc7a7768ae1a6412be7a608c4075ec000a7d16/README.md#reproducible-native-bend-example) · [Official FreeCAD 26.3 Linux hosted compatibility run](https://github.com/sunxiuguo/plate-midsurface/actions/runs/53253647051). Geometry only, not FEM/solver approval.

<a href="https://github.com/sunxiuguo/plate-midsurface/blob/aedc7a7768ae1a6412be7a608c4075ec000a7d16/README.md#reproducible-native-bend-example"><img src="https://raw.githubusercontent.com/sunxiuguo/plate-midsurface/aedc7a7768ae1a6412be7a608c4075ec000a7d16/examples/native-bend.svg" width="480" alt="Actual native FreeCAD synthetic 90-degree bend cross-section, inner R10, midsurface R11 and outer R12 millimetres."/></a>

*Native synthetic geometry illustration, not a GUI screenshot, FEM result, or customer project.*

## Experimental conversational UI

**[DSH A2UI](https://github.com/sunxiuguo/dsh-a2ui)** · Development preview **0.1.0-alpha.13**. An independent DeepSeek Harness plugin that renders A2UI forms and sends their actions into the next conversation turn.

For developers exploring conversational interfaces on **DSH 0.2.0-rc.2 / Cordis 4.0.5 only**. The plugin targets a bounded A2UI v0.9/v0.9.1 path; newer hosts, full protocol coverage and live-model workflows are not certified.

[Download the prebuilt preview and installation instructions](https://github.com/sunxiuguo/dsh-a2ui/releases/tag/v0.1.0-alpha.13) · [No-key agent-loop walkthrough](https://github.com/sunxiuguo/dsh-a2ui/blob/a8744445f4475c5a0fceb32a018a00617a954038/docs/synthetic-loop.md) · [Native Web-host evidence and screenshots](https://github.com/sunxiuguo/dsh-a2ui/blob/70526716467f9996bc64b4959ed58700b2e08cef/docs/full-host-acceptance.md)

The walkthrough uses a scripted model and jsdom. Separately, [native-browser run 40204726938](https://github.com/sunxiuguo/dsh-a2ui/actions/runs/40204726938) passed on October 25, 2026 at alpha.13 product source [`a8744445`](https://github.com/sunxiuguo/dsh-a2ui/commit/a8744445f4475c5a0fceb32a018a00617a954038): two isolated sessions, action retry, cancellation and graceful restart without replaying historical actions, using a synthetic provider. The prebuilt preview's 40 generated runtime/license files match that tested artifact byte-for-byte; the whole archive differs because documentation changed. This is bounded historical evidence for the host versions above, not a new browser run or latest-host certification. Unsent field drafts do not survive restart.

## Selected upstream contributions

Merged fixes and acknowledged regression feedback in projects maintained by others. These links show the actual changes and review history, not ownership of the upstream projects.

- **January 2, 2027** · Three upstream fixes merged: [Calibre-Web-NextGen #3493](https://github.com/new-usemame/Calibre-Web-NextGen/pull/3493) scans folders atomically moved into the book-ingest directory; the [maintainer independently confirmed real test-server imports](https://github.com/new-usemame/Calibre-Web-NextGen/pull/3493#pullrequestreview-6587377916), including nested paths with spaces and accents. [SuiteSentry #138](https://github.com/Devesh-Yadav10/SuiteSentry/pull/138) reports duplicate exact JUnit identities within individual reports (seven hosted CI jobs passed). [TV Info #47](https://github.com/25mohit/tv-info/pull/47) preserves watchlist edits across late account reads; subsequent edge cases remain separately tracked in [#48](https://github.com/25mohit/tv-info/pull/48). These are accepted contributions, not production adoption or revenue.

- **January 1, 2027** · [HTTP Release Gate #267](https://github.com/ppsudipta/HTTP-Release-Gate/pull/267) adds offline reconciliation of named native JSON and JUnit reports, detecting missing or mismatched cases even when report order differs. The [original request #233](https://github.com/ppsudipta/HTTP-Release-Gate/issues/233) is closed; the upstream maintainer merged the feature after 502 local tests and three successful pull-request CI jobs. Agreement between reports is not itself a passing release verdict.

- **January 1, 2027 / December 31, 2026** · [LEO Agent #588](https://github.com/shoaibyazdani/leo-agent/pull/588) keeps the original run cancellable and preserves new drafts when a second server-bound submit arrives during a run. [OpenModelRouter #10](https://github.com/Zacaria/openmodelrouter/pull/10) rejects malformed non-streaming upstream JSON before relaying a successful response. Both fixes were merged by the upstream maintainers, with regression tests and CI evidence in the linked PRs. These are accepted upstream contributions, not claims of downstream deployment or adoption.

- **[Codex Host](https://github.com/BytePioneer-AI/codex-host), December 31, 2026** · Merged [#3662](https://github.com/BytePioneer-AI/codex-host/pull/3662) allowing context handoff from stopped, failed, and rate-limited turns across both turn-action and composer handoff surfaces, verified with 25 Vitest regression tests.

- **December 31, 2026** · [DockWise #46](https://github.com/ChariPramod/DockWise/pull/46) preserves PortWatch Parquet files on empty or interrupted writes; the [maintainer independently tested 300 replacements with a concurrent reader](https://github.com/ChariPramod/DockWise/pull/46#pullrequestreview-6547296520). [typsphinx #297](https://github.com/YuSabo90002/typsphinx/pull/297) corrects PDF contents-title numbering (17 CI jobs passed); [Token Ledger #27](https://github.com/Zacaria/token-ledger/pull/27) stops advertising an unsupported legacy MCP version (Linux/Windows CI passed). All three merged upstream.

- **December 30, 2026** · Three upstream fixes merged: [Archetype #247](https://github.com/MossabArektout/archetype-py/pull/247) resolves repository-relative annotations/SARIF paths and CODEOWNERS matching for nested subprojects; [advisory-radar #266](https://github.com/mikomiel/advisory-radar/pull/266) treats misleading Apprise HTTP 204 responses as failures eligible for retry; [Linkguard #116](https://github.com/Aws-Abdulsattar/Linkguard/pull/116) corrects Markdown anchor boundaries and improves nested-list marker scanning. [Maintainer confirmation of green CI](https://github.com/Aws-Abdulsattar/Linkguard/pull/116#issuecomment-8235019368).

- **[Loadline](https://github.com/dsj7419/loadline), December 24, 2026** · Submitted and tested a [fix for a misleading shutdown-time history warning](https://github.com/dsj7419/loadline/pull/120) and identified a separate container-specific test failure. The maintainer credited both contributions in merged [#122](https://github.com/dsj7419/loadline/pull/122) and the broader [history preservation fix (#123)](https://github.com/dsj7419/loadline/pull/123). The original PR was closed in favor of the latter, not directly merged.

- **[Timoshenko Engine](https://github.com/Ayberkrk/timoshenko), December 24, 2026** · Added [explicit modal references and opt-in MAC-based mode pairing](https://github.com/Ayberkrk/timoshenko/pull/103), with synthetic numerical tests and maintainer approval. Merged to main; [post-merge CI passed](https://github.com/Ayberkrk/timoshenko/actions/runs/51524795659). This is not a field-validation result or a released version. Earlier contributed [MQTT adapter cleanup tests](https://github.com/Ayberkrk/timoshenko/pull/81) and [CSV replay recovery tests](https://github.com/Ayberkrk/timoshenko/pull/82), credited in [v2.2.0](https://github.com/Ayberkrk/timoshenko/releases/tag/v2.2.0).

- **[Verticopolis Components](https://github.com/gumlark/verticopolis-components), December 23, 2026** · Fixed [Space activation for focused menu links](https://github.com/gumlark/verticopolis-components/pull/250). Merged into main via [#279](https://github.com/gumlark/verticopolis-components/pull/279); [verified top-level Space and Enter navigation on the live gallery in Chrome](https://github.com/gumlark/verticopolis-components/pull/250#issuecomment-8007643056).

- **[Hallnotes](https://github.com/sstewart-architect/hallnotes), December 23, 2026** · Contributed [batch mastering for concert recordings](https://github.com/sstewart-architect/hallnotes/pull/82), with per-recording analysis and export tests that preserve existing projects. Merged and credited in the [0.7.2 changelog](https://github.com/sstewart-architect/hallnotes/blob/main/CHANGELOG.md).

- **[sse-starlette](https://github.com/sysid/sse-starlette), December 13, 2026** · [Identified why the connection limiter released its permit before streaming started](https://github.com/sysid/sse-starlette/pull/221#issuecomment-7672125110). The maintainer merged a tested example in [#244](https://github.com/sysid/sse-starlette/pull/244), holding the permit throughout the stream and crediting the report. The original PR was closed in favor of that fix.

- **Issue triage, October–November 2026** · In [DS-Bot #666](https://github.com/Fei2411/DS-Bot/issues/666#issuecomment-6471671419), I identified the segmented-button CSS constraint and separated it from other mobile symptoms; the maintainer's layout fixes were included in [v0.3.8](https://github.com/Fei2411/DS-Bot/releases/tag/v0.3.8). In [Securo #1305](https://github.com/securo-finance/securo/issues/1305#issuecomment-6445059905), I traced owner-membership filtering and discussed workspace scope with the reporter; the maintainer's [fix #1651](https://github.com/securo-finance/securo/pull/1651) shipped in [Securo v0.21.0](https://github.com/securo-finance/securo/releases/tag/v0.21.0).

- **[Stashpad](https://github.com/laaielichter/Stashpad), November 17, 2026** · [Honor injected environments when listing encrypted memories](https://github.com/laaielichter/Stashpad/pull/100), with synthetic key-file, environment-isolation, and unchanged-store regression tests. Merged upstream; scoped to programmatic `run(..., io)` list operations, not all read commands. The exact-head CI passed six OS/Node jobs. This fix shipped in [Stashpad v0.5.0](https://github.com/laaielichter/Stashpad/releases/tag/v0.5.0), which credits #100. Separately, [v0.4.0](https://github.com/laaielichter/Stashpad/releases/tag/v0.4.0) credits the [handoff-count fix and tests (#38)](https://github.com/laaielichter/Stashpad/pull/38).
- **[parallel-branches](https://github.com/SutariyaVishal/parallel-branches), November 8, 2026** · Contributed [warnings for database settings in copied env files](https://github.com/SutariyaVishal/parallel-branches/pull/9) and [dependency-directory scan pruning](https://github.com/SutariyaVishal/parallel-branches/pull/11). The warning reports file and variable names without connection values; it is a heuristic, not proof of database isolation. Both changes are included in [v0.11.0](https://github.com/SutariyaVishal/parallel-branches/releases/tag/v0.11.0).
- **[Publish Unit Test Results](https://github.com/EnricoMi/publish-unit-test-result-action), November 6, 2026** · [Honor failure settings on fork pull requests even when job summaries are disabled](https://github.com/EnricoMi/publish-unit-test-result-action/pull/813). Shipped in [v2.26.0](https://github.com/EnricoMi/publish-unit-test-result-action/releases/tag/v2.26.0).
- **[TabCtx](https://github.com/VectorInstitute/tabctx), November 5, 2026** · [Added a prediction diagnostic](https://github.com/VectorInstitute/tabctx/pull/115) that distinguishes an in-memory cache hit from a disk restore. The project credited it as its first outside contribution in the [v0.19.0 changelog](https://vectorinstitute.github.io/tabctx/changelog/#0190-2026-11-05).
- **[Tessera](https://github.com/iamsaquib8/tessera), November 4, 2026** · [Report completed verification checks as JUnit XML](https://github.com/iamsaquib8/tessera/pull/244), including coverage and status handling that avoids inferring a pass from missing findings. Merged upstream.
- **[Decision Forge](https://github.com/Juneo-Lab/decision-forge), November 4, 2026** · [Reopen conflict and override reviews when sampling settings change](https://github.com/Juneo-Lab/decision-forge/pull/56), with regression and CLI workflow coverage. Merged upstream.
- **[UXARRAY](https://github.com/UXARRAY/uxarray), November 3, 2026** · [Reuse an existing Grid when opening datasets](https://github.com/UXARRAY/uxarray/pull/1827), preserving shared caches and rejecting implicit rechunking. Featured in [v2026.11.0](https://github.com/UXARRAY/uxarray/releases/tag/v2026.11.0), with contributor credit.
- **[EbookLib](https://github.com/aerkalov/ebooklib), November 1, 2026** · Contributed fixes for [automatic page-list extraction](https://github.com/aerkalov/ebooklib/pull/374), [semantic navigation during EPUB import](https://github.com/aerkalov/ebooklib/pull/375), and [chapter loss in Unicode XHTML with encoding declarations](https://github.com/aerkalov/ebooklib/pull/376). The navigation contribution was integrated and extended in [maintainer PR #386](https://github.com/aerkalov/ebooklib/pull/386). Included in [v0.21](https://github.com/aerkalov/ebooklib/releases/tag/v0.21).
- **[bioamla](https://github.com/jmcmeen/bioamla), October 31, 2026** · [Preserve Raven confidence when numeric scores and custom text coexist](https://github.com/jmcmeen/bioamla/pull/183), including zero-score precedence and CLI round-trip regressions. Merged upstream.
- **[CloudPAM](https://github.com/BadgerOps/cloudpam), October 31, 2026** · Contributed the CSV parent-row binding fix in [#356](https://github.com/BadgerOps/cloudpam/pull/356). The maintainer carried it into merged [#363](https://github.com/BadgerOps/cloudpam/pull/363), preserving authorship; #356 itself was closed without merging.
- **[DSH GenUI](https://github.com/omdsh-dev/dsh-genui), October 30, 2026** · [Improve semantic-block contrast in dark themes](https://github.com/omdsh-dev/dsh-genui/pull/409), with regression tests and real-browser checks using synthetic host-token fixtures. Merged upstream.
- **[ngx-signal-query](https://github.com/dhutaryan/ngx-signal-query), October 28, 2026** · [Isolate throwing query options](https://github.com/dhutaryan/ngx-signal-query/pull/66), with regression coverage. Merged upstream and included in [GitHub release v1.7.1](https://github.com/dhutaryan/ngx-signal-query/releases/tag/v1.7.1).
- **[XlsxWriter](https://github.com/jmcnamara/XlsxWriter), October 28, 2026** · Contributed the autofit column-visibility correction in [#1220](https://github.com/jmcnamara/XlsxWriter/pull/1220); maintainers incorporated it in [be0d80f](https://github.com/jmcnamara/XlsxWriter/commit/be0d80f3c8d64c591f858bd8b37efc67272ab71a) with co-author credit. The PR itself was closed without merging.
- **[DSH GenUI](https://github.com/omdsh-dev/dsh-genui), October 28, 2026** · [Add a native Map with lazy engine and location selection](https://github.com/omdsh-dev/dsh-genui/pull/362), including regression and real-browser checks for offline exports. Included in [GenUI v0.15.0](https://github.com/omdsh-dev/dsh-genui/releases/tag/v0.15.0); this covers the Map slice of #358, not the entire feature checklist.
- **[Tanka](https://github.com/lymagics/tanka), October 27, 2026** · [Fix root and trailing-slash mount dispatch](https://github.com/lymagics/tanka/pull/80), with regression tests for nested routes, query strings and authenticated requests. Merged upstream.
- **[CrossGL / CrossTL](https://github.com/CrossGL/crosstl), October 27, 2026** · [Lower HIP helper pointer parameters to native pointer types](https://github.com/CrossGL/crosstl/pull/3361), with regression tests for HIP and CUDA inputs. Merged upstream.
- **[mloda](https://github.com/mloda-ai/mloda), October 26, 2026** · Contributed the fix for overridden prefix patterns in name binding and subtype resolution in [#2340](https://github.com/mloda-ai/mloda/pull/2340). Maintainers incorporated it through merged [#2352](https://github.com/mloda-ai/mloda/pull/2352), [preserving the commits and authorship](https://github.com/mloda-ai/mloda/pull/2340#issuecomment-6417012804); #2340 itself was closed without merging.
- **[DSH GenUI](https://github.com/omdsh-dev/dsh-genui), October 26, 2026** · Supplied [Mermaid node-content regression counterexamples](https://github.com/omdsh-dev/dsh-genui/issues/366#issuecomment-6391402626), acknowledged in the upstream fix [#374](https://github.com/omdsh-dev/dsh-genui/pull/374) and its [changelog](https://github.com/omdsh-dev/dsh-genui/blob/bcde2e31131836dbee264ea533ef18de8a311bb5/CHANGELOG.md). This was regression feedback, not authorship of that fix.
- **[Vercel AI SDK](https://github.com/vercel/ai)** · Contributed the original fix for duplicate local tool execution from identical approval replays in [#23525](https://github.com/vercel/ai/pull/23525). Maintainer gr2m extended it and merged [#23791](https://github.com/vercel/ai/pull/23791) with co-author credit on October 21, 2026. Released in [ai@7.0.149](https://github.com/vercel/ai/releases/tag/ai%407.0.149) on October 22.
- **[DSH GenUI](https://github.com/omdsh-dev/dsh-genui), October 23, 2026** · Merged contributions for [slider display/submission precision](https://github.com/omdsh-dev/dsh-genui/pull/353), [safe table source links](https://github.com/omdsh-dev/dsh-genui/pull/357), [native galleries](https://github.com/omdsh-dev/dsh-genui/pull/359), and [explicit sidechat surfaces](https://github.com/omdsh-dev/dsh-genui/pull/360). The maintainer [verified HTTP/HTTPS navigation on Mac DSH 0.2.1-rc.3](https://github.com/omdsh-dev/dsh-genui/issues/356#issuecomment-6333202557); native mailto and Windows remain unverified. The Better Sidebar provider was merged into `dev` through [#1033](https://github.com/omdsh-dev/DSH-better-sidebar/pull/1033) and [maintainer integration #1075](https://github.com/omdsh-dev/DSH-better-sidebar/pull/1075). The provider merge does not establish a Sidebar release or user adoption.
- **[DSH GenUI](https://github.com/omdsh-dev/dsh-genui)** · [Preserve table row details/state after filtering](https://github.com/omdsh-dev/dsh-genui/pull/348), [scale plot dragging to rendered width](https://github.com/omdsh-dev/dsh-genui/pull/350), [scope DOM-fence observer maintenance](https://github.com/omdsh-dev/dsh-genui/pull/341), and [opt-in plain-text copy preview](https://github.com/omdsh-dev/dsh-genui/pull/343). Merged October 21, 2026.
- **[SQLFluff](https://github.com/sqlfluff/sqlfluff)** · [Prevent trailing line comments from swallowing the next statement when CV06 moves semicolons to their own line](https://github.com/sqlfluff/sqlfluff/pull/8819). Merged October 24, 2026.
- **[SQLFluff](https://github.com/sqlfluff/sqlfluff)** · [Parse Snowflake date parts by function argument position](https://github.com/sqlfluff/sqlfluff/pull/8718). Merged October 20, 2026.

## Working with these projects

Start with the documented sample and acceptance checks, then check the input contract and limits before integrating. Each repository includes development and contribution instructions.

For a bug report, open an issue in the relevant repository with the version, expected result, and a minimal synthetic or sanitized example. Review logs and report output for private data before sharing. Please do not post credentials or customer data.

For fixed-scope 48h setup or migration sprints on [FlowStage](https://github.com/sunxiuguo/flowstage#need-a-48h-fixed-price-setup--zero-downtime-migration-sprint-299450) or [KeyDock](https://github.com/sunxiuguo/keydock#need-a-48h-fixed-price-setup--zero-downtime-migration-sprint-299450) ($299–$450), contact [sunxg5512@gmail.com](mailto:sunxg5512@gmail.com).

<sub>The header is an original illustration. Project diagrams explain workflows; they are not screenshots or benchmark results.</sub>
