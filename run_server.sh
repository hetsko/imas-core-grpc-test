#!/bin/bash

# pip install grpcio grpcio-tools imas-python imas-core netcdf4

PROTOFILE=IMAS-Core/src/grpc/data_transfer.proto

.venv/bin/python -m grpc_tools.protoc \
  -I=$(dirname $PROTOFILE) \
  --python_out=grcp_test_server \
  --pyi_out=grcp_test_server \
  --grpc_python_out=grcp_test_server \
  $PROTOFILE

cd grcp_test_server
../.venv/bin/python server.py
