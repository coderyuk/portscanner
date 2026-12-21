# Port Scanner Test Lab: Container Setup & Expected Results

Use this guide inside your **`scan-target`** Debian LXC container (`192.168.0.60`) to expose different types of port behaviors and verify how your port scanner handles open ports, closed ports, banner grabbing, and timeouts.

## Prerequisites

- `scan-target` LXC container is running on `vmbr0` with static IP **`192.168.0.60/24`**. or set the container ip to dhcp and check its ip using the console or the router.
- You are logged into the container's **Console** as `root`.

## Setting Up Test Ports Inside `scan-target`

### 1. Port 22 — Server-First Banner (SSH)

SSH is typically running by default. As soon as your scanner completes a TCP handshake, the server immediately sends an `SSH-2.0-OpenSSH...` banner without waiting for client input.

Check that SSH is active:

```bash
systemctl status ssh
```

_(If it is not running, start it with `systemctl start ssh`.)_

### 2. Port 8000 — Client-First / HTTP (Silent Until Probed)

Start a lightweight Python HTTP server in the background:

```bash
python3 -m http.server 8000 &
```

- **Why this matters:** HTTP waits for the client to speak first. If your banner grabber only calls `recv()` without sending a probe (like `HEAD / HTTP/1.0\r\n\r\n`), it will hit your read timeout here.

### 3. Port 9999 — Custom Banner Service

Run this Python one-liner in the background to serve a custom banner as soon as a client connects:

```bash
python3 -c '
import socket
s = socket.socket()
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind(("0.0.0.0", 9999))
s.listen(5)
while True:
    c, _ = s.accept()
    c.sendall(b"CUSTOM-LAB-BANNER v1.0\r\n")
    c.close()
' &
```

### 4. Port 8888 — Filtered / Silent Drop (Optional)

Use `iptables` to silently drop all incoming TCP packets to port `8888` instead of sending a TCP `RST` (Refused):

```bash
iptables -A INPUT -p tcp --dport 8888 -j DROP
```

_(If `iptables` is not installed, skip this step or install it with `apt update && apt install -y iptables`.)_

## Verify Listening Ports

Run the following command inside `scan-target` to confirm your services are listening on `0.0.0.0` (all interfaces):

```bash
ss -tulnp
```

You should see active listeners on ports **`22`**, **`8000`**, and **`9999`**.

## Running the Scan from Your Laptop

1. Verify basic connectivity from your laptop:
   ```bash
   ping -c 2 192.168.0.60
   ```
2. Run your port scanner against **`192.168.0.60`** targeting ports **`22, 80, 8000, 8888, 9999`** (or a full range like `1-10000`).

## Expected Results

| Port     | Expected State | Expected Banner / Behavior     | What It Tests in Your Scanner                    |
| :------- | :------------- | :----------------------------- | :----------------------------------------------- |
| **22**   | **Open**       | `SSH-2.0-OpenSSH_...`          | Immediate banner grabbing (server speaks first)  |
| **80**   | **Closed**     | Instant TCP `RST`              | Fast `ConnectionRefusedError` handling           |
| **8000** | **Open**       | Empty (unless HTTP probe sent) | `recv()` timeout handling or active HTTP probing |
| **8888** | **Filtered**   | No response (packet dropped)   | `connect()` timeout handling without hanging     |
| **9999** | **Open**       | `CUSTOM-LAB-BANNER v1.0`       | Custom TCP banner grabbing                       |

## Cleanup (When Finished)

To stop the background Python services and remove the firewall rule inside `scan-target`:

```bash
pkill -f "http.server 8000"
pkill -f "CUSTOM-LAB-BANNER"
iptables -D INPUT -p tcp --dport 8888 -j DROP 2>/dev/null
```

Or simply click **Shutdown** on `scan-target` in the Proxmox Web UI.

