# ICD/CPT Validator + Cost Estimator (ClinicIQ)

Flask app that validates ICD-10 and CPT inputs and supports basic cost estimation workflows using reference tables.

## Features
- ICD-10 / CPT validation
- Cost lookup / estimation from local reference tables
- Simple HTML UI (Flask templates)

## Project Structure
- `app/` Flask application code (routes, forms, app factory)
- `templates/` HTML templates
- `data/` local datasets (gitignored)
- `sample_data/` small example datasets (safe to commit)

## Run locally
1. Create env: `python -m venv .venv && source .venv/bin/activate`
2. Install: `pip install -r requirements.txt`
3. Start: `python run.py`