FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
    xvfb \
    xauth \
    libgl1 \
    libgl1-mesa-dri \
    libegl1 \
    libx11-6 \
    libxext6 \
    libxrandr2 \
    libxi6 \
    libasound2 \
    libpulse0 \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /nime
CMD ["xvfb-run", "-a", "-s", "-screen 0 1280x720x24", "/renpy-sdk/renpy.sh", "/nime", "test", "e2e_full_suite"]
