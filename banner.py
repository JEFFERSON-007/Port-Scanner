"""
Branding, ANSI terminal colors, ASCII banner art, and status dashboard elements.
"""
import sys
import os

# Standard ANSI escape codes for styled CLI outputs
# Checks if terminal supports color (Windows Command Prompt, PowerShell, or standard UNIX terminals)
COLOR_SUPPORT = sys.platform != "win32" or "ANSICON" in os.environ or "WT_SESSION" in os.environ or os.environ.get("TERM_PROGRAM") == "vscode"

if COLOR_SUPPORT:
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
else:
    RED = ""
    GREEN = ""
    YELLOW = ""
    BLUE = ""
    MAGENTA = ""
    CYAN = ""
    WHITE = ""
    RESET = ""
    BOLD = ""
    DIM = ""

# Status symbols
INFO = f"{BLUE}[*]{RESET}"
SUCCESS = f"{GREEN}[+]{RESET}"
WARNING = f"{YELLOW}[!]{RESET}"
ERROR = f"{RED}[-]{RESET}"

ASCII_BANNER = rf"""
{CYAN}    ____  ____  ____  ______   _____ ______ ___     _   __ _   __ ______ ____ 
   / __ \/ __ \/ __ \/_  __/  / ___// ____//   |   / | / // | / // ____// __ \
  / /_/ // / / // /_/ / / /    \__ \/ /    / /| |  /  |/ //  |/ // __/  / /_/ /
 / ____// /_/ // _, _/ / /    ___/ / /___ / ___ | / /|  // /|  // /___ / _, _/ 
/_/     \____//_/ |_| /_/    /____/\____//_/  |_|/_/ |_//_/ |_//_____//_/ |_|  
                                                                              
{RESET}{DIM}               [ Educational Simulation & Portfolio Platform ]
                [ Notice: Strictly Authorized Testing Only ]
{RESET}"""

def print_banner() -> None:
    """Prints the main ASCII banner to standard output."""
    print(ASCII_BANNER)

def print_dashboard(target: str, resolved_ip: str, total_hosts: int, total_ports: int, threads: int, timeout: float) -> None:
    """
    Renders a structured dashboard summarizing the session configuration.
    """
    width = 65
    print(f"{CYAN}{'=' * width}{RESET}")
    print(f"{BOLD}{WHITE} SESSION SETUP & SCAN DASHBOARD{RESET}")
    print(f"{CYAN}{'-' * width}{RESET}")
    print(f" {BOLD}Target Specification:{RESET}  {target}")
    if resolved_ip and resolved_ip != target:
        print(f" {BOLD}Resolved Address:{RESET}      {resolved_ip}")
    print(f" {BOLD}Target Host Count:{RESET}     {total_hosts} host(s)")
    print(f" {BOLD}Target Ports Count:{RESET}    {total_ports} port(s) per host")
    print(f" {BOLD}Concurrency Profile:{RESET}   {threads} worker threads")
    print(f" {BOLD}Socket Timeout:{RESET}        {timeout} second(s)")
    print(f" {BOLD}Security Notice:{RESET}       Only run on authorized network assets.")
    print(f"{CYAN}{'=' * width}{RESET}\n")

def print_summary_dashboard(elapsed_time: float, total_scans: int, open_found: int, filtered_found: int, rate: float) -> None:
    """
    Displays a final statistics report.
    """
    width = 65
    print(f"\n{CYAN}{'=' * width}{RESET}")
    print(f"{BOLD}{GREEN} SCAN COMPLETION SUMMARY{RESET}")
    print(f"{CYAN}{'-' * width}{RESET}")
    print(f" {BOLD}Time Elapsed:{RESET}          {elapsed_time:.2f} seconds")
    print(f" {BOLD}Total Probes Sent:{RESET}     {total_scans}")
    print(f" {BOLD}Open Ports Found:{RESET}      {GREEN}{open_found}{RESET}")
    print(f" {BOLD}Filtered Ports:{RESET}        {YELLOW}{filtered_found}{RESET}")
    print(f" {BOLD}Scan Speed Rate:{RESET}       {rate:.2f} probes/sec")
    print(f"{CYAN}{'=' * width}{RESET}\n")
