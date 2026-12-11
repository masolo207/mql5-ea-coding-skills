# Skill evaluation protocol

cases.json contains one adversarial scenario per v3/v4 workflow skill with expected behavior. These are authored regression prompts, **not executed model evaluations**.

For each case use the same model/version/settings and source context:
1. Baseline: run prompt without skill; save complete response.
2. Treatment: run same prompt with matching SKILL.md; save response.
3. Blind-score each response against required_behavior, concrete evidence, scope fidelity and no invented tests. Include negative controls and repeated trials.
4. Record model, date, run IDs, scores, failures and remediation. A structural lint pass does not demonstrate improved agent behavior.

For code-generating cases additionally compile actual MQL5 with MetaEditor and run relevant native fixtures. Record logs and build. Never fabricate results.

For native ML, additionally score temporal cutoff and prefix invariance, delayed-label replay, baseline/observation parity, reproducibility, numerical fixtures and test-agent isolation. See docs/native-ml-workflows.md. No authored case implies a passing run.
