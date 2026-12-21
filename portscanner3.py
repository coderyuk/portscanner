import concurrent.futures
import socket

target_host = input("enter the target ip:  ")
#  this was the test host target_host = "192.168.1.37"
target_ports = list(range(65535))


def portscanner(target_port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.settimeout(5)  # Don't hang forever if a firewall drops packets

        try:
            client.connect((target_host, target_port))
            try:
                banner = client.recv(3000)
                return f"port {target_port} is live: {banner}"
            except TimeoutError:
                return f"port {target_port} is live"
        except ConnectionRefusedError:
            # print("[-] Connection refused: no server is listening on that port.")
            return None

        except TimeoutError:
            return f"port {target_port} Connection timed out: filtered by firewall."


with concurrent.futures.ThreadPoolExecutor() as executor:
    results = executor.map(portscanner, target_ports)
    for result in results:
        if result == None:
            pass
        else:
            print(result)
