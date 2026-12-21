import concurrent.futures
import socket
import time

target_host = input("enter the target ip:")
target_ports = list(range(65535))

start = time.perf_counter()


def portscanner(target_port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.settimeout(10)  # Don't hang forever if a firewall drops packets

        try:
            client.connect((target_host, target_port))
            return f"port {target_port} is live"
        except ConnectionRefusedError:
            # print("[-] Connection refused: no server is listening on that port.")
            return None

        except TimeoutError:
            return f"{target_port} Connection timed out: host unreachable or filtered by firewall."


with concurrent.futures.ThreadPoolExecutor() as executor:
    results = executor.map(portscanner, target_ports)
    for result in results:
        if result == None:
            pass
        else:
            print(result)

finish = time.perf_counter()

print(f"finished in {finish - start} second")
