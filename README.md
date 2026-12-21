# Python TCP Port Scanner

<!--toc:start-->

- [Python TCP Port Scanner](#python-tcp-port-scanner)
  - [Features](#features)
  - [Prerequisites](#prerequisites)
  - [Installation](#installation)
  - [Usage](#usage)
    - [the options feature is yet to be impletemted](#the-options-feature-is-yet-to-be-impletemted)
    - [Examples](#examples)
    - [Options](#options)
  - [Benchmarks](#benchmarks)
  - [Documentation & Learning Notes](#documentation-learning-notes)
  - [Project Structure](#project-structure)
  - [License](#license)
  - [Author](#author)
  - [future scope and implementations](#future-scope-and-implementations)

<!--toc:end-->

A fast, multithreaded TCP port scanner written in Python using standard library sockets. Built to explore low-level TCP networking, concurrency models, timeout handling, and performance benchmarking in a controlled lab environment.

![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen.svg)

> **Disclaimer:** This tool is intended strictly for educational purposes and authorized security testing on systems you own or have explicit permission to scan. Unauthorized port scanning may violate laws and network policies.

## Features

- **Fast Concurrent Scanning:** Uses multithreading to scan port ranges significantly faster than sequential socket probes.
- **Zero External Dependencies:** Built entirely with Python's standard library (`socket`, `concurrent.futures`, `argparse`).
- **Connection State & Timeout Handling:** Gracefully handles open, closed, and filtered/timed-out ports without hanging.
- **Benchmarking & Theory Documentation:** Includes speed comparisons between implementations along with networking notes and troubleshooting logs.

## Prerequisites

- Python 3.10 or higher

## Installation

Clone the repository to your local machine:

```bash
git clone https://github.com/<your-username>/portscanner.git
cd portscanner
```

_(No third-party packages or virtual environment setup are required.)_

## Usage

Run a scan against a target host:

```bash
python3 portscanner.py <target-ip-or-host> [options]
```

### the options feature is yet to be impletemted

### Examples

```bash
# Scan common ports on a local lab host
python3 portscanner.py 192.168.0.50 -p 1-1024

# Scan all ports with custom thread count and timeout
python3 portscanner.py 127.0.0.1 -p 1-65535 -t 100 --timeout 0.5
```

### Options

_(Update these flags to match the exact `argparse` configuration in your `portscanner.py`.)_

| Flag            | Description                          | Default  |
| :-------------- | :----------------------------------- | :------- |
| `target`        | Target IPv4 address or hostname      | Required |
| `-p, --ports`   | Port range to scan (e.g., `1-1024`)  | `1-1024` |
| `-t, --threads` | Number of concurrent worker threads  | `100`    |
| `--timeout`     | Socket connection timeout in seconds | `1.0`    |
| `-h, --help`    | Show help message and exit           | —        |

## Benchmarks

Two scanning approaches were benchmarked against a local lab target to measure throughput and latency differences.

- Full comparison and methodology: [`benchmarks/results.md`](benchmarks/results.md)

|               Implementation 1                |               Implementation 2                |
| :-------------------------------------------: | :-------------------------------------------: |
| ![Benchmark Result 1](assets/testresult1.png) | ![Benchmark Result 2](assets/testresult2.png) |

## Documentation & Learning Notes

Background theory, lab verification, and debugging logs are maintained in the `docs/` directory:

- [`docs/non_blocking_sockets_select_and_poll_in_python.md`](docs/non_blocking_sockets_select_and_poll_in_python.md) — Notes on non-blocking TCP sockets, `select`, and `poll`.
- [`docs/port_scanner_lab_setup_expected_results.md`](docs/port_scanner_lab_setup_expected_results.md) — Local test lab setup and expected scan output.
- [`docs/errors.md`](docs/errors.md) — Common errors encountered during development and how they were resolved.

## Project Structure

```text
portscanner/
├── portscanner.py          # Main executable port scanner
├── benchmarks/             # Speed comparison scripts and recorded results
│   ├── portscanner1.py
│   ├── portscanner2.py
│   └── results.md
├── docs/                   # Networking theory, lab setup, and error logs
├── assets/                 # Benchmark output screenshots
├── tests/                  # Automated unit tests
└── README.md
```

## License

This project is licensed under the MIT License.

## Author

**[ryuk]** — [@coderyuk](https://github.com/coderyuk)

## future scope and implementations

Polish the CLI interface: Make sure portscanner.py uses argparse (for flags like target, port range, thread count, and timeout), includes if **name** == "**main**":, handles Ctrl+C (KeyboardInterrupt) cleanly, and validates invalid hostnames or out-of-range ports (1–65535).
