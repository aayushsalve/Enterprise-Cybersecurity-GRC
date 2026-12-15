# Dashboard Architecture

```mermaid
flowchart LR
    A[Phase 1-10 CSV YAML Markdown] --> B[Dataset Registry]
    B --> C[Safe Cached Data Loader]
    C --> D[Normalizer and Validator]
    D --> E[Metrics and Domain Engines]
    E --> F[Components and Plotly Views]
    E --> G[Reporting Engine]
    F --> H[Streamlit App]
    G --> I[PDF XLSX CSV JSON Markdown]
```

## Layers

- **Data access:** `dashboard/core/data_loader.py` resolves only project-relative paths, caches by mtime/size, loads CSV with Pandas and YAML with `safe_load`.
- **Registry:** `data_registry.py` records the primary identifiers, schemas, relationships, and modules for core datasets and auto-discovers remaining CSVs.
- **Normalization/validation:** `data_normalizer.py` and `data_validator.py` parse dates/numbers, detect duplicate IDs, missing columns, invalid dates, and foreign-key issues.
- **Metrics/domain engines:** risk, compliance, audit, vendor, incident, continuity, and DR engines reuse prior-phase calculators where possible.
- **Visualization:** shared components provide metric cards, charts, tables, downloads, filters, heatmaps, and status notices.
- **Presentation:** a single Streamlit entry point maps 17 named pages to view modules.
- **Reporting:** one engine serves both Streamlit and command-line generation.
- **Scripts:** consolidated validation, health check, summary, CLI reporting, and local startup.

## Security Architecture

```mermaid
flowchart TD
    U[Local User] --> S[Streamlit 127.0.0.1]
    S --> P[Workspace Path Guard]
    P --> R[Read-only Source Data]
    S --> V[Schema and Reference Validator]
    S --> X[Safe Export Engine]
    X --> O[Controlled reports/generated]
```

Controls include path containment, filename sanitization, formula-injection protection, controlled output paths, safe YAML loading, no shell/eval from user input, no arbitrary filesystem browser, and rotating logs without evidence content.

## Limitations

Production use would require authenticated identity, role-based authorization, protected database/object storage, encrypted secrets, audit trail, deployment hardening, dependency scanning, threat modeling, accessibility review, and application-security testing.
