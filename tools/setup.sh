#!/bin/sh
# One-time setup for a fresh workspace: drawing, video and voice tools.
set -e
pip install -q --break-system-packages cairocffi kokoro-onnx soundfile numpy pillow praat-parselmouth
mkdir -p ~/.kokoro && cd ~/.kokoro
[ -f kokoro-v1.0.int8.onnx ] || curl -sSL -o kokoro-v1.0.int8.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.int8.onnx
[ -f voices-v1.0.bin ] || curl -sSL -o voices-v1.0.bin https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
# 3D: three.js (Playwright + Chromium are preinstalled in the workspace)
mkdir -p ~/.kit3d && cd ~/.kit3d && { [ -d node_modules/three ] || npm install --prefix . --no-save three@0.170.0 >/dev/null; }
which ffmpeg >/dev/null && echo "setup ok"
