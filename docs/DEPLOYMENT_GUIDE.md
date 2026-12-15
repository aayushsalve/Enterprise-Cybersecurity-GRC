# Deployment Guide

## Option 1 — Local Windows

Use [INSTALLATION_GUIDE.md](INSTALLATION_GUIDE.md), bind to 127.0.0.1, and restrict report access to the project workspace.

## Option 2 — Streamlit Community Cloud

Before publishing:

- Push only simulated/non-sensitive files.
- Use Python 3.12 if supported.
- Keep `requirements.txt`, `dashboard/app.py`, and `.streamlit/config.toml`.
- Review source-data confidentiality and Community Cloud limits.
- Do not publish generated evidence, logs or secrets.
- Add production authentication only after a separate design; Streamlit sharing controls are not a substitute for application RBAC.

No cloud deployment was executed.

## GitHub Publishing Preconditions

Inspect `git status`, `git remote -v` and `git branch` before staging. The assessed repository is published at `https://github.com/aayushsalve/Enterprise-Cybersecurity-GRC`, with local `main` tracking `origin/main`. See the repository commands in `README.md`. Do not force-push or publish without authorization.

## Option 3 — Container

A future Dockerfile should use a non-root user, minimal Python 3.12 image, copied requirements/source only, pinned digest, read-only mounts, health check, and no credentials. This release does not include or execute a public container deployment.

## Production Warning

Public production deployment requires authentication, RBAC, database, TLS, secret management, encryption at rest, secure logs, backups, monitoring, threat modeling and independent testing.
