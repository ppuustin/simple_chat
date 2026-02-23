
:: -------------------------------------------------------------

set pyv=%~dp0\venv\Scripts
set py=%pyv%\python.exe

set exe="%~dp0\utils.py"

set AZURE_OPENAI_API_KEY=xxx
set AZURE_OPENAI_ENDPOINT=xxx
set AZURE_OPENAI_DEPLOYMENT=xxx
set AZURE_OPENAI_VERSION=xxx

set AZURE_EMBEDDING_VERSION=xxx
set AZURE_EMBEDDING_DEPLOYMENT=xxx

:: %py% %exe% && ( pause ) || ( pause )
%pyv%\streamlit run app.py && ( pause ) || ( pause )
