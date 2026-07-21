# Current Task

- Task ID: T-014
- Task name: Complete public media submission vertical slice
- Status: IN_PROGRESS
- Milestone: M3
- Started: 2026-07-21

## Objective

Allow an authenticated creator to create a public media record, upload its asset to object storage, and submit it for review.

## Included scope

- PostgreSQL migration for media and asset metadata
- Backend create/upload/submit endpoints
- Object-storage upload integration
- Backend tests
- Vue submission page and integration

## Excluded scope

- Administrator approval
- Homepage publication
- Search and recommendation
- Video transcoding

## Acceptance criteria

- [ ] Creator can save a draft
- [ ] Asset upload metadata is persisted
- [ ] Public submission enters PENDING_REVIEW
- [ ] Private media bypasses public review only when specified by requirements
- [ ] Backend tests and frontend production build pass

## Next action

Write the failing backend test for draft creation.
