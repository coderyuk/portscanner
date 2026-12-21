# Non-Blocking Sockets, `select`, and `poll` in Python

A **non-blocking socket** is a network socket configured so that I/O operations (`recv`, `send`, `connect`, `accept`) return immediately instead of pausing your program until the operation completes.

---

## 1. Blocking vs. Non-Blocking Sockets

By default, Python sockets are **blocking**. If you call `sock.recv(1024)` and the server hasn't sent anything yet, your thread freezes at that line until at least 1 byte arrives or the connection closes.

When you switch a socket to non-blocking mode using `sock.setblocking(False)`, the OS kernel never puts your program to sleep on a socket call:

| Behavior | Blocking Socket (Default) | Non-Blocking Socket (`setblocking(False)`) |
| :--- | :--- | :--- |
| **`recv()` with no data** | Freezes until data arrives or connection closes | Returns immediately, raising `BlockingIOError` (`EAGAIN`/`EWOULDBLOCK`) |
| **`send()` with full buffer** | Freezes until kernel buffer has space | Sends what fits, or raises `BlockingIOError` |
| **Control flow** | Simple, linear code; typically one socket per thread | Requires an event loop or OS readiness check (`select`/`poll`) |
| **CPU risk** | None (OS sleeps the thread while waiting) | Calling `recv()` in a tight `while` loop causes 100% CPU **busy-waiting** |

---

## 2. Why Use `select` or `poll` for a Timeout?

To avoid busy-waiting with a non-blocking socket, you ask the OS kernel to monitor the socket for you. Both `select` and `poll` pause your program efficiently until **either**:
1. The socket has data ready to read, **or**
2. Your specified time limit expires.

> **Note:** If you only ever need a timeout on a single socket, `sock.settimeout(5.0)` is a simpler built-in shortcut. `select` and `poll` become essential when you need to monitor multiple sockets—or a socket and `stdin`—at the same time.

---

## 3. Using `select.select()` (Cross-Platform)

`select.select(rlist, wlist, xlist, timeout)` takes three lists of sockets to watch—for **readability**, **writability**, and **errors**—plus a `timeout` in **seconds**. It returns three lists containing only the sockets that are ready.

### Python Example

```python
import socket
import select

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.connect(("example.com", 80))  # Connect while blocking (simpler handshake)
sock.setblocking(False)            # Switch to non-blocking for I/O

sock.sendall(b"GET / HTTP/1.1\r\nHost: example.com\r\n\r\n")

timeout_seconds = 5.0

# Wait up to 5 seconds for `sock` to become readable
readable, _, _ = select.select([sock], [], [], timeout_seconds)

if readable:
    data = sock.recv(4096)
    if data:
        print(f"Received {len(data)} bytes")
    else:
        print("Server closed the connection")
else:
    print("Timed out: no data received within 5 seconds")

sock.close()
```

### How It Works
* If `readable` contains `sock`, the kernel guarantees that data is sitting in the receive buffer (or that the peer closed the connection), so `sock.recv()` will not raise `BlockingIOError`.
* If `readable` is empty (`[]`), the timeout expired without any data arriving.

---

## 4. Using `select.poll()` (Linux / Unix)

`select.select()` has a legacy OS limit (typically 1,024 file descriptors) and must scan all descriptors on every call. `select.poll()` removes that limit and uses an event-registration model.

> **Key Difference:** `select.select()` takes timeouts in **seconds**, while `poll.poll()` takes timeouts in **milliseconds**.

### Python Example

```python
import socket
import select

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.connect(("example.com", 80))
sock.setblocking(False)

sock.sendall(b"GET / HTTP/1.1\r\nHost: example.com\r\n\r\n")

# Create a poller and register the socket for incoming data (POLLIN)
poller = select.poll()
poller.register(sock, select.POLLIN)

timeout_ms = 5000  # 5 seconds in milliseconds
events = poller.poll(timeout_ms)

if events:
    for fd, flag in events:
        if flag & select.POLLIN:
            data = sock.recv(4096)
            print(f"Received {len(data)} bytes" if data else "Connection closed")
        elif flag & (select.POLLHUP | select.POLLERR):
            print("Connection error or hangup")
else:
    print("Timed out: no data received within 5 seconds")

poller.unregister(sock)
sock.close()
```

---

## 5. Production Tip: The `selectors` Module

If you want to write portable, high-performance Python that automatically selects the fastest OS mechanism (`epoll` on Linux, `kqueue` on macOS/BSD, `select` on Windows) without changing your code, use Python's built-in `selectors` module (`selectors.DefaultSelector()`), which wraps all of these under a single interface.