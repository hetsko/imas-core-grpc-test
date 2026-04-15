#!/bin/bash

python -m grpc_tools.protoc \
  -I=IMAS-Core/src/grpc \
  --python_out=grcp_test_server \
  --pyi_out=grcp_test_server \
  --grpc_python_out=grcp_test_server \
  IMAS-Core/src/grpc/data_transfer.proto
