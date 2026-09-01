# Change control and publication safety

## Authorization boundary

Diagnosis, research and a proposed change set do not authorize execution.
Require explicit approval for the exact advertiser/login and objects before:

- creating, publishing, stopping, resuming, archiving or deleting campaigns;
- changing budgets, bids, adjustments, strategy, payment model or goals;
- uploading ads/assets, changing targeting or submitting moderation-sensitive
  content;
- importing offline conversions or personal identifiers;
- enabling an automated API job or scheduled mutation.

Passwords and one-time codes belong in the provider UI. Never ask the user to
paste secrets into chat or commit them.

## Preflight

- Resolve the exact account and effective role.
- Re-read the live state and compare it with the approved proposal.
- Export the affected objects and record snapshot time and format.
- Check concurrent editors, experiments, learning state, moderation and funds.
- Define batch size, success criteria, stop condition and rollback owner.
- Validate tracking and landing pages before sending new traffic.

If the live state or object count differs materially from approval, stop and
request renewed direction.

## Execution

- Apply the smallest coherent batch.
- Keep object IDs and before/after values.
- Capture partial failures and warnings.
- Do not compensate for a failed write by changing unrelated objects.
- Stop if account context, authorization, object count or expected invariant
  changes.

## Postflight

- Re-read server state and moderation/serving status.
- Test destination URLs and tracking preservation.
- Confirm budget, strategy, schedule, regions, targeting and exclusions.
- Monitor spend, delivery, primary conversion freshness and error signals.
- Respect the strategy's current documented learning/evaluation window before
  drawing conclusions.

## Rollback

Rollback must restore the approved business state, not merely reverse a text
diff. Identify which operations are reversible, which recreate objects or
trigger moderation/learning, and which data cannot be deleted. Execute rollback
only with the same account, authorization and postflight controls.

## Public artifacts

Before publishing code, examples or reports, scan for tokens, cookies, client
logins, account/organization IDs, campaign IDs tied to a real advertiser,
personal data, private URLs, exported reports and internal business metrics.
Use synthetic examples and placeholders.
