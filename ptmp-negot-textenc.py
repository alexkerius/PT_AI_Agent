# This sample python script successfully connects, negotiates, and authenticates with Packet Tracer then sends two sample API calls
# Note this uses a password in cleartext instead of challenge based authentication it also uses text encoding and no encryption
# Just a sample for shwoing the basics of using PTMP
# Verifies working with PT 8.2.2 on 2025-03-28


import uuid
import time
import socket
import json

# Constants
PTMP_IDENTIFIER = "PTMP"
PTMP_VERSION = 1
DEFAULT_IPC_PORT = 39000
TEXT_ENCODING = 1
BINARY_ENCODING = 2
ENCRYPTION_NONE = 1
COMPRESSION_NONE = 1
AUTHENTICATION_CLEARTEXT = 1
AUTHENTICATION_SIMPLE = 2
AUTHENTICATION_MD5 = 4
KEEP_ALIVE_PERIOD = 60  # seconds, note not implemented in this example, keep alives are PTMP message type 6

server_address = ('127.0.0.1', DEFAULT_IPC_PORT)
username = "net.ihitc.ptmptest"  # Replace with your registered ExApp ID
password = "cisco"  # Replace with your ExApp key

print(f"Connecting to {server_address}...")
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
    sock.connect(server_address)
    sock.settimeout(1) #timeout waiting for data after 1 second
    print("Connected.")

    # 1. Connection Negotiation
    print("Sending negotiation request...")
    timestamp = time.strftime("%Y%m%d%H%M%S", time.localtime())
    app_id = str(uuid.uuid4())
    reserved = ":PTVER8.0.0.0000"  # Example version
    negotiation_string = f"{PTMP_IDENTIFIER}\0{PTMP_VERSION}\0{app_id}\0{TEXT_ENCODING}\0{ENCRYPTION_NONE}\0{COMPRESSION_NONE}\0{AUTHENTICATION_CLEARTEXT}\0{timestamp}\0{KEEP_ALIVE_PERIOD}\0{reserved}\0"
    encoded_value = negotiation_string.encode('utf-8') + b'\0'
    type = str(0).encode('utf-8') + b'\0' # type is 0 for negotiation request message
    length = str(len(type+encoded_value)).encode('utf-8') + b'\0'
    request = length+type+encoded_value
    print(request)
    sock.sendall(request)
    print("Negotiation request sent.")
    print("Receiving negotiation response...")
    """Receives a text-encoded message from the socket."""
    try:
        while True:
            data = sock.recv(1024)
            if not data:
                break
            print(f"Received: {data}")
    except socket.timeout:
        pass
    # 2. Authentication
    print("Sending authentication request...")
    username = "net.ihitc.ptmptest"  # Replace with your registered ExApp ID
    authentication_request_string = f"{username}"
    encoded_value = authentication_request_string.encode('utf-8') + b'\0'
    type = str(2).encode('utf-8') + b'\0' # type is 2 for authentication request message
    length = str(len(type+encoded_value)).encode('utf-8') + b'\0'
    request = length+type+encoded_value
    print(request)
    sock.sendall(request)
    print("Authentication request sent.")
    print("Receiving authentication challenge...")
    try:
        while True:
            data = sock.recv(1024)
            if not data:
                break
            print(f"Received: {data}")
    except socket.timeout:
        pass
    print("Sending authentication response...")
    password = "cisco"  # Replace with your ExApp key
    reserved = "" # currently unused
    authentication_response_string = f"{username}\0{password}\0{reserved}\0"
    encoded_value = authentication_response_string.encode('utf-8') + b'\0'
    type = str(4).encode('utf-8') + b'\0' # type is 4 for authentication response message
    length = str(len(type+encoded_value)).encode('utf-8') + b'\0'
    request = length+type+encoded_value
    print(request)
    sock.sendall(request)
    print("Authentication response sent.")
    print("Receiving authentication status...")
    try:
        while True:
            data = sock.recv(1024)
            if not data:
                break
            print(f"Received: {data}")
    except socket.timeout:
        pass
    

    call_id = 1
    call_name = "appWindow\0 0 \0getActiveWorkspace\0 0 \0getLogicalWorkspace\0 0 \0addDevice"
    print("Sending IPC call...")
    ipc_call_string = f"{call_id}\0{call_name}\0{4}\0{0}\0{8}\0{"2911"}\0{7}\0{100}\0{7}\0{100}\0 0 \0"
    encoded_value = ipc_call_string.encode('utf-8')
    type = str(100).encode('utf-8') + b'\0' # PTMP message type is between 100 and 199 for IPC call messages
    length = str(len(type+encoded_value)).encode('utf-8') + b'\0'
    request = length+type+encoded_value
    print("IPC Call sent.")
    print(request)
    sock.sendall(request)
    print("Receiving IPC Response...")
    try:
        while True:
            data = sock.recv(1024)
            if not data:
                break
            print(f"Received: {data}")
    except socket.timeout:
        pass

    call_id = 2
    call_name = "appWindow\0 0 \0getActiveWorkspace\0 0 \0getLogicalWorkspace\0 0 \0addDevice"
    print("Sending IPC call...")
    ipc_call_string = f"{call_id}\0{call_name}\0{4}\0{0}\0{8}\0{"2911"}\0{7}\0{100}\0{7}\0{200}\0 0 \0"
    encoded_value = ipc_call_string.encode('utf-8')
    type = str(100).encode('utf-8') + b'\0' # PTMP message type is between 100 and 199 for IPC call messages
    length = str(len(type+encoded_value)).encode('utf-8') + b'\0'
    request = length+type+encoded_value
    print("IPC Call sent.")
    print(request)
    sock.sendall(request)
    print("Receiving IPC Response...")
    try:
        while True:
            data = sock.recv(1024)
            if not data:
                break
            print(f"Received: {data}")
    except socket.timeout:
        pass

    call_id = 3
    call_name = "appWindow\0 0 \0getActiveWorkspace\0 0 \0getLogicalWorkspace\0 0 \0createLink"
    print("Sending IPC call...")
    ipc_call_string = f"{call_id}\0{call_name}\0{9}\0{"Router0"}\0{8}\0{"GigabitEthernet0/0"}\0{9}\0{"Router1"}\0{8}\0{"GigabitEthernet0/0"}\0{4}\0{8100}\0 0 \0"
    encoded_value = ipc_call_string.encode('utf-8')
    type = str(100).encode('utf-8') + b'\0' # PTMP message type is between 100 and 199 for IPC call messages
    length = str(len(type+encoded_value)).encode('utf-8') + b'\0'
    request = length+type+encoded_value
    print("IPC Call sent.")
    print(request)
    sock.sendall(request)
    print("Receiving IPC Response...")
    try:
        while True:
            data = sock.recv(1024)
            if not data:
                break
            print(f"Received: {data}")
    except socket.timeout:
        pass
    
    r0_commands = [
        "enable",
        "configure terminal",
        "interface GigabitEthernet0/0",
        "ip address 192.168.1.1 255.255.255.0",
        "no shutdown",
        "end",
    ]

    for i, cmd in enumerate(r0_commands):
        call_id = 4 + i
        call_name1 = "network\0 0 \0getDevice\0 0 \0getCommandLine\0 0 \0enterCommand"
        print("Sending IPC call...")
        ipc_call_string = f"{call_id}\0{call_name1}\0{8}\0{cmd}\0 0 \0"
        encoded_value = ipc_call_string.encode('utf-8')
        type = str(100).encode('utf-8') + b'\0'
        length = str(len(type+encoded_value)).encode('utf-8') + b'\0'
        request = length+type+encoded_value
        print("IPC Call sent.")
        print(request)
        sock.sendall(request)
        print("Receiving IPC Response...")
        try:
            while True:
                data = sock.recv(1024)
                if not data:
                    break
                print(f"Received: {data}")
        except socket.timeout:
            pass

    # ── NEW: Configure Router1 IP via CLI ─────────────────────────────────────
    r1_commands = [
        "enable",
        "configure terminal",
        "interface GigabitEthernet0/0",
        "ip address 192.168.1.2 255.255.255.0",
        "no shutdown",
        "end",
    ]

    for i, cmd in enumerate(r1_commands):
        call_id = 10 + i
        call_name1 = "network\0 0 \0getDevice\0 0 \0getCommandLine\0 0 \0enterCommand"
        print("Sending IPC call...")
        ipc_call_string = f"{call_id}\0{call_name1}\0{8}\0{cmd}\0 0 \0"
        encoded_value = ipc_call_string.encode('utf-8')
        type = str(100).encode('utf-8') + b'\0'
        length = str(len(type+encoded_value)).encode('utf-8') + b'\0'
        request = length+type+encoded_value
        print("IPC Call sent.")
        print(request)
        sock.sendall(request)
        print("Receiving IPC Response...")
        try:
            while True:
                data = sock.recv(1024)
                if not data:
                    break
                print(f"Received: {data}")
        except socket.timeout:
            pass

    print("\nDone. Both routers configured with IP addresses.")
