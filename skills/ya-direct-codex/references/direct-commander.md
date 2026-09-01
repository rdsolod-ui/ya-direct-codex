# Direct Commander

Direct Commander is useful for inspection and bulk editing, but the desktop
copy and server state can diverge. Make synchronization boundaries explicit.

## Safe bulk workflow

1. Confirm the correct login/client context.
2. Receive the latest data from the server for every object type in scope.
3. Export or otherwise preserve the pre-change state.
4. Filter and count the exact selection; inspect a representative sample.
5. Make one logical batch at a time and review validation warnings.
6. Compare the edited object count and key fields with the approved change set.
7. Send only the intended objects to the server.
8. Review transmission errors and moderation states per object.
9. Receive fresh server data and compare post-state with the intended diff.

Do not assume a local edit has reached the server. Do not click "receive all"
or "send all" as a generic fix when unsent work or concurrent edits may exist.

## Imports and exports

- Preserve the original file, encoding, delimiter, headers and ID columns.
- Identify whether rows create objects or update existing objects.
- Detect duplicate campaigns/groups/ads and ambiguous names before import.
- Validate URLs, UTM templates, region IDs, schedules, bids, budgets, negative
  keywords and text/asset limits against current rules.
- Test a bounded batch before a large import.
- Keep an object mapping and rejected-row log without secrets or personal data.

## Concurrent work

Establish a maintenance window or ownership rule when multiple operators or
API jobs can change the same account. Re-download immediately before sending
high-risk changes. If the server changed unexpectedly, stop and rebase the
change set rather than overwriting it.

## Rollback

Rollback must be a reviewed reverse change set, not an assumption that an old
spreadsheet can be imported safely. Verify object IDs, current types,
moderation implications and dependencies before rollback, then synchronize and
confirm server state.
