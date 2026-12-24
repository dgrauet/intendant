# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [4.3.0](https://github.com/dgrauet/intendant/compare/v4.2.0...v4.3.0) (2026-12-24)


### Features

* add opt-in rules and CI007 for owner-attested macOS runs ([#97](https://github.com/dgrauet/intendant/issues/97)) ([bd4f2a9](https://github.com/dgrauet/intendant/commit/bd4f2a9ebc2e9e97910e1c2dcd31e06e575de97c))

## [4.2.0](https://github.com/dgrauet/intendant/compare/v4.1.3...v4.2.0) (2026-12-21)


### Features

* **checks:** add CI006 for macOS jobs that run only where they add signal ([#95](https://github.com/dgrauet/intendant/issues/95)) ([d2bd4cc](https://github.com/dgrauet/intendant/commit/d2bd4cc8245458700c811fe502e2c075de0f5556))


### Bug Fixes

* **mcp:** migrate the MCP server to the MCP Python SDK 2.x ([#91](https://github.com/dgrauet/intendant/issues/91)) ([c6ebbb9](https://github.com/dgrauet/intendant/commit/c6ebbb946aa1a55121c60d5a1d6e5830dd06e732))


### Documentation

* **agents:** document tool-running rules, packaging and the dev setup ([#94](https://github.com/dgrauet/intendant/issues/94)) ([4c86d0e](https://github.com/dgrauet/intendant/commit/4c86d0e0b6063cd16558ae192cae57643eec6c9e))
* move agent instructions to AGENTS.md ([#93](https://github.com/dgrauet/intendant/issues/93)) ([cec1fe3](https://github.com/dgrauet/intendant/commit/cec1fe3a4dfa6d48ad7d372b41523fc3ecf650fc))

## [4.1.3](https://github.com/dgrauet/intendant/compare/v4.1.2...v4.1.3) (2026-11-09)


### Bug Fixes

* **checks:** pin PYTHON_QU004's ty from uv.lock without syncing the repo ([#88](https://github.com/dgrauet/intendant/issues/88)) ([80b7995](https://github.com/dgrauet/intendant/commit/80b7995ebbe3abcef44899fae294a8b603b8f706))
* **checks:** run PYTHON_QU004 with the repo's locked ty ([#86](https://github.com/dgrauet/intendant/issues/86)) ([3c98e2e](https://github.com/dgrauet/intendant/commit/3c98e2e67ec60ef9d696a193167c8244df1150f5))

## [4.1.2](https://github.com/dgrauet/intendant/compare/v4.1.1...v4.1.2) (2026-11-09)


### Bug Fixes

* **tests:** use ty-native ignore for abstract class instantiation ([#82](https://github.com/dgrauet/intendant/issues/82)) ([8ed2a97](https://github.com/dgrauet/intendant/commit/8ed2a97d0f5252dbbc7e6e961064fda320fb0b99))

## [4.1.1](https://github.com/dgrauet/intendant/compare/v4.1.0...v4.1.1) (2026-07-12)


### Bug Fixes

* **checks:** drop DG006 — detection heuristic overfitted to two cases ([#73](https://github.com/dgrauet/intendant/issues/73)) ([4e81ee7](https://github.com/dgrauet/intendant/commit/4e81ee7ca2df05055ff7772ccb50e7abe599b642))


### Documentation

* translate remaining French content to English ([#75](https://github.com/dgrauet/intendant/issues/75)) ([89270e5](https://github.com/dgrauet/intendant/commit/89270e5fabc1f2eaf6f2c9d927165d0fd21c12db))

## [4.1.0](https://github.com/dgrauet/intendant/compare/v4.0.3...v4.1.0) (2026-07-12)


### Features

* **adapters:** add dotnet adapter (7 rules, scaffold, handbook) ([#63](https://github.com/dgrauet/intendant/issues/63)) ([5d3e06b](https://github.com/dgrauet/intendant/commit/5d3e06b350c4dd78a8514e1b4aa1447924b772d3))
* **checks:** add DG006 verifying doc version claims against the manifest ([#71](https://github.com/dgrauet/intendant/issues/71)) ([5484f2a](https://github.com/dgrauet/intendant/commit/5484f2afe130a63e491773baa5fb3b48df378a2a))
* **checks:** add LO004 detecting orphan nested stack roots ([#67](https://github.com/dgrauet/intendant/issues/67)) ([74293eb](https://github.com/dgrauet/intendant/commit/74293eb87f521bf2d6c56c83843deb747ed4d82d))
* **checks:** add QU001 flagging quality-tool configs never run in CI ([#69](https://github.com/dgrauet/intendant/issues/69)) ([bcec808](https://github.com/dgrauet/intendant/commit/bcec8089151db51b052bc9051b03f67d0436345e))
* **checks:** add RL006 verifying release-please uses a GitHub App token ([#65](https://github.com/dgrauet/intendant/issues/65)) ([0788c01](https://github.com/dgrauet/intendant/commit/0788c0195bf35331f3093adbaaa2b346e92df19e))
* **checks:** add supply-chain rules CI005, SA005, RUST_SA002 ([#66](https://github.com/dgrauet/intendant/issues/66)) ([277dfc0](https://github.com/dgrauet/intendant/commit/277dfc0ab7a2dbfeb39e961d8df0dd15407f17c1))
* **ci-rules:** stack *_CI001 rules inspect root workflows for subprojects ([#72](https://github.com/dgrauet/intendant/issues/72)) ([e096925](https://github.com/dgrauet/intendant/commit/e096925222fb27ebcbb667d7d8e68e17ccd171a4))
* **config:** add subproject role="frontend" skipping test-presence rules ([#70](https://github.com/dgrauet/intendant/issues/70)) ([678bb42](https://github.com/dgrauet/intendant/commit/678bb42a8eb9c9a02d9fe8f981c25ffc91418653))
* **rust:** make RUST_PK003 workspace-aware (edition across all crates) ([#68](https://github.com/dgrauet/intendant/issues/68)) ([6139820](https://github.com/dgrauet/intendant/commit/61398202fb74d0e7b715355219ca057e604e9922))

## [4.0.3](https://github.com/dgrauet/intendant/compare/v4.0.2...v4.0.3) (2026-05-31)


### Bug Fixes

* **packaging:** bundle handbook, ADRs and templates in the wheel ([#54](https://github.com/dgrauet/intendant/issues/54)) ([145b3e5](https://github.com/dgrauet/intendant/commit/145b3e5cf27f71a40f14962c741a5f383a317427))

## [4.0.2](https://github.com/dgrauet/intendant/compare/v4.0.1...v4.0.2) (2026-05-31)


### Bug Fixes

* detector accuracy (CI004 cache markers + Rust workspace tests) ([#52](https://github.com/dgrauet/intendant/issues/52)) ([b7c22d0](https://github.com/dgrauet/intendant/commit/b7c22d0d4817d70c453b56074bdef2616779902d))

## [4.0.1](https://github.com/dgrauet/intendant/compare/v4.0.0...v4.0.1) (2026-05-14)


### Documentation

* add migration guide for v4.0.0 suzerain → intendant rename ([99d4968](https://github.com/dgrauet/intendant/commit/99d4968eadd02e618e6e276d943a92350c6826dd))
* mark ADR-0007 as amended by the rename ADR-0008 ([3da32dd](https://github.com/dgrauet/intendant/commit/3da32dd07b7145baad5fc7e60062a19a541b71ea))
* refresh stale counts in README + fix CLAUDE.md mode→enforcement ([a6495da](https://github.com/dgrauet/intendant/commit/a6495da495234a8b8e1c8072d704b230acd093aa))

## [4.0.0](https://github.com/dgrauet/intendant/compare/v3.1.0...v4.0.0) (2026-05-14)


### ⚠ BREAKING CHANGES

* the CLI is now `intendant` (was `suzerain`), the Python package is `intendant`, the configuration filename is `.intendant.toml` (was `.suzerain.toml`), and the MCP server registers as `intendant`.

### Features

* rename project from suzerain to intendant ([24a6748](https://github.com/dgrauet/intendant/commit/24a674845a6ec5727632ea75799669e1b787a51f))


### Documentation

* document multi-stack repository declaration ([2a09053](https://github.com/dgrauet/intendant/commit/2a09053e0cd9581cd6d5d86afa348cbb03d2e67d))

## [3.1.0](https://github.com/dgrauet/suzerain/compare/v3.0.0...v3.1.0) (2026-05-05)


### Features

* **scaffold:** add Swift scaffolder ([#45](https://github.com/dgrauet/suzerain/issues/45)) ([61f3964](https://github.com/dgrauet/suzerain/commit/61f39643cfcbd529354b29bbcd8f0b50d7947ef1))

## [3.0.0](https://github.com/dgrauet/suzerain/compare/v2.0.0...v3.0.0) (2026-05-05)


### ⚠ BREAKING CHANGES

* the audit gate field is renamed both in code and in .suzerain.toml to free up `mode` for the new `auto`/`manual` semantics on Repo/Report:

### Code Refactoring

* rename SuzerainConfig.mode → enforcement ([#43](https://github.com/dgrauet/suzerain/issues/43)) ([50bcbd3](https://github.com/dgrauet/suzerain/commit/50bcbd3d82230ee31da53990d5c7c754e0591ae1))

## [2.0.0](https://github.com/dgrauet/suzerain/compare/v1.3.0...v2.0.0) (2026-05-04)


### ⚠ BREAKING CHANGES

* rewrites the core data model to separate "how the stack composition was determined" from "what the stacks actually are":

### Code Refactoring

* replace stack sentinels with mode + stacks tuple ([#41](https://github.com/dgrauet/suzerain/issues/41)) ([daf268d](https://github.com/dgrauet/suzerain/commit/daf268d69a00040fbc81343a61e2a3c8a2d805a8))

## [1.3.0](https://github.com/dgrauet/suzerain/compare/v1.2.0...v1.3.0) (2026-05-04)


### Features

* **adapters:** add Swift adapter (7 rules, SwiftPM) ([#39](https://github.com/dgrauet/suzerain/issues/39)) ([f165fce](https://github.com/dgrauet/suzerain/commit/f165fce613d0ac56c8e81068e9f7db9bafd6b74e))

## [1.2.0](https://github.com/dgrauet/suzerain/compare/v1.1.0...v1.2.0) (2026-05-04)


### Features

* **report:** redesign HTML report with inline per-repo findings ([#37](https://github.com/dgrauet/suzerain/issues/37)) ([8a7db17](https://github.com/dgrauet/suzerain/commit/8a7db1742c820d46799401a4035f31be761af805))

## [1.1.0](https://github.com/dgrauet/suzerain/compare/v1.0.0...v1.1.0) (2026-05-04)


### Features

* **rules:** add RL005 — main branch protected on GitHub ([#33](https://github.com/dgrauet/suzerain/issues/33)) ([534c6f9](https://github.com/dgrauet/suzerain/commit/534c6f99b6b705d9f0299bc20942f1a44ea09f3a))


### Bug Fixes

* **ci:** use uvx --from commitizen for cz check ([#35](https://github.com/dgrauet/suzerain/issues/35)) ([600ab13](https://github.com/dgrauet/suzerain/commit/600ab13e475c5b3e9259584ccc10fc93091d4e54))

## [1.0.0](https://github.com/dgrauet/suzerain/compare/v0.4.5...v1.0.0) (2026-05-04)


### Features

* promote suzerain to 1.0 — production/stable ([64610ee](https://github.com/dgrauet/suzerain/commit/64610ee601e16f5a318196cc925da1462bd1bf4c))

## [0.4.5](https://github.com/dgrauet/suzerain/compare/v0.4.4...v0.4.5) (2026-05-04)


### Features

* **scaffold:** add Go scaffolder (suzerain new --stack=go) ([#30](https://github.com/dgrauet/suzerain/issues/30)) ([b7bac8a](https://github.com/dgrauet/suzerain/commit/b7bac8a17335534e19889d440c315bca00e1287b))

## [0.4.4](https://github.com/dgrauet/suzerain/compare/v0.4.3...v0.4.4) (2026-05-04)


### Features

* **adapter:** add Go adapter with 7 rules ([#28](https://github.com/dgrauet/suzerain/issues/28)) ([0abe9f7](https://github.com/dgrauet/suzerain/commit/0abe9f7430e5e51b2a6f9566be14288f58062892))

## [0.4.3](https://github.com/dgrauet/suzerain/compare/v0.4.2...v0.4.3) (2026-05-04)


### Features

* **scaffold:** add Rust scaffolder (suzerain new --stack=rust) ([#26](https://github.com/dgrauet/suzerain/issues/26)) ([df2d397](https://github.com/dgrauet/suzerain/commit/df2d3971c63e86baf581dd1632e5f5f9ddac1d52))

## [0.4.2](https://github.com/dgrauet/suzerain/compare/v0.4.1...v0.4.2) (2026-05-04)


### Features

* **adapter:** add Rust adapter with 7 rules (palier R0) ([#24](https://github.com/dgrauet/suzerain/issues/24)) ([99716e3](https://github.com/dgrauet/suzerain/commit/99716e3ba8ce65c434cf8b035e602bab3a679575))

## [0.4.1](https://github.com/dgrauet/suzerain/compare/v0.4.0...v0.4.1) (2026-05-04)


### Features

* **mcp:** expose suzerain over MCP via optional `mcp` extra ([#22](https://github.com/dgrauet/suzerain/issues/22)) ([19ace2b](https://github.com/dgrauet/suzerain/commit/19ace2b7461d3480fd8568dace182aa249c7f216))

## [0.4.0](https://github.com/dgrauet/suzerain/compare/v0.3.0...v0.4.0) (2026-05-04)


### ⚠ BREAKING CHANGES

* **commands:** add --output and --from-snapshot flags + validation

### Features

* **audit/output:** add render_diff_html for portfolio diffs ([c8cfa50](https://github.com/dgrauet/suzerain/commit/c8cfa505380ceb2ca29347e9791a16ae360a0c0a))
* **audit/output:** add render_html for portfolio snapshot view ([4e6d8f3](https://github.com/dgrauet/suzerain/commit/4e6d8f303e103969482798baecbd3772d5f38f17))
* **audit/output:** add shared HTML assets module ([6c9c6d5](https://github.com/dgrauet/suzerain/commit/6c9c6d5e1ed79b0661a74d2f7ba82ab1950df067))
* **audit/snapshot:** add load_snapshot_as_portfolio_report helper ([6b79830](https://github.com/dgrauet/suzerain/commit/6b79830a5fb28b27f89bde4bbe3463b760327e27))
* **commands:** add --output and --from-snapshot flags + validation ([d84a7e4](https://github.com/dgrauet/suzerain/commit/d84a7e41c4c1f10c08f2c27ec7b5b99ddd0f7a00))
* **commands:** wire --format=html for snapshot, diff, and --from-snapshot ([65a25ac](https://github.com/dgrauet/suzerain/commit/65a25acce843de8cf802a7fcdaa91ddfe9a91532))
* **html:** render bold and links in handbook bodies ([01dce08](https://github.com/dgrauet/suzerain/commit/01dce084a2e2f13dcdddcab7a763f0f1706f0fc5))


### Bug Fixes

* **audit:** preserve original score when rendering --from-snapshot ([aad0df4](https://github.com/dgrauet/suzerain/commit/aad0df4a15ebccbf713d01b14437fe51ecc5feb6))

## [0.3.0](https://github.com/dgrauet/suzerain/compare/v0.2.3...v0.3.0) (2026-05-04)


### ⚠ BREAKING CHANGES

* **cli:** `suzerain dashboard` → `suzerain report`. The `DashboardScan` dataclass becomes `PortfolioReport`. Module paths `suzerain.commands.dashboard` → `suzerain.commands.report` and `suzerain.audit.output.dashboard_*` → `report_*`. Snapshot directory layout (`.suzerain/snapshots/`) is unchanged.

### Code Refactoring

* **cli:** rename dashboard command to report ([b65acf7](https://github.com/dgrauet/suzerain/commit/b65acf7a5036ea53e8f09478efb93e4d6f976907))

## [0.2.3](https://github.com/dgrauet/suzerain/compare/v0.2.2...v0.2.3) (2026-05-04)


### Features

* **audit/output:** multi-subproject sections in human/JSON/markdown + e2e fixture ([c760742](https://github.com/dgrauet/suzerain/commit/c760742fae9b2eb11a570f058f229a6ab66a5e11))
* **audit:** orchestrate multi-subproject audit + per-subproject exemption resolution ([a40831a](https://github.com/dgrauet/suzerain/commit/a40831ace9dbd66c887118416ab20ed1421ffa91))
* **core:** add Subproject + extend SuzerainConfig/Repo/Finding for multi-subproject ([08babac](https://github.com/dgrauet/suzerain/commit/08babacca6fb517f3a426f211d48dd4ab3c2b6d7))

## [0.2.2](https://github.com/dgrauet/suzerain/compare/v0.2.1...v0.2.2) (2026-05-03)


### Features

* **commands:** suzerain explain --all lists every registered rule ([42dbcd9](https://github.com/dgrauet/suzerain/commit/42dbcd91769f36ae97c0c81b39029976ff779885))


### Documentation

* **readme:** refresh for v0.2.1 (3 stacks, dashboard, 44 rules) ([e5aa241](https://github.com/dgrauet/suzerain/commit/e5aa241d685c29a6bada65047992e7d7f4cc8782))

## [0.2.1](https://github.com/dgrauet/suzerain/compare/v0.2.0...v0.2.1) (2026-05-03)


### Features

* **checks:** CI002 is stack-aware (python/node/claude-skill); drop scaffolder exemptions ([ef13006](https://github.com/dgrauet/suzerain/commit/ef130063226b2cde11574ef999aeaec2405f0418))
* **checks:** RL004 reads version from .release-please-manifest.json fallback ([05dee83](https://github.com/dgrauet/suzerain/commit/05dee83e4618b3f1ea6ae114adc61d323fcec3c9))
* **checks:** SA004 baseline patterns are stack-aware (python/node/generic) ([79d5a40](https://github.com/dgrauet/suzerain/commit/79d5a40aa0e0dbc8d6518ceac1771759b4997ec7))

## [0.2.0](https://github.com/dgrauet/suzerain/compare/v0.1.15...v0.2.0) (2026-05-03)


### ⚠ BREAKING CHANGES

* Stack-specific rule IDs in the python and claude-skill adapters were renamed with explicit stack prefixes (PYTHON_*, CLAUDE_SKILL_*). This is a hard break — the old IDs are no longer recognized. Update any .suzerain.toml exemption keys per the rename table in docs/migrations/0.2.0-rule-prefix-rename.md.

### Documentation

* document v0.2.0 rule prefix rename migration ([3cc8484](https://github.com/dgrauet/suzerain/commit/3cc84843d1979fb3ef9d2a4c3e2c74c37394f303))

## [0.1.15](https://github.com/dgrauet/suzerain/compare/v0.1.14...v0.1.15) (2026-05-03)


### Features

* **scaffold:** add --stack=node scaffolder (eslint + ts + vitest) ([99996dc](https://github.com/dgrauet/suzerain/commit/99996dc20e86cd5cef67fce2bbcb982f1d8d411d))

## [0.1.14](https://github.com/dgrauet/suzerain/compare/v0.1.13...v0.1.14) (2026-05-03)


### Features

* **adapters/node:** add Node/TS adapter with 6 rules (NODE_PK001-003, NODE_QU001-002, NODE_TS001) ([e6abae7](https://github.com/dgrauet/suzerain/commit/e6abae7eb8ba442ce0215279367273af253411dc))

## [0.1.13](https://github.com/dgrauet/suzerain/compare/v0.1.12...v0.1.13) (2026-05-03)


### Features

* **audit:** add snapshot persistence + diff computation modules ([0f69fdc](https://github.com/dgrauet/suzerain/commit/0f69fdc375612967920d5a06a58114fd1dbcfc2e))
* **commands:** dashboard --save-snapshot, --diff, --against, --snapshot-dir ([fb52f6b](https://github.com/dgrauet/suzerain/commit/fb52f6ba1268765cb4312646052fc843dbbe9be0))

## [0.1.12](https://github.com/dgrauet/suzerain/compare/v0.1.11...v0.1.12) (2026-05-02)


### Features

* **scaffold:** add --stack=claude-skill scaffolder ([a711cd9](https://github.com/dgrauet/suzerain/commit/a711cd9501eb64f8238892499b92f6232769a7d7))

## [0.1.11](https://github.com/dgrauet/suzerain/compare/v0.1.10...v0.1.11) (2026-05-02)


### Features

* **audit:** dashboard shows req/rec/fix breakdown per repo ([4beffc2](https://github.com/dgrauet/suzerain/commit/4beffc2437cb8169d1ad500edd81486fd0c73158))

## [0.1.10](https://github.com/dgrauet/suzerain/compare/v0.1.9...v0.1.10) (2026-05-02)


### Features

* **adapters/python:** PK002 auto-fix runs sandboxed uv lock ([e5fc2d2](https://github.com/dgrauet/suzerain/commit/e5fc2d2cea47831a86277e315a071f5348145cb3))

## [0.1.9](https://github.com/dgrauet/suzerain/compare/v0.1.8...v0.1.9) (2026-05-02)


### Features

* **adapters/python:** add QU003 strict type-checker config rule ([99b3864](https://github.com/dgrauet/suzerain/commit/99b38644a39236a793ad2f82acda5335254f6afb))
* **checks:** add CI002 minimum CI steps rule ([92eff21](https://github.com/dgrauet/suzerain/commit/92eff217bd0d6f5880a24d3a63fea79c6bfc3cb4))
* **checks:** add CI003 commit message validation rule ([d55345d](https://github.com/dgrauet/suzerain/commit/d55345df20a5003a7b737cb993ea8b4f8c02ff00))
* **checks:** add LO003 docs/ directory rule (transverse) ([cc0e1b7](https://github.com/dgrauet/suzerain/commit/cc0e1b71e214f82697dcc87981494b64bfc6d7bc))
* **checks:** add RL004 strict SemVer rule ([c90ca5d](https://github.com/dgrauet/suzerain/commit/c90ca5de4d1164a809a384bdf4765553b4668a97))
* **checks:** add SA003 .env.example rule with safe auto-fix ([11be51e](https://github.com/dgrauet/suzerain/commit/11be51ed7f0f33286814627edb8ee770dbbb2cd6))
* **checks:** add TS002 regression_tests/ layout rule ([94775e2](https://github.com/dgrauet/suzerain/commit/94775e2a0cb0c4f4c49490e301aa225e1b45bad5))


### Bug Fixes

* **fixtures:** update conformant fixture and templates for new rules ([7548cd0](https://github.com/dgrauet/suzerain/commit/7548cd0000e7db168dbcce6eb7822e9ba672ee57))

## [0.1.8](https://github.com/dgrauet/suzerain/compare/v0.1.7...v0.1.8) (2026-05-02)


### Features

* **audit:** add dashboard_human formatter (A3 + legend) ([d6b5b14](https://github.com/dgrauet/suzerain/commit/d6b5b14ad65ba11e95cb88cdf068971998824cdf))
* **audit:** add dashboard_json formatter with schema_version=1 ([a3ead07](https://github.com/dgrauet/suzerain/commit/a3ead078738425a7bf9f8a375171c091f8948377))
* **audit:** add find_suzerain_repos for multi-repo discovery ([802cc19](https://github.com/dgrauet/suzerain/commit/802cc197b7ac5e70b06675035410fe411a454ac9))
* **checks:** DG005 requires both .gitignore and .gitattributes (2-pass fix) ([c8601ed](https://github.com/dgrauet/suzerain/commit/c8601ed0420b9ab951d9aa0545cd33889c4d07be))
* **commands:** add DashboardScan + scan helpers for dashboard command ([f54240d](https://github.com/dgrauet/suzerain/commit/f54240d77c8cecdbcbc137cd34dc2b3ad4829a2b))
* **commands:** add suzerain dashboard CLI command ([45a8669](https://github.com/dgrauet/suzerain/commit/45a8669182fb8ac7e595b8c79cb13d76b8e587d3))


### Bug Fixes

* **audit:** restore ✓/⚠ glyphs in dashboard_human per spec ([cc02d23](https://github.com/dgrauet/suzerain/commit/cc02d23d7909600592da1313e74aea80182bb72b))
* **tests:** silence ty invalid-assignment on intentional frozen test ([efaa434](https://github.com/dgrauet/suzerain/commit/efaa434cdaa03a673bd6a3e1eae53d7bd96c0084))


### Documentation

* redact local archive path references from public docs ([90e0def](https://github.com/dgrauet/suzerain/commit/90e0def8e74ba273f687d012af50a72b6219c1bf))
* redact remaining personal references from public files ([0c02a69](https://github.com/dgrauet/suzerain/commit/0c02a692cf18174cf1247d56c90103dbf3299c0a))
* translate handbook, ADRs, README, CLAUDE.md to English ([8342ddd](https://github.com/dgrauet/suzerain/commit/8342ddd6d98d505146979bcff6c824520bf3b985))
* update CLAUDE.md design reference for archived specs/plans ([dfa0100](https://github.com/dgrauet/suzerain/commit/dfa0100be7f530d20af17e8727f0293a3c29348b))

## [0.1.7](https://github.com/dgrauet/suzerain/compare/v0.1.6...v0.1.7) (2026-05-02)


### Features

* **audit:** register skill adapter in rule collector ([977fd15](https://github.com/dgrauet/suzerain/commit/977fd15ab9a4f9d9a41910341845d1fb6e163866))
* **core:** add CheckResult.skipped field for runtime preconditions ([7746c73](https://github.com/dgrauet/suzerain/commit/7746c73a77ab34bcaa8d36d7372845f8dbc8b438))
* **core:** detect skill stack with precedence over python ([f3066a8](https://github.com/dgrauet/suzerain/commit/f3066a887426954b390661dbafe0a0afb6b69d4b))
* **skill:** add find_skill_md inspector (depth limit + exclusions) ([bb62492](https://github.com/dgrauet/suzerain/commit/bb62492547d59e4cfca5e62908cbc4ab0f52bf71))
* **skill:** add parse_frontmatter inspector with BOM handling ([131788b](https://github.com/dgrauet/suzerain/commit/131788b181f75bca6d25b1e784d924ffb50e66b2))
* **skill:** add SK001 SKILL.md presence rule ([b1f2926](https://github.com/dgrauet/suzerain/commit/b1f2926f38af72c94eca3466e3d453ad98e7a5bb))
* **skill:** add SK002 frontmatter validity rule ([289decc](https://github.com/dgrauet/suzerain/commit/289deccc5ea1c21fa377b8a3c037a4c45b50f6d3))
* **skill:** add SK003 description length bounds rule ([67a5101](https://github.com/dgrauet/suzerain/commit/67a5101898ee5d343ca6a19023682dfd0fa1785d))
* **skill:** add SK004 name-matches-directory rule ([b3273cd](https://github.com/dgrauet/suzerain/commit/b3273cdccad9caa5f906db31a73c8aa3a4912b3c))
* **skill:** add SK005 evals/ presence rule ([8b0a87d](https://github.com/dgrauet/suzerain/commit/8b0a87d2f2ed6924588f4815841938ed885eef96))
* **skill:** add SK006 referenced dirs existence rule ([05cbb63](https://github.com/dgrauet/suzerain/commit/05cbb63dba79d7470372dcedb4033fb0dc4def8e))
* **skill:** add SK007 README install-path rule with safe fix ([a519271](https://github.com/dgrauet/suzerain/commit/a519271160c939e4f0b455071e685ed51ff50f85))
* **skill:** scaffold skill adapter package ([5933848](https://github.com/dgrauet/suzerain/commit/59338481f1378217b117686fcd5bf51133e9de28))


### Bug Fixes

* **skill:** tighten SK006 path regex + add missing SK003 skip test ([5f0a3c3](https://github.com/dgrauet/suzerain/commit/5f0a3c336aa6c424ac3921426df0942ed957424a))


### Documentation

* **core:** list "skill" in Repo.stack type comment ([fd63904](https://github.com/dgrauet/suzerain/commit/fd63904e6c61bd3a4297092b059fa998bece06a9))
* **handbook:** add 09-skill.md with SK001-SK007 entries ([7c020a5](https://github.com/dgrauet/suzerain/commit/7c020a5c66d807e8721d7684156849420daeed4c))

## [0.1.6](https://github.com/dgrauet/suzerain/compare/v0.1.5...v0.1.6) (2026-05-01)


### Features

* **adapters/python:** add QU004 ty-check rule (palier 2.7) ([295fd51](https://github.com/dgrauet/suzerain/commit/295fd51e1b13042a330be17e2139c92251297ce8))

## [0.1.5](https://github.com/dgrauet/suzerain/compare/v0.1.4...v0.1.5) (2026-05-01)


### Features

* **checks:** add .fix() for SA001/SA002/RL003 (palier 2.6) ([1ae0d66](https://github.com/dgrauet/suzerain/commit/1ae0d663e7eb33a90865bf9035cae955312cf140))

## [0.1.4](https://github.com/dgrauet/suzerain/compare/v0.1.3...v0.1.4) (2026-05-01)


### Bug Fixes

* **scaffold:** add placeholder test to avoid pytest exit 5 on fresh scaffolds ([2dc204d](https://github.com/dgrauet/suzerain/commit/2dc204defb3e1b33bc21154b660e57823ffd9b52))

## [0.1.3](https://github.com/dgrauet/suzerain/compare/v0.1.2...v0.1.3) (2026-05-01)


### Features

* **rules:** palier 2.5 — 7 new rules (DG002, SA002, SA004, RL003, CI004, PK004, TS003) ([8e0fca0](https://github.com/dgrauet/suzerain/commit/8e0fca0379184414b9a1f540119d20b8809443de))

## [0.1.2](https://github.com/dgrauet/suzerain/compare/v0.1.1...v0.1.2) (2026-05-01)


### Features

* **cli:** add 'suzerain new' scaffolder command ([5204cf7](https://github.com/dgrauet/suzerain/commit/5204cf7feba3ef95ac732590e057e6c9a67e3389))
* **scaffold:** add engine for copying + substituting templates ([488fec9](https://github.com/dgrauet/suzerain/commit/488fec9ad3b1f727a804d7ec0d17e91601a0af66))
* **scaffold:** add substitutions module with placeholder resolver ([07b25f2](https://github.com/dgrauet/suzerain/commit/07b25f2074e79b1bd820db3411d6575a0e472cb3))
* **templates:** add baseline ADR-0000 template for new repos ([beabb49](https://github.com/dgrauet/suzerain/commit/beabb496e03352e063c77f3857a13efdbc6f3cdf))


### Bug Fixes

* **cli:** inject git committer fallback for fresh environments ([475de6a](https://github.com/dgrauet/suzerain/commit/475de6a66382ce87d369b1f160a934aaee9a7547))


### Documentation

* document 'suzerain new' in README quickstart and roadmap ([72069c5](https://github.com/dgrauet/suzerain/commit/72069c505b9b7156427f91c745c96f180dbe59cd))
* update README for v0.1.1 (paliers 1+2 shipped, full CLI surface) ([6362146](https://github.com/dgrauet/suzerain/commit/636214628d0ae24de4b2d281a523fb03c696da52))

## [0.1.1](https://github.com/dgrauet/suzerain/compare/v0.1.0...v0.1.1) (2026-04-30)


### Features

* **adapters/python:** add inspectors (pyproject helpers) ([45df7e8](https://github.com/dgrauet/suzerain/commit/45df7e8eb8192ddaf641ffd0b9d394345993c2b7))
* **adapters/python:** add LO rules (LO001 src layout, LO002 tests at root) ([0a51576](https://github.com/dgrauet/suzerain/commit/0a515764b278280c627344d06375928e564a2b38))
* **adapters/python:** add PK rules (PK001-003) ([e633075](https://github.com/dgrauet/suzerain/commit/e6330756e7d1ca2f4c1d7b4676f6c0fd4bbac23f))
* **adapters/python:** add PK003.fix() to auto-create .python-version ([3917b5f](https://github.com/dgrauet/suzerain/commit/3917b5f7bf571f4f3a04509f314c19e29c1016d7))
* **adapters/python:** add QU rules (ruff, ty/pyright) ([c6de285](https://github.com/dgrauet/suzerain/commit/c6de2852ef74e38dcbc33e2e3d079e8ef99a81d1))
* **adapters/python:** add TS001 (pytest configured) ([9651ee2](https://github.com/dgrauet/suzerain/commit/9651ee2f0f77cf7c94de6bd7e4f20fc305f26483))
* **audit:** add --fix with safe/proposed boundary ([2a7e858](https://github.com/dgrauet/suzerain/commit/2a7e858ea5c4cabafe08c5d4af18c46986e8d506))
* **audit:** add human/json/markdown output formatters ([292182d](https://github.com/dgrauet/suzerain/commit/292182d4ec38b1046ef27135eb42b3de7a6c71a3))
* **audit:** add rule registry with stack and mode filtering ([a47e557](https://github.com/dgrauet/suzerain/commit/a47e557777c348e2533f48614026ab55d4713372))
* **audit:** add synchronous audit runner ([07d5f59](https://github.com/dgrauet/suzerain/commit/07d5f593628ac761c8f560da949cdefd1257a102))
* **checks:** add CI001 (CI workflow exists) ([756813c](https://github.com/dgrauet/suzerain/commit/756813c1eb5f82102450f9d2eb644f6960268ee7))
* **checks:** add DG transverse rules (DG001, DG003, DG004, DG005) ([24a53b2](https://github.com/dgrauet/suzerain/commit/24a53b21249203fab7fb14243aeedd10d0d0e9e6))
* **checks:** add RL transverse rules (RL001, RL002) ([ab8cf86](https://github.com/dgrauet/suzerain/commit/ab8cf8671c4e5062ee3bf4b1baf253292d184286))
* **checks:** add SA001 (pre-commit baseline) ([8a598e1](https://github.com/dgrauet/suzerain/commit/8a598e1b3c4a0015b07adfa04a04f36c4f2730aa))
* **cli:** add 'suzerain audit' command with multi-format output ([5f8cd5e](https://github.com/dgrauet/suzerain/commit/5f8cd5e3960f81f196b5917e0f361c92a470135f))
* **cli:** add 'suzerain doctor' command ([9119887](https://github.com/dgrauet/suzerain/commit/9119887f80abd847fb64034737ffac4b9b088a41))
* **cli:** add 'suzerain explain' command ([a51c19f](https://github.com/dgrauet/suzerain/commit/a51c19fe8edd3328ef55b684a7cafe7179a0b3c7))
* **cli:** add 'suzerain init' command ([dcc1bed](https://github.com/dgrauet/suzerain/commit/dcc1bed52d64640353b5ddde63c33126d0ad7428))
* **cli:** add typer entrypoint with --version flag ([defce03](https://github.com/dgrauet/suzerain/commit/defce033eade7dfa17767ba3ffa605a131849c16))
* **core:** add Finding and Report with weighted score ([7b4469e](https://github.com/dgrauet/suzerain/commit/7b4469e1266e63f211d9a5305d7db361e30cc725))
* **core:** add Handbook loader with rule + ADR parsing ([7276d21](https://github.com/dgrauet/suzerain/commit/7276d219daf58872053c8efecbb534539fe1213c))
* **core:** add Patch with safe-apply primitives ([bb887b0](https://github.com/dgrauet/suzerain/commit/bb887b04e52d460d82322bd854c14ce40d144486))
* **core:** add Repo and detect_stack ([c3888af](https://github.com/dgrauet/suzerain/commit/c3888af4b37c972c3152925fafbe3936fe2254e5))
* **core:** add Rule ABC and CheckResult ([c90c005](https://github.com/dgrauet/suzerain/commit/c90c00508ef8556f4b1943e1b12236c59a640c57))
* **core:** add SuzerainConfig with exemption parsing ([6058cf5](https://github.com/dgrauet/suzerain/commit/6058cf5e608653d08978ee26f8a9a1bf49f48c68))
* **templates:** add _common templates (ADR, CLAUDE.md, README, LICENSE, etc.) ([68b4d3e](https://github.com/dgrauet/suzerain/commit/68b4d3ecebce08a538e210bc0e9630cb6326f3ba))
* **templates:** add github/, python/ and node/ templates ([85ec2c5](https://github.com/dgrauet/suzerain/commit/85ec2c569d639f85008768b79928851c0dd4caa9))


### Bug Fixes

* **audit:** use Sequence[Rule] for covariant parameters (ty) ([0b238e3](https://github.com/dgrauet/suzerain/commit/0b238e3985b223ac9cc622c45eac93f59e5fd2dd))
* **checks:** RL002 accepts any lowercase CC type (per spec 1.0) ([9ac5f1e](https://github.com/dgrauet/suzerain/commit/9ac5f1eb367958a6b86015fe804240bb0b09d49e))
* **cli:** escape [exemptions] in init's Rich markup output ([6950d5c](https://github.com/dgrauet/suzerain/commit/6950d5c3d30ed54809773992209e0fc4be77aa23))
* **core:** make RuleSection.stacks immutable tuple ([ec61f6f](https://github.com/dgrauet/suzerain/commit/ec61f6f16750e7c8e695b7e6c10bded8341773fe))
* **tests:** narrow Optional dict before subscripting (ty) ([40e7f1b](https://github.com/dgrauet/suzerain/commit/40e7f1bf01f79ee5e40b249c136e8a86ce29e799))


### Documentation

* **adr:** add palier 1 ADRs 0000-0006 ([a79f056](https://github.com/dgrauet/suzerain/commit/a79f056c42ca8a36c2bd46b19af3b0a6679d6354))
* **handbook:** add palier 1 handbook (8 domains, 30 rules) ([38f66ca](https://github.com/dgrauet/suzerain/commit/38f66ca6935c879016bec05339e121f8ae9d6778))

## [Unreleased]

### Added
- Initial palier 1 scaffolding (handbook, ADRs, `init` and `explain` commands).
