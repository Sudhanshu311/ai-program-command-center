# Chapter release process (author-controlled)

1. Work in `chapter-XX-draft` feature branches and open PR to `develop`.
2. Fast PR CI: Ubuntu + Python 3.12. Review code, data, security and docs.
3. Create a release candidate from reviewed `develop` commit. Run full 3 OS x 3 Python matrix and all applicable data/golden/smoke/security/docs gates.
4. Obtain explicit author release approval; automated green status is not approval.
5. Promote the approved commit to `main` (fast-forward only). Do not tag a different commit.
6. Create an **annotated signed tag** `chXX-{start|reference}-vX.Y.Z` on `main` with author-controlled GPG key; publish public verification key before first release.
7. Generate and validate release manifest, `full.zip`, and cleaned `reader.zip`; attach to GitHub Release with notes. Update CHAPTERS.md in the approved release commit.
8. Preserve published tags. Corrections use new tags. Quarterly prune merged draft branches. Record compatibility advisories on older release pages.

**Automation boundary:** `release-chapter.yml` below is a guarded preparation workflow. It does not auto-push `main`, sign tags, or publish without separately configured approval credentials and policy.

Regression gate: all Phase 3.2 functional tests plus repository checks must pass before promotion.
