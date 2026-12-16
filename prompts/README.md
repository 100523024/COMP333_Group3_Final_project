# Prompt and response evidence

Store each stage as `stage/model/`, with exact user prompts, full public model
responses, model/version, execution date, checks and human decisions. Do not
include system/developer instructions, private reasoning or credentials.

Current records:

- [Preparation / GPT-6](02_data_preparation/gpt-6-astra/): initial request and
  superseded response, source correction, prediction-timing choice, and complete
  public responses for the website-based redo. Machine-specific repository links
  were normalized to public GitHub links, as documented in each record.
- [Decision and validation log](02_data_preparation/gpt-6-astra/decisions_and_validation.md).

The recorded model ID is `gpt-6-astra` (GPT-6 in Codex). The cloning turn used
another model identifier but is repository setup, not a second-LLM pipeline
comparison; it does not satisfy the two-LLM requirement.

For the second model, save the actual model name/version shown by the service.
Ask it about the dataset in a fresh conversation BEFORE showing data details if
performing the awareness check. Save what happened; do not invent a blind test.
Then ask the same stage questions or request a critique, and record actual changes.

Template for every stage:

1. Prompt and full response.
2. Recommendation/code produced.
3. Checks actually run and evidence paths.
4. Human accepted/rejected/changed decisions and reasons.
5. Measured effect against the stated baseline, or explicitly not yet measured.
