#!/usr/bin/env bash
set -euo pipefail

PROJECT_DIR="/Volumes/320GB/Documents/Projects/nime/nime"
SDK_DIR="/Volumes/320GB/Documents/renpy-8.4.1-sdk"
TESTCASE="${1:-e2e_full_suite}"

if ! command -v docker >/dev/null 2>&1; then
    echo "Erro: Docker não encontrado no PATH." >&2
    exit 1
fi

if ! docker info >/dev/null 2>&1; then
    echo "Erro: Docker daemon não está ativo. Inicie o Docker Desktop (ou Colima) e tente novamente." >&2
    exit 1
fi

docker build --platform linux/amd64 -t nime-renpy-e2e -f "$PROJECT_DIR/e2e_sandbox/Dockerfile" "$PROJECT_DIR/e2e_sandbox"
docker run --rm --platform linux/amd64 \
    -v "$PROJECT_DIR:/nime" \
    -v "$SDK_DIR:/renpy-sdk:ro" \
    -e LIBGL_ALWAYS_SOFTWARE=1 \
    -e MESA_GL_VERSION_OVERRIDE=3.3 \
    -e SDL_AUDIODRIVER=dummy \
    -e XDG_RUNTIME_DIR=/tmp \
    nime-renpy-e2e \
    sh -c "rm -rf /tmp/nime_e2e_savedir /nime/game/saves/* && mkdir -p /tmp/nime_e2e_savedir; Xvfb :99 -screen 0 1280x720x24 +extension GLX >/dev/null 2>&1 & XPID=\$!; sleep 1; export DISPLAY=:99; timeout 90 /renpy-sdk/renpy.sh --savedir /tmp/nime_e2e_savedir /nime test \"$TESTCASE\"; RC=\$?; kill \$XPID 2>/dev/null || true; exit \$RC"
