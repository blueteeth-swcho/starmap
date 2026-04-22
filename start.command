#!/bin/bash

# 현재 스크립트가 있는 디렉토리로 이동
cd "$(dirname "$0")"

echo "🌟 3D Star Map 서버를 시작합니다..."
echo "📍 접속 주소: http://localhost:9999"
echo "------------------------------------------"
echo "종료하려면 이 터미널 창을 닫으세요."

# 1초 후 브라우저 자동 열기
(sleep 1 && open "http://localhost:9999") &

# 파이썬 웹 서버 실행
python3 -m http.server 9999
