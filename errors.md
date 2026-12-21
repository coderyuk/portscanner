Why it returns so many None values:

In Python, if a function reaches the end without hitting a return statement, it implicitly returns None. When a port is closed, your except ConnectionRefusedError: block hits pass and exits the function—which means it returns None. Since executor.map() collects the return value for every port in target_ports, results fills up with None for every closed port, and print(result) prints them all.

Why you see the ConnectionRefusedError message at first and then None later (when uncommenting the print):

If you uncomment print("[-] Connection refused...") inside except ConnectionRefusedError:, the worker threads print that text immediately as they execute. However, because that block still doesn't return a value, the function still implicitly returns None to executor.map(). Once the for result in results: loop iterates over those returned values, print(result) prints all the Nones that were collected.

This below is listed in the socket library documentation Python

connect(address)

    Connect to a remote socket at address. The format of address depends on the address family — see Socket families.

    If the connection is interrupted by a signal, the method waits until the connection completes, or raises a TimeoutError on timeout, if the signal handler doesn’t raise an exception and the socket is blocking or has a timeout.
