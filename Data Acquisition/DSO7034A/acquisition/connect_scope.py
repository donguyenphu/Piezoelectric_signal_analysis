import pyvisa


# Detecting VISA resources
# rm = pyvisa.ResourceManager()

# print("VISA resource:")
# for resource in rm.list_resources():
#     print(" ", resource)

# rm.close()

# CONFIGURATION

SCOPE_IP = "169.254.254.254"

RESOURCE = f"TCPIP0::{SCOPE_IP}::inst0::INSTR"

# RESOURCE = "TCPIP0::a-d7034a-260112::INSTR"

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

