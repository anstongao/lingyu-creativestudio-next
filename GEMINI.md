# Lingyu Creative Studio 8.0-next (Antigravity + Gemini Edition)

This repository (`anstongao/lingyu-creativestudio-next`, branch `v8/antigravity-gemini`) is the canonical GitHub source of truth for **领域国际教育 · 图片与短视频创作工作室 8.0-next**, built on top of `leadingtoplondon/lingyu-creative-studio` (`7.1.0`, commit `f170bdecae4a8e753f48b4db8694d99888e846e0`) and adapted for unified execution across **Antigravity** and **Gemini**.

## Non-Negotiable Studio Invariants
1. **Single-Role Two-Stop Gate (单角色双停顿门禁)**:
   - Every new order MUST start with **S1 选题策划分析** only: 1 judgement, basis, biggest risk, and 1 confirmation question — then STOP immediately.
   - Each creative role (`S1 -> S2 -> S3 -> P1 -> P2` for posters; `S1 -> S2 -> S3 -> V1 -> V2 -> V3` for videos) pauses **twice**:
     1. `await_analysis_confirmation`: confirm judgement before proposing options.
     2. `await_user_selection`: present 3 genuinely distinct comparable artifacts (`A / B / C`) and wait for explicit user choice.
   - Never skip steps, never auto-select, never pre-generate images/videos during analysis, and never auto-publish.
2. **GitHub as Read-Only Method Base, Zero Private Data in GitHub**:
   - `agents/`, `skills/`, `routes.json`, `platform/`, and `tools/` hold only generic methodology, templates, and deterministic scripts.
   - Student Offer letters, personal names/contacts, brand original Logos, QR codes, and finished deliverables MUST NEVER be committed to GitHub.
3. **Google Drive `Lingyu-Vault/` for All Private Assets & Deliverables**:
   - Store brand assets (`00_BRAND_ASSETS`), per-case redacted files & handoff state (`01_ACTIVE_CASES`), deliverables (`02_DELIVERABLES`), QA evidence (`03_QA_AND_EVIDENCE`), handoffs (`04_HANDOFFS`), and backups (`05_SYSTEM_BACKUPS`) strictly in owner-only `Google Drive/Lingyu-Vault/`.
   - Verify every Drive upload with readback + SHA-256 check (`STORAGE_POLICY_DRIVE.md`).
4. **Honest Evidence & True Writer/Reviewer Separation**:
   - Distinguish `designed`, `drafted`, `persisted`, `inspected`, `executed`, `tested`, `verified_by_tool`, `verified_by_human`, and `untested`.
   - In Antigravity, final QA MUST run via an isolated read-only subagent (`platform/QA_SUBAGENT_PROTOCOL.md`) loading `agents/review.md` and `skills/finish-review/SKILL.md`.
5. **Zero Local Account Pollution**:
   - Never modify `~/.gitconfig`, macOS Keychain, `gh auth`, or `~/.ssh`. Use `github-anstongao` MCP for remote GitHub access and `gdrive` CLI for Drive access.

## Progressive Loading Map
- Always load first: `VERSION`, `routes.json`, `agents/studio-director.md`.
- Per-role loading: consult `routes.json -> pipelines[task][role]` and load ONLY the active `agents/<role>.md` and `skills/<skill>/SKILL.md`.
- Poster proofing & composition tools: `tools/visual_proof.py` (160px blind-check, 360px check, 3-up board), `tools/qr_verify.py` (QR decode & quiet-zone check), `tools/raster.py` (lossless RGBA envelope composition).
- Video pipeline guide & tools: `platform/VIDEO_PIPELINE_V8.md` and `tools/video_roughcut.py` (ffmpeg A/B/C roughcut & mute-frame checker).
- Independent QA protocol: `platform/QA_SUBAGENT_PROTOCOL.md`.
- Drive storage & backup policy: `STORAGE_POLICY_DRIVE.md`.
