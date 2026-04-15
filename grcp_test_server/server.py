# pip install grpcio grpcio-tools

import logging
from concurrent import futures

import imas
import grpc
import data_transfer_pb2
import data_transfer_pb2_grpc

ADDRESS = "[::]:8383"



class DataTransfer(data_transfer_pb2_grpc.DataTransfer):
    def __init__(self, dbentry):
        super().__init__()
        self.dbentry = dbentry
        self.ids_cache = {}

    def _get_node(self, request_path):
        idsname, _, nodepath = request_path.partition("/")
        if idsname not in self.ids_cache:
            self.ids_cache[idsname] = self.dbentry.get(idsname, lazy=False)
        return self.ids_cache[idsname][nodepath]

    def GetChar(self, request, context):
        logging.debug(f"REQUEST: GetChar()\n{request}")
        data = list(self._get_node(request.path).encode("ascii"))
        response = data_transfer_pb2.DataResponseChar(
            data=data,
            dimsizes=[len(data)],
        )
        # logging.debug(f"RESPONSE: {response}")
        return response

    def GetInteger(self, request, context):
        logging.debug(f"REQUEST: GetInteger()\n{request}")
        data = self._get_node(request.path)
        shape = data.shape
        if len(shape) == 0:
            data = [int(data)]
        else:
            data = data.flatten()
        response = data_transfer_pb2.DataResponseInteger(data=data, dimsizes=list(shape))
        # logging.debug(f"RESPONSE: {response}")
        return response

    def GetDouble(self, request, context):
        logging.debug(f"REQUEST: GetDouble()\n{request}")
        data = self._get_node(request.path)
        shape = data.shape
        if len(shape) == 0:
            data = [float(data)]
        else:
            data = data.flatten()
        # data = ids[request.path].astype(float).tolist()
        response = data_transfer_pb2.DataResponseDouble(data=data, dimsizes=list(shape))
        # logging.debug(f"RESPONSE: {response}")
        return response

    def GetArraystructSize(self, request, context):
        logging.debug(f"REQUEST: GetArraystructSize()\n{request}")
        arraystruct = self._get_node(request.path)
        response = data_transfer_pb2.ArraystructSizeResponse(size=arraystruct.size)
        # logging.debug(f"RESPONSE: {response}")
        return response

def serve():
    server = grpc.server(
        futures.ThreadPoolExecutor(max_workers=10),
        compression=grpc.Compression.Gzip,
    )
    # with imas.DBEntry("imas:hdf5?path=../testdb", "r") as dbentry:
    with imas.DBEntry("../ids_eq_cu.nc", "r") as dbentry:
        # imas.util.print_tree(dbentry.get("pf_passive"))
        # imas.util.print_tree(dbentry.get("equilibrium"))

        data_transfer_pb2_grpc.add_DataTransferServicer_to_server(DataTransfer(dbentry), server)
        server.add_insecure_port(ADDRESS)
        server.start()
        logging.info(f"gRPC server listening at: {ADDRESS}")
        server.wait_for_termination()

if __name__ == "__main__":
    logging.basicConfig(
        level=logging.DEBUG,
        # level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
    )
    serve()
