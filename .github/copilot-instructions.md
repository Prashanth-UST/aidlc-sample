# Review guidelines: aidlc-sample

## Priorities
1. Lending rules in docs/requirements.md (R1 to R5) must not be broken.
2. Errors must never be silently swallowed. Raise LendingError or let the exception propagate.
3. Every behaviour change needs a unit test in tests/.

## Style
- Keep domain rules as named constants, not inline numbers.
- Use LendingError for all rule violations.

## When reviewing
- Point out any missing test for a new public method.
- Flag any change that bypasses the loan limit or the one-loan-per-book rule.

## Feature workflow
Every new feature or change follows this order: planner, then implementer, then reviewer. Do not start implementation without a planner-approved task that has a T-number and an R-number.