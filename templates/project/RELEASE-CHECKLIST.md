# Release Checklist

## Product
- [ ] Core user flow passes
- [ ] Required admin flow passes
- [ ] No production path depends on fake data

## Backend
- [ ] Production build passes
- [ ] Authentication and authorization pass
- [ ] Validation and error handling pass

## Frontend
- [ ] Production build and type checks pass
- [ ] Loading, empty, and error states are verified
- [ ] No critical console errors

## Database
- [ ] Migrations are ordered and tested
- [ ] Backup exists
- [ ] Destructive changes are reviewed

## Infrastructure
- [ ] Environment variables and secrets are present
- [ ] Domain and HTTPS work
- [ ] Health checks and logs work
- [ ] Rollback procedure is documented and tested

## Final verification
- [ ] Smoke tests pass
- [ ] P0 and P1 release issues are closed
- [ ] Release owner approves deployment
