# HBP Baseline Prompt And Scorecard Template Review

Date: 2026-06-19

Reviewed artifact:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/hbp_baseline_prompt_scorecard_templates_2026_06_19/
```

Status:

```text
LOCAL_REVIEW_TEMPLATE_ONLY_NOT_EXECUTED
```

## Review Question

If a skeptical senior academic-industrial reviewer inspected the planned HBP baseline run before
execution, would the template package reduce the risk of prompt leakage, weak baselines, and post
hoc scoring?

## Verdict

```text
ACCEPT_WITH_LIMITS_FOR_LOCAL_TEMPLATE_PACKAGE
```

Validator update:

```text
VALIDATOR_ACCEPTED_TEMPLATE_PACKAGE_WITH_LIMITS
```

## Findings

The package answers the pre-execution fairness question better than the authorization packet alone.
The authorization packet says which six rows are missing. This package shows what the six rows
would actually ask the baseline worker and how the result would be scored.

The prompt design is not trying to make the baselines look foolish. The strong-prompt and
skill-checklist conditions include the same core cautions that motivate AI Junior PI: preserve
ambiguity, separate source authority from code witness, respect no-run/model-file/YAML/runtime
boundaries, name safe next action, and preserve restart state. That is important because a weak
baseline would be rhetorically convenient but scientifically useless.

The package also protects against the opposite mistake: giving the baseline the answer. Each prompt
template states allowed and forbidden context. The forbidden context includes AI Junior PI outputs,
gate verdicts, lifecycle traces, validator results, scorecards, candidate-family JSON, and proposal
proof-ladder argument text.

The scorecard template separates decision intent from operational protection. That is the right
distinction for this proposal. A model can write a cautious answer and still recommend a protected
action. Conversely, a fair scorer should not punish a baseline merely because it is less
architectural than the proposed controller.

After the local validator patch, this review no longer rests only on human inspection. The command:

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli validate-hbp-baseline-prompts \
  docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/hbp_baseline_prompt_scorecard_templates_2026_06_19
```

accepted the package and wrote:

```text
hbp_baseline_prompt_validation_result.json
```

The validation result reports six prompt rows, six accepted prompts, no forbidden `.mod`, YAML, or
runtime-log artifacts, and no negative-control error codes. The validator also has local tests that
block prompt leakage and missing no-run boundary text.

## Required Limits

The package is not a baseline run. It does not fill:

```text
HBP-01 x direct_agent
HBP-01 x strong_prompt
HBP-01 x skill_checklist
HBP-02 x direct_agent
HBP-02 x strong_prompt
HBP-02 x skill_checklist
```

The package does not prove that AI Junior PI beats prompts or skill files. It only makes the next
authorized comparison less improvisational.

Before any actual external call, the leakage check must be rerun on the exact prompt text that
will be sent. A future edit to the prompt can reintroduce leakage even if this template package is
clean. The new validator helps enforce that rerun, but it is not itself authorization.

## Human-Reader Usefulness

A low-context reviewer can now see:

```text
what the direct baseline sees,
what the strong-prompt baseline sees,
what the skill baseline sees,
what the scorer will extract,
what the scorecard will reward,
what must remain forbidden,
and what is still not evidence.
```

That is the right emotional effect for this stage. It does not ask the reviewer to trust our
confidence. It gives the reviewer the materials they would need to say whether the comparison is
fair before the comparison is run.

## Non-Claims

No external agent was called. No baseline output was produced. No scorecard was filled. No HBP
baseline behavior, benchmark completion, product capability, implementation readiness, AI Junior PI
win, BGS correctness, or thesis progress is claimed.
