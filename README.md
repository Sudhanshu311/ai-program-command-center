# ai-program-command-center | Nexus AI Program Command Center

**What this is:** companion learning repository for *Program Management, Amplified by AI: A Journey to Mastery*.

**Who it is for:** experienced program/project/delivery practitioners learning AI-assisted building, not PM fundamentals.

## Quick start
Open in Cursor, read AGENTS.md, create a Python 3.11-3.13 virtual environment, install `requirements.txt`, run `python -m pytest`, then `python -m streamlit run app/main.py`.

## Chapter index
See CHAPTERS.md. Proposed tags and ZIP URLs are not live until a chapter release is approved and published.

## Licensing
Code: MIT (LICENSE). Synthetic data: intended CC BY 4.0, pending data license notice. Manuscript and original book prose are not licensed for reuse by this repository.

## Support
Use issue templates for defects and documentation errata; Discussions may be enabled for general questions. No guaranteed support SLA. Report security concerns privately per SECURITY.md.

## Publication status
Phase 3.3 v1.2 local integration scaffold, preserving the Phase 3.2 functional starter. Local scaffold only. No GitHub repository, tags, signed releases, or CI execution is claimed.

## Create the GitHub repository
1. Create an empty GitHub repository named `ai-program-command-center` (do not initialize with a README or license).
2. Extract this ZIP, open a terminal inside the `ai-program-command-center` folder, and run:

```bash
git init -b main
git add .
git commit -m "Initialize Nexus companion repository v1.2"
git remote add origin https://github.com/YOUR-USERNAME/ai-program-command-center.git
git push -u origin main
```

3. Replace `YOUR-USERNAME` with your GitHub account or organization. Configure the `chapter-release-approval` environment before running the release candidate workflow. The release workflow validates but does not publish or sign tags automatically.
