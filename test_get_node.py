# pip install imas-python build/dist/*.whl

import time

import imas

# dd_factory = imas.IDSFactory()
# pf_passive = dd_factory.pf_passive()

# pf_passive.ids_properties.homogeneous_time = imas.ids_defs.IDS_TIME_MODE_HOMOGENEOUS
# pf_passive.ids_properties.comment = "testing"
# pf_passive.loop.resize(1)
# pf_passive.loop[0].name = "test_loop"
# pf_passive.loop[0].resistance = 0.1


def read_from_local(print_tree=False, lazy=False):
    with imas.DBEntry("ids_eq_cu.nc", "r") as dbentry:
        node1 = dbentry.get("pf_passive", lazy=lazy)
        node2 = dbentry.get("equilibrium", lazy=lazy)
        if print_tree:
            imas.util.print_tree(node1)
            imas.util.print_tree(node2)

def read_from_server(print_tree=False, lazy=False, access_nodes=[]):
    with imas.DBEntry("imas://127.0.0.1:8383/grpc?path=/some/path", "r") as dbentry:
        node1 = dbentry.get("pf_passive", lazy=lazy)
        node2 = dbentry.get("equilibrium", lazy=lazy)
        for node in access_nodes:
            node2[node]
        if print_tree:
            imas.util.print_tree(node1)
            imas.util.print_tree(node2)

read_from_local(print_tree=False)

print("Reading from local file:")
time_start = time.perf_counter()
read_from_local(print_tree=False)
time_end = time.perf_counter()
print(f"Time taken: {time_end - time_start:.2f} seconds")

print("Reading from gRPC server:")
time_start = time.perf_counter()
read_from_server(print_tree=True, lazy=True, access_nodes=[
    'time_slice[0]/profiles_2d[0]/psi',
    'time_slice[0]/profiles_2d[0]/b_field_z',
])
# read_from_server(print_tree=True)
# read_from_server(print_tree=False)
time_end = time.perf_counter()
print(f"Time taken: {time_end - time_start:.2f} seconds")
