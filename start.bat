@echo off
echo 🌟 Starting 3D Star Map Server...
echo 📍 URL: http://localhost:9999
echo ------------------------------------------
start http://localhost:9999
python -m http.server 9999
pause
