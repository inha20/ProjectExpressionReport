@echo off
chcp 65001 >nul
echo ====================================
echo   ProjectExpressionReport 설치
echo ====================================
echo.

REM Python 설치 확인
python --version >nul 2>&1
if errorlevel 1 (
    echo [오류] Python이 설치되어 있지 않습니다.
    echo.
    echo 아래 링크에서 Python을 다운로드하세요:
    echo   https://www.python.org/downloads/
    echo.
    echo 설치 시 "Add Python to PATH" 체크를 반드시 하세요!
    echo.
    pause
    exit /b 1
)

echo [1/2] Python 확인 완료
python --version
echo.

echo [2/2] 필요한 라이브러리 설치 중...
pip install -r requirements.txt
echo.

if errorlevel 1 (
    echo [오류] 라이브러리 설치에 실패했습니다.
    echo pip가 설치되어 있는지 확인해 주세요.
    pause
    exit /b 1
)

echo ====================================
echo   설치 완료!
echo ====================================
echo.
echo 실행하려면 run.bat 을 더블클릭 하세요.
echo.
pause
