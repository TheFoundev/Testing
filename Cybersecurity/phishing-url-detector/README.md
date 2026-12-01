# Phishing URL Detector (lexical demonstration)

## Purpose and actual scope
This project demonstrates a small supervised classifier over URL-string features. `feature_extraction.py` derives twelve deterministic lexical/URL-structure values. `model.py` reads the bundled CSV, creates a holdout split, trains LogisticRegression, and saves a joblib artifact. `app.py` provides a form, a health endpoint, and a JSON classification endpoint.

The bundled `dataset.csv` has only six records. It is a teaching fixture, not a representative dataset. No measured accuracy is claimed here. The app does not fetch the submitted URL, perform DNS/WHOIS/TLS checks, compare model families, or provide a reliable safety verdict. A “legitimate-like” prediction does not establish that a site is safe.

## Requirements and setup
Use Python 3.10 or newer. Create and activate a virtual environment, then install `requirements.txt`.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python model.py
python app.py
```

Open `http://127.0.0.1:5000`. The training step creates ignored local file `model.joblib`; the application returns 503/not-ready until a model exists. Set `PHISHING_MODEL_PATH` to use another local artifact.

## Architecture
`feature_extraction.py` validates HTTP(S) URLs and calculates features without network access. `model.py` validates CSV labels, splits data, trains and serializes the estimator. `app.py` lazily loads the artifact, handles browser form and `/api/check`, and returns validation/model errors. Jinja escapes rendered values.

## Testing
The repository originally contained no tests. The revised feature, training, and route tests should be run with `python -m unittest discover -s tests -v` if present. Test outcomes must be recorded only after actually running them. A tiny holdout from six examples cannot support a generalization claim.

## Security and limitations
Keep this service on localhost. Do not upload sensitive URLs. A submitted URL is parsed locally and never requested by this application. Joblib/pickle-based artifacts can execute code when loaded; only load artifacts you trained or otherwise trust. Do not expose this unauthenticated demonstration as a public service.

## Troubleshooting
- Missing model: install dependencies and run `python model.py` from this folder.
- Invalid URL: enter an HTTP(S) URL with a hostname; the parser allows a missing scheme by treating it as HTTP.
- Import errors: activate the environment and install the requirements.
- Unexpected prediction: inspect the twelve feature values and the tiny, illustrative training CSV; do not interpret output as a verified security result.

## Expected outcome and further learning
You should be able to trace URL text into numeric features, train a basic binary classifier, serve a local prediction, and explain why the model is not suitable for operational phishing decisions. Further work can compare models using a realistic, licensed, independently split dataset and add carefully isolated, opt-in reputation lookups.
