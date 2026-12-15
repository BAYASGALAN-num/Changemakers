# Changemakers Socratic AI V2
FastAPI + OpenRouter + SQLite, optional Supabase mirror. Separate replacement MVP, not a patch to the original Node.js repository.

## Windows
Python 3.11+; extract ZIP; open PowerShell in project folder.
```
py -m pip install -r requirements.txt
py -m uvicorn app:app --host 127.0.0.1 --port 8000
```
Open http://127.0.0.1:8000. Demo is deterministic, not an LLM. For live AI copy `.env.example` to `.env`, set OPENROUTER_API_KEY and APP_ACCESS_CODE, and verify model IDs in OpenRouter. Never commit `.env`. Restart server. Rotate any previously exposed keys.

## Render
Upload extracted files preserving folders to a new repository or branch. Python Web Service. Build: `pip install -r requirements.txt`. Start: `uvicorn app:app --host 0.0.0.0 --port $PORT`. Set environment variables as above. SQLite on free Render is ephemeral. Optional Supabase: run supabase.sql in SQL editor and configure SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY server-side. Supabase mirrors consented sessions only; reading sessions remains local. Access code is not individual authentication. Do not expose paid inference publicly without access control.

## Data role
`data/practice.json`: original practice problems, not official EEC items. `data/knowledge.json`: guidance notes with provenance; team review required. `data/classifier_train.json`: small hand-labelled training examples, multinomial naive Bayes with math pattern override. Retrieval is lexical ranking, not vector embeddings. `data/evaluation.csv` and `data/injection_tests.csv`: evaluation templates, not completed evaluations. No full MMLU or MathDial dataset imported. Review source records and licenses before expanding; collect official EEC tasks separately with year, page, question number, URL, reviewer. No student personal data should be entered. Local chat storage is not opt-in; consent controls remote mirror only.

## Test
`python -m pytest -q` — five local tests. Live API, Supabase, browser interaction, real student evaluation, and classifier accuracy not independently verified. Prompt and regex guards cannot guarantee zero answer leakage.
