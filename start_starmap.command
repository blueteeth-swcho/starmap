#!/bin/bash

# 3D Star Map 서버 실행 스크립트
# 더블클릭으로 실행하세요!

cd "$(dirname "$0")"

echo "🌟 3D Star Map 서버를 시작합니다..."
echo "📍 http://localhost:8080"
echo ""
echo "종료하려면 이 창을 닫으세요."
echo "=========================================="

# 브라우저 자동 열기 (1초 후)
(sleep 1 && open "http://localhost:8080") &

# 서버 실행
python3 -m http.server 8080





