#!/usr/bin/env bash

# Serverless mode - no UI, only API
export TCMALLOC="$(ldconfig -p | grep -Po 'libtcmalloc.so.\d' | head -n 1)"
export LD_PRELOAD="${TCMALLOC}"

echo "🔥 SERVERLESS MODE - Running API Handler"

# Install required packages
pip install runpod requests

# Jalankan handler (proses utama)
exec python3 /handler.py
EOF

chmod +x start-serverless.sh
