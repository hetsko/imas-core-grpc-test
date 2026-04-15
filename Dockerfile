FROM python:3.12-slim

ARG DEBIAN_FRONTEND=noninteractive
ENV TZ=Etc/UTC
RUN apt-get update && apt-get install -y \
    # Tools
    git \
    wget \
    file \
    # Compilation AL-Core
    build-essential \
    pkg-config \
    libboost-dev libboost-filesystem-dev libboost-log-dev \
    # Backend HDF5
    libhdf5-dev \
    # Backend gRPC
    libgrpc++-dev \
    protobuf-compiler-grpc \
    libprotobuf-dev \
    # For auditwheel
    patchelf \
    # ---
    && rm -rf /var/lib/apt/lists/*

# CMake 3.x - Install a recent version manually
ARG CMAKE_VERSION=3.31.6
RUN wget -qO- "https://github.com/Kitware/CMake/releases/download/v$CMAKE_VERSION/cmake-$CMAKE_VERSION-linux-x86_64.tar.gz" | tar --strip-components=1 -xz -C /usr/local

# Install auditwheel
RUN pip install auditwheel

# TEMPORARY: Setup local user
ARG REMOTE_USER=loki
ARG REMOTE_UID=1000
ARG REMOTE_GID=1000
RUN <<EOF
    addgroup --gid ${REMOTE_GID} ${REMOTE_USER}
    adduser --disabled-password --uid ${REMOTE_UID} --gid ${REMOTE_GID} ${REMOTE_USER}
EOF

ENV HOME /home/${REMOTE_USER}

USER ${REMOTE_USER}
