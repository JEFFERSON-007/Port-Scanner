# High-Concurrency Port Scanner & Simulation Framework

A modular, production-quality Python simulation platform designed to demonstrate advanced network programming, concurrent thread scheduling, dynamic speed calculations, and data serialization. This tool is built specifically for academic showcase, internship portfolios, and authorized network asset validation.

---

## ⚠️ Security & Authorized Use Notice

> [!WARNING]
> This framework is intended strictly for educational purposes and authorized auditing of networks you own or have explicit, documented permission to test. Unauthorized scanning of third-party networks can be classified as a security threat or policy violation.

---

## 🌟 Key Features

- **Concurrent Execution Engine**: Leverages Python's native `ThreadPoolExecutor` to handle up to hundreds of concurrent connection tasks safely.
- **CIDR & Network Resolver**: Parses and validates individual IPv4 addresses, domain names, and whole subnet blocks (e.g., `192.168.1.0/24`) automatically using the `ipaddress` library.
- **Flexible Port Modes**: Supports scanning single ports, specific numeric ranges (e.g. `20-1024`), comma-separated customs (`22,80,443`), or a pre-configured database of most common network services (`--top-ports`).
- **Dynamic Stats & Progress Tracking**: Provides thread-safe CLI updates with computed completion percentages, live-updated scan rates (probes/sec), and calculated Estimated Time of Arrival (ETA).
- **Service Banner Identification**: Simulates typical daemon banner grabbing (such as SSH version headers, HTTP server strings, MySQL version payloads) for open ports.
- **Standardized Reports**: Automatically serializes scan statistics and hosts data into structured JSON and CSV report files inside the `reports/` folder.
- **Structured Operations Logging**: Records run metadata, start times, scan metrics, and socket timeout events to a local `scanner.log` file.

---

## 🛠️ Architecture & Project Layout

The framework adheres to Clean Architecture guidelines by decoupling data models, CLI layouts, business operations, and target processing.

```
PortScanner/
├── config.py          # Port definitions, service mapping database, simulation settings
├── banner.py          # ANSI CLI styling, ASCII brand banner, scan setup/summary dashboards
├── utils.py           # CIDR parsing, input validation, DNS resolution, ETA calculators
├── report.py          # CSV/JSON exporters and file logging operations
├── scanner.py         # Thread Pool orchestrator, Progress Tracker, and Argument Parser CLI
├── requirements.txt   # Standard dependency manifest (Standard Library only)
└── reports/           # Generated scan results (automatically created)
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.11 or higher.
- No external third-party dependencies are required (100% Python Standard Library).

### Installation
1. Clone or copy the project files to your system workspace directory.
2. Verify Python compilation to confirm file integrity:
   ```bash
   python -m py_compile scanner.py config.py banner.py utils.py report.py
   ```

---

## 📖 Command-Line Usage

```bash
# Display help and complete argument details
python scanner.py --help

# Scan a single host targeting specific ports with verbose logging
python scanner.py -t localhost -p 22,80,443,3306,8080 --verbose

# Scan a host for standard common ports using 150 threads and 1.5s timeout
python scanner.py -t 127.0.0.1 --top-ports --threads 150 --timeout 1.5

# Scan an entire CIDR network block and export reports in both CSV and JSON formats
python scanner.py -t 192.168.1.0/24 -p 80,443 -o scan_run_01 --json --csv
```

---

## 📊 Sample Output

### CLI Execution Dashboard
```
=================================================================
 SESSION SETUP & SCAN DASHBOARD
-----------------------------------------------------------------
 Target Specification:  localhost
 Resolved Address:      127.0.0.1
 Target Host Count:     1 host(s)
 Target Ports Count:    20 port(s) per host
 Concurrency Profile:   100 worker threads
 Socket Timeout:        1.0 second(s)
 Security Notice:       Only run on authorized network assets.
=================================================================

[*] Running simulation... Use Ctrl+C to abort.
[+] Host: 127.0.0.1       Port: 22    State: Open   Service: SSH (Secure Shell) Banner: SSH-2.0-OpenSSH_8.2p1 Ubuntu-4ubuntu0.5
[+] Host: 127.0.0.1       Port: 80    State: Open   Service: HTTP (Hypertext Transfer Protocol) Banner: Server: Apache/2.4.41 (Ubuntu)
[+] Host: 127.0.0.1       Port: 443   State: Open   Service: HTTPS (HTTP Secure) Banner: HTTP/1.1 200 OK\r\nServer: nginx/1.18.0

=================================================================
 SCAN COMPLETION SUMMARY
-----------------------------------------------------------------
 Time Elapsed:          0.45 seconds
 Total Probes Sent:     20
 Open Ports Found:      3
 Filtered Ports:        2
 Scan Speed Rate:       44.44 probes/sec
=================================================================

[+] Session summary auto-exported to: reports\scan_20260625_214530.json
```

---

## 🔮 Future Engineering Upgrades

For future versions of this portfolio piece, the codebase is structurally prepared to incorporate:
1. **Raw Sockets Integration**: Replacing the simulation layer with low-level raw socket operations (using Python's `socket.IPPROTO_RAW`) to perform SYN/Stealth scanning under root/administrator privileges.
2. **Dynamic Host Discovery**: Adding an initial ARP request or ICMP sweep phase to identify live targets inside a CIDR block before starting the port scanning phase.
3. **Advanced OS Fingerprinting**: Inspecting TTL values and TCP window sizes from response packets to predict target operating systems.

---

## 📄 License
This project is licensed under the MIT License - see the LICENSE file for details.
