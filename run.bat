@echo off
chcp 65001 > nul
cd /d "%~dp0"

echo.
echo  [ 뉴스 요약 챗봇 ] 서버를 켜는 중...
echo.

REM 새 창에서 반드시 이 폴더로 이동한 뒤 서버 실행 (python / py 둘 다 시도)
start "뉴스 챗봇 서버" cmd /k "cd /d ""%~dp0"" && (python app.py 2>nul || py app.py)"

timeout /t 4 /nobreak > nul

start http://127.0.0.1:5000

echo.
echo  브라우저가 열렸어요. 주제를 입력하고 [뉴스 가져오기]를 눌러 보세요.
echo.
echo  ★ 서버를 끄려면 "뉴스 챗봇 서버" 창을 닫으세요.
echo.
pause
