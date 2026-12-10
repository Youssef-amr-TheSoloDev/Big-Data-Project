---
### Issue #1: Problem Formulation & Dataset Acquisition
**1. Purpose:** 
Define the real-world problem statement, select and acquire a qualifying dataset (≥ 500,000 records or ≥ 200 MB), and document the data source, schema, and licensing for the project.

**2. Functional Requirements:**
- Document the real-world problem being solved (placeholder: "[Insert Problem Here]").
- Identify and acquire at least one dataset meeting the minimum size constraint (500k records or 200 MB).
- Record dataset metadata: source URL, download date, record count, file size, format (CSV/Parquet/JSON), and column schema.
- Verify dataset readability using Python/PySpark before proceeding to ingestion.

**3. Technical & Data Requirements:**
- Python 3.x, pandas or PySpark for schema inspection.
- Dataset must be ≥ 500,000 records OR ≥ 200 MB.
- Store raw dataset in `data/raw/`.
- Record metadata in `docs/` or `README.md`.

**4. Acceptance Criteria & Deliverables:**
- Raw dataset file(s) placed in `data/raw/` (not committed to Git if > 200 MB; document download instructions instead).
- `DATASET_METADATA.md` committed with source, record count, size, format, and schema.
- Problem statement documented in `README.md` Section 2.
- Terminal logs of dataset download/inspection saved in `logs/terminal/`.
