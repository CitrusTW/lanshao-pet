@echo off
setlocal
cd /d "%~dp0" || exit /b 1
if not exist "%SystemRoot%\Microsoft.NET\Framework64\v4.0.30319\csc.exe" (
  echo Install .NET Framework 4.8 on 64-bit Windows.
  exit /b 1
)
if /i "%~1"=="--check" goto standalone
if /i "%~1"=="--preview" goto standalone
where dsh >nul 2>nul
if errorlevel 1 goto fallback
call dsh web --patch "%CD%\local.patch.yml" %*
exit /b %errorlevel%
:fallback
where npx >nul 2>nul || (echo Install Node.js with npm first. & exit /b 1)
call npx --package=node@24.22.3 --package=@deepseek-ai/dsh@0.3.0-rc.4 dsh web --patch "%CD%\local.patch.yml" %*
exit /b %errorlevel%
:standalone
node windows.js %1
exit /b %errorlevel%
