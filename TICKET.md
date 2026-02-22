# FINSERV-4153: Investigate scheduled jobs running at wrong times

**Status:** In Progress · **Priority:** High
**Sprint:** Sprint 26 · **Story Points:** 8
**Reporter:** Kavitha Rao (Operations Lead) · **Assignee:** You (Intern)
**Labels:** `backend`, `python`, `scheduler`, `investigation`
**Task Type:** Code Debugging

---

## Description

Scheduled batch jobs are running at unexpected times. The midnight reconciliation job sometimes runs at 11pm, and retry delays seem to be ignored.

**DEBUGGING task — no hint comments.**

## Symptoms

- Reconciliation job scheduled for 00:00 UTC runs at 23:00 UTC consistently
- Failed jobs should retry with exponential backoff (1s, 2s, 4s, 8s) but retry immediately
- Jobs that exceed max retries are not moved to failed queue

## Acceptance Criteria

- [ ] Root cause found and fixed
- [ ] All unit tests pass
