### Clone

```bash
git clone https://github.com/iterorganization/IMAS-Core.git
```


### Compile IMAS-Core

```bash
mkdir /workspaces/build
cd /workspaces/build

cmake -D AL_PYTHON_BINDINGS=ON -D AL_BACKEND_HDF5=ON -D AL_BACKEND_GRPC=ON -D CMAKE_BUILD_TYPE=Release ../imas-grpc/IMAS-Core
cmake -D AL_PYTHON_BINDINGS=ON -D AL_BACKEND_HDF5=ON -D AL_BACKEND_GRPC=ON -D CMAKE_BUILD_TYPE=RelWithDebInfo ../imas-grpc/IMAS-Core

cmake --build . --parallel
```


### Test with `imas-python`

```bash
./run_server.sh &
./run_test_get_node.sh
```


### TODO: Check what is really needed (dependency-wise)

Dockerfile linux libs
- [ ] libprotobuf-dev

grpc/CMakeLists.txt
- [ ] find_package(Protobuf REQUIRED)
- [ ] ... other things
