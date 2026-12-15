import pyvisa

# CONFIGURATION

SCOPE_IP = "169.254.254.254"

"""
    2 main types of resource:
    - Using the Oscilloscope's host name: RESOURCE = TCPIP0::a-d7034a-260112::INSTR
    - Using the Oscilloscope's IP Address: RESOURCE = TCPIP0::{SCOPE_IP}::inst0::INSTR
"""

RESOURCE = f"TCPIP0::{SCOPE_IP}::inst0::INSTR"

# CONNECT

rm = pyvisa.ResourceManager()

print("Available VISA resources:")
print(rm.list_resources())

scope = None

try:
    print("Connecting to DSO7034A...")

    scope = rm.open_resource(RESOURCE)

    scope.timeout = 10000

    scope.write_termination = "\n"
    scope.read_termination = "\n"

    identity = scope.query("*IDN?")

    print("Instrument identification:")
    print(identity)

    print("Channel 1 display:", scope.query(":CHANnel1:DISPlay?"))
    print("Acquisition type:", scope.query(":ACQuire:TYPE?"))

    scope.close()

finally:
    if scope is not None:
        scope.close()
    rm.close()

