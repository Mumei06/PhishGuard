@echo off
chcp 65001 >nul
title PhishGuard
cd /d "%~dp0"

echo ==========================================
echo            PHISHGUARD LAUNCHER
echo ==========================================
echo.

REM Moi truong ao dat o duong dan NGAN de tranh loi Windows gioi han 260 ky tu
set "VENV_DIR=%LOCALAPPDATA%\PhishGuard\venv"
set "VENV_PY=%VENV_DIR%\Scripts\python.exe"

REM --- 1. Tim Python ---
set "PY="
where py >nul 2>nul && set "PY=py -3"
if not defined PY (
    where python >nul 2>nul && set "PY=python"
)
if not defined PY (
    echo [LOI] Khong tim thay Python. Hay cai Python 3.12 tai https://www.python.org/downloads/
    echo       Nho tick "Add Python to PATH" khi cai dat.
    pause
    exit /b 1
)

REM --- 2. Kiem tra / tao moi truong ao ---
if exist "%VENV_PY%" (
    "%VENV_PY%" -c "import sys" >nul 2>nul
    if errorlevel 1 (
        echo [!] Moi truong ao bi hong. Dang xoa va tao lai ...
        rmdir /s /q "%VENV_DIR%"
    )
)

if not exist "%VENV_PY%" (
    echo [1/3] Dang tao moi truong ao tai %VENV_DIR% ...
    %PY% -m venv "%VENV_DIR%"
    if errorlevel 1 (
        echo [LOI] Khong tao duoc moi truong ao. Kiem tra lai cai dat Python.
        pause
        exit /b 1
    )
) else (
    echo [1/3] Da co moi truong ao
)

REM --- 3. Cai thu vien neu con thieu ---
"%VENV_PY%" -c "import flask, pandas, sklearn, joblib, shap" >nul 2>nul
if errorlevel 1 (
    echo [2/3] Dang cai thu vien ^(lan dau co the mat vai phut^) ...
    "%VENV_PY%" -m pip install --upgrade pip
    if exist "requirements.txt" (
        "%VENV_PY%" -m pip install -r requirements.txt
    ) else (
        echo [!] Khong thay requirements.txt, cai truc tiep cac thu vien can thiet ...
        "%VENV_PY%" -m pip install flask==3.1.3 pandas==3.1.0 scikit-learn==1.9.1 joblib==1.6.0 shap==0.54.1
    )
    if errorlevel 1 (
        echo [LOI] Cai thu vien that bai. Kiem tra ket noi mang roi chay lai.
        pause
        exit /b 1
    )
) else (
    echo [2/3] Thu vien da day du
)

REM --- 4. Kiem tra file mo hinh ---
if not exist "models\random_forest_v4.joblib" (
    echo [LOI] Thieu file models\random_forest_v4.joblib
    echo       Hay giu nguyen cau truc thu muc cua du an.
    pause
    exit /b 1
)

REM --- 5. Mo trinh duyet sau vai giay, roi chay server ---
echo [3/3] Dang khoi dong PhishGuard tai http://127.0.0.1:5000
echo       Nhan Ctrl+C de dung server.
echo.
start "" /b cmd /c "timeout /t 6 /nobreak >nul & start "" http://127.0.0.1:5000"

"%VENV_PY%" app.py

echo.
echo PhishGuard da dung.
pause
