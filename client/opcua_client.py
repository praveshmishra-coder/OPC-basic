from opcua import Client
import time

client = Client("opc.tcp://localhost:4840")
client.connect()
print("Connected")

root = client.get_root_node()
objects = root.get_child(["0:Objects"])
plc = objects.get_child(["2:PLC"])   # namespace index yahan match karega

nodes = {}
for child in plc.get_children():
    print("Found:", child, child.get_browse_name())
    name = child.get_browse_name().Name
    nodes[name] = child

while True:
    print("Temp:", nodes["Temperature"].get_value())
    print("Pressure:", nodes["Pressure"].get_value())

    nodes["Motor"].set_value(True)
    time.sleep(2)
    nodes["Motor"].set_value(False)
    time.sleep(2)
