# Dashboard Security Architecture

## Trust Boundaries

- User/browser to local Streamlit process.
- Streamlit views to project CSV/YAML/Markdown data.
- Report generation to controlled `reports/generated`.
- Local CLI subprocesses to fixed internal Python validators/tools.

## Controls

- Workspace path containment.
- Read-only source loading.
- `yaml.safe_load`.
- Schema and foreign-key validation.
- Filename sanitization.
- Formula-injection escaping.
- Controlled report paths.
- No user-controlled shell, `eval`, or `exec`.
- Rotating local logs without evidence content.
- 127.0.0.1 local binding.

## Threats and Limitations

| Threat | Current response | Limitation |
| --- | --- | --- |
| Path traversal | Resolve and contain under root | Not an access-control boundary |
| Unsafe YAML | Safe loader | Only trusted workspace configuration |
| Spreadsheet injection | Prefix dangerous strings | Review formulas after export |
| Oversized input | Bounded UI records and local files | No formal per-file resource limits |
| Public exposure | Local 127.0.0.1 default | No production auth/RBAC/TLS |
| Secret leakage | Gitignore, detect-secrets, logging limits | No runtime secret vault |
| Dependency vulnerability | pip-audit and controlled ranges | Point-in-time result only |

## Future Production Controls

Authentication, RBAC, multi-user authorization, PostgreSQL, migrations, encryption at rest, TLS, centralized audit logs, secret manager, secure hosting, backups, rate limits and independent penetration/security testing.
