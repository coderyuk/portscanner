import socket
import time

target_host = input("enter the target ip:")
target_port = 0


start = time.perf_counter()

while target_port < 65536:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.settimeout(10)  # Don't hang forever if a firewall drops packets

        try:
            client.connect((target_host, target_port))
            print(f"port {target_port} is live")
        except ConnectionRefusedError:
            #    print("[-] Connection refused: no server is listening on that port.")
            pass
        except TimeoutError:
            print(
                f"{target_port} Connection timed out: host unreachable or filtered by firewall."
            )

        target_port += 1

finish = time.perf_counter()

print(f"finished in {finish - start} second")
