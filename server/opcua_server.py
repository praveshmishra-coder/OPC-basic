from opcua import Server
import time, random
from config import ENDPOINT, NAMESPACE_URI
from registers import REGISTERS

server = Server()
server.set_endpoint(ENDPOINT)
idx = server.register_namespace(NAMESPACE_URI)

plc = server.nodes.objects.add_object(idx, "PLC")

nodes = {}
for name, value in REGISTERS.items():
    node = plc.add_variable(idx, name, value)
    node.set_writable()
    nodes[name] = node

server.start()
print("OPC UA Server running...")

try:
    print("\n===== OPC UA SERVER NODES =====")
    for child in plc.get_children():
        print("Node:", child, " | NodeId:", child.nodeid)
    print("==============================\n")
    while True:
        nodes["Temperature"].set_value(random.randint(20, 100))
        nodes["Pressure"].set_value(random.randint(90, 150))

        print(
            f"Temp={nodes['Temperature'].get_value()} | "
            f"Pressure={nodes['Pressure'].get_value()} | "
            f"Motor={nodes['Motor'].get_value()}"
        )
        time.sleep(2)

finally:
    server.stop()
