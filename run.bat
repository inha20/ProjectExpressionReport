@echo off
chcp 65001 >nul
echo ====================================
echo   ProjectExpressionReport 실행
echo ====================================
echo.
echo 브라우저에서 자동으로 열립니다.
echo 종료하려면 이 창에서 Ctrl+C 를 누르세요.
echo.
streamlit run app.py
pause
