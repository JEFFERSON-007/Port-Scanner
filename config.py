"""
Configuration settings, port definitions, and service mappings for the Port Scanner.
"""

# Default scanning parameters
DEFAULT_THREADS = 100
DEFAULT_TIMEOUT = 1.0
DEFAULT_REPORT_DIR = "reports"
DEFAULT_LOG_FILE = "scanner.log"

# Predefined list of the most commonly used ports (Top Ports Mode)
TOP_PORTS = [
    21, 22, 23, 25, 53, 80, 110, 135, 139, 143,
    443, 445, 993, 995, 1433, 3306, 3389, 5432, 5900, 8080
]

# Service database mapping ports to names (easily extendable)
SERVICE_DATABASE = {
    21: "FTP (File Transfer Protocol)",
    22: "SSH (Secure Shell)",
    23: "Telnet",
    25: "SMTP (Simple Mail Transfer Protocol)",
    53: "DNS (Domain Name System)",
    67: "DHCP Server",
    68: "DHCP Client",
    80: "HTTP (Hypertext Transfer Protocol)",
    110: "POP3 (Post Office Protocol v3)",
    123: "NTP (Network Time Protocol)",
    135: "Microsoft RPC",
    139: "NetBIOS Session Service",
    143: "IMAP (Internet Message Access Protocol)",
    161: "SNMP (Simple Network Management Protocol)",
    389: "LDAP (Lightweight Directory Access Protocol)",
    443: "HTTPS (HTTP Secure)",
    445: "Microsoft-DS SMB",
    465: "SMTPS (SMTP over SSL)",
    587: "SMTP Submission",
    993: "IMAPS (IMAP over SSL)",
    995: "POP3S (POP3 over SSL)",
    1433: "Microsoft SQL Server",
    1521: "Oracle Database",
    2049: "NFS (Network File System)",
    3306: "MySQL Database",
    3389: "RDP (Remote Desktop Protocol)",
    5432: "PostgreSQL Database",
    5900: "VNC (Virtual Network Computing)",
    6379: "Redis Key-Value Store",
    8080: "HTTP Alternate",
    8443: "HTTPS Alternate"
}

# Simulated network parameters for educational use
# Latency boundaries (seconds)
SIMULATION_MIN_LATENCY = 0.05
SIMULATION_MAX_LATENCY = 0.40

# Simulated likelihood percentages (0.0 to 1.0)
SIMULATION_OPEN_PROBABILITY = 0.20
SIMULATION_FILTERED_PROBABILITY = 0.15

# Simulated banners for demonstration
SIMULATED_BANNERS = {
    21: "220 ProFTPD 1.3.5 Server",
    22: "SSH-2.0-OpenSSH_8.2p1 Ubuntu-4ubuntu0.5",
    23: "Telnetd v1.0",
    25: "220 mail.example.com ESMTP Postfix",
    80: "Server: Apache/2.4.41 (Ubuntu)",
    110: "+OK Dovecot ready.",
    143: "* OK [CAPABILITY IMAP4rev1 LITERAL+ SASL-IR] Dovecot ready.",
    443: "HTTP/1.1 200 OK\r\nServer: nginx/1.18.0",
    3306: "8.0.25-0ubuntu0.20.04.1 MySQL Community Server",
    8080: "Server: Apache-Coyote/1.1"
}

def get_service_name(port: int) -> str:
    """
    Returns the associated service name for a port.
    If unknown, returns a generic placeholder.
    """
    return SERVICE_DATABASE.get(port, "Unknown Service")

def get_simulated_banner(port: int) -> str:
    """
    Returns a typical banner string for services on open ports.
    """
    return SIMULATED_BANNERS.get(port, "Unknown Daemon v1.0")
