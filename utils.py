"""
Input verification, target network expansion (CIDR and lists), and execution metric utilities.
"""
import socket
import ipaddress
import re
from typing import List, Tuple, Optional

def resolve_target(target: str) -> Optional[str]:
    """
    Attempts to resolve a hostname to its corresponding IPv4 address.
    If the target is already a valid IP, returns it directly.
    """
    try:
        # Check if already a valid IP address
        ipaddress.IPv4Address(target)
        return target
    except ValueError:
        pass
    
    try:
        # Resolve hostname
        ip = socket.gethostbyname(target)
        return ip
    except (socket.gaierror, socket.error):
        return None

def parse_target_network(target_arg: str) -> List[str]:
    """
    Parses various target formats:
    - Single IP (e.g. 192.168.1.1)
    - Hostname (e.g. scanme.example.com)
    - CIDR notation (e.g. 192.168.1.0/24)
    Returns a sorted list of unique IP address strings.
    """
    # Check for CIDR block notation
    if "/" in target_arg:
        try:
            # Enforce strict=False to handle cases like 192.168.1.5/24 (which parses as subnet base)
            network = ipaddress.IPv4Network(target_arg, strict=False)
            # Exclude subnet address and broadcast address if network has standard host addresses
            hosts = list(network.hosts())
            if not hosts:
                # If /32 or /31 with few hosts, return all elements in the network
                return [str(ip) for ip in network]
            return [str(ip) for ip in hosts]
        except ValueError:
            raise ValueError(f"Invalid CIDR network specification: {target_arg}")

    # Check for hostname or single IP
    resolved = resolve_target(target_arg)
    if resolved:
        return [resolved]
    else:
        raise ValueError(f"Unable to resolve host or invalid IP address: {target_arg}")

def parse_ports(ports_arg: str) -> List[int]:
    """
    Parses port formats:
    - Single port: "80" -> [80]
    - Port range: "20-1024" -> range(20, 1025)
    - Custom comma-separated list: "22,80,443,8080" -> [22, 80, 443, 8080]
    - Combinations allowed: "22,80-85,443" -> [22, 80, 81, 82, 83, 84, 85, 443]
    """
    ports = set()
    # Normalize clean parameters
    sanitized = re.sub(r'\s+', '', ports_arg)
    
    for item in sanitized.split(','):
        if '-' in item:
            try:
                start_str, end_str = item.split('-')
                start, end = int(start_str), int(end_str)
                if not (0 <= start <= 65535 and 0 <= end <= 65535):
                    raise ValueError
                if start > end:
                    start, end = end, start
                for port in range(start, end + 1):
                    ports.add(port)
            except ValueError:
                raise ValueError(f"Invalid port range specified: {item}")
        else:
            try:
                port = int(item)
                if not (0 <= port <= 65535):
                    raise ValueError
                ports.add(port)
            except ValueError:
                raise ValueError(f"Invalid port number specified: {item}")
                
    return sorted(list(ports))

def perform_reverse_dns(ip: str) -> str:
    """
    Performs reverse DNS lookup to obtain domain hostnames.
    """
    try:
        name, _, _ = socket.gethostbyaddr(ip)
        return name
    except (socket.herror, socket.gaierror, socket.error):
        return "Unknown Hostname"

def calculate_eta(total_tasks: int, completed_tasks: int, elapsed_time: float) -> str:
    """
    Returns estimated time of completion based on current performance rate.
    """
    if completed_tasks == 0 or elapsed_time == 0:
        return "Calculating..."
        
    rate = completed_tasks / elapsed_time
    remaining = total_tasks - completed_tasks
    eta_seconds = remaining / rate
    
    if eta_seconds < 60:
        return f"{int(eta_seconds)}s remaining"
    else:
        minutes = int(eta_seconds // 60)
        seconds = int(eta_seconds % 60)
        return f"{minutes}m {seconds}s remaining"
