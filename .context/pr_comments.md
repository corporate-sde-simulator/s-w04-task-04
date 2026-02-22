# PR Review - Scheduled job retry with backoff (by Vikram Singh)

## Reviewer: Neha Sharma
---

**Overall:** Good foundation but critical bugs need fixing before merge.

### `jobScheduler.py`

> **Bug #1:** Retry delay is calculated as baseDelay times attempt but attempt starts at 0 so first retry is instant
> This is the higher priority fix. Check the logic carefully and compare against the design doc.

### `retryPolicy.py`

> **Bug #2:** Max retries check uses wrong comparison so jobs retry one extra time beyond the limit
> This is more subtle but will cause issues in production. Make sure to add a test case for this.

---

**Vikram Singh**
> Acknowledged. I have documented the issues for whoever picks this up.
