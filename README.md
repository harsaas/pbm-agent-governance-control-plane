# Governed PBM Agent

A read-only prior authorization assistant that checks simulated formulary and
clinical-note data. The clinical-note tool redacts detected identifiers with
Microsoft Presidio before returning the note to the model.

## Setup (Windows)

Use Python 3.10 or newer:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m spacy download en_core_web_lg
```

Sentience Governor reads role bindings from `%USERPROFILE%\.sentience\resolution.yaml`,
not from `SENTIENCE_HOME`. If you do not already have a Sentience resolution
file, install this project's bindings and profiles once:

```powershell
New-Item -ItemType Directory -Force "$HOME\.sentience\profiles" | Out-Null
Copy-Item governance\resolution.yaml "$HOME\.sentience\resolution.yaml"
Copy-Item governance\profiles\*.yaml "$HOME\.sentience\profiles\"
```

Do not overwrite existing Sentience configuration without reviewing it first.

Set an OpenAI API key in the current PowerShell session:

```powershell
$env:OPENAI_API_KEY = "your-api-key"
```

Alternatively, place `OPENAI_API_KEY=...` in a local `.env` file at the
repository root. Both entrypoints load that file automatically.

## Run

Run the interactive dashboard from the repository root so the relative
governance directory resolves:

```powershell
python -m streamlit run src/app.py
```

Use the sidebar to select a runtime role and click **Execute Governed Run**.
The default model is `openai:gpt-4o`; the dashboard needs a valid API key in
`OPENAI_API_KEY` to execute an agent run. You can also run the agent in the
terminal without the dashboard:

```powershell
python src/run_pbm_agent.py
```

Both entrypoints supply only the formulary and clinical-note read tools. The
write-capable memory and payout tools are not exposed. Governance profiles are
resolved from `governance/resolution.yaml`.

The included tool data and claim response are demonstrations, not production
PBM or clinical systems. PHI redaction is detection-based and should not be
treated as a substitute for appropriate privacy controls or a compliance
review.
