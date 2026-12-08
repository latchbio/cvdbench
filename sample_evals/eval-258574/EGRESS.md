# Agent egress notes (Harbor)

## harbor-allowlist (this task)
Multistep evals run with the internet blocked on the Latch platform. This task
follows Harbor's recommended phase split:
- `[environment] network_mode = "public"` so `agent.setup()` can install CLIs
- `[agent] network_mode = "allowlist"` restricts `agent.run()` to model API hosts
- `[verifier.environment] network_mode = "allowlist"`: the verifier calls an LLM
  judge for the rubric, so it reaches the same model API hosts and nothing else

Requires Docker nftables FIB (`CONFIG_NFT_FIB_INET`) or another provider with
network policy support (OrbStack/Linux, Modal, E2B, …). **Docker Desktop
macOS typically rejects `allowlist`.** For a local Desktop smoke test, change the
three network modes to `public`; use OrbStack/Linux for real isolation.

## Rubric judge
The last step's verifier grades the rubric with the eval's judge model
(`anthropic/claude-sonnet-5`), reading `ANTHROPIC_API_KEY` from `[verifier.env]`.
Harbor fills it from the environment of the `harbor run` process. To use another
judge, set `RUBRIC_JUDGE_MODEL` (for example `openai/gpt-5`) and that provider's
key (`OPENAI_API_KEY` or `GEMINI_API_KEY`).

## Claude Code
Disable server-side web tools (`WebSearch` / `WebFetch`) so they cannot bypass
the sandbox allowlist.

## Codex
With Harbor allowlist, dial `api.openai.com` directly (do **not** set HTTP_PROXY).
