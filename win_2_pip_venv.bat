set name=venv
set penv=%~dp0\%name%

set pyt="%penv%\Scripts\python.exe"
set pip="%penv%\Scripts\pip.exe"

set pkg=matplotlib

:: %pip% show %pkg% && ( pause ) || ( pause )
:: %pyt% -V  && ( pause ) || ( pause )

%pip% install -r "%~dp0\requirements.txt" && ( pause ) || ( pause )
:: %pip% install --no-deps %model%
:: %pip% uninstall %pkg%

:: %pip% install "pydantic<2" && ( pause ) || ( pause )

