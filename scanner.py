"""
Concurrent execution, mock network scanning connector, progress tracking, and CLI logic.
"""
import sys
import time
import argparse
import random
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Dict, Any, Tuple

import config
import banner
import utils
import report

class SimulatedNetworkScanner:
    """
    Simulates socket-level TCP Connect scanning behaviors for educational purposes.
    """
    def __init__(self, timeout: float):
        self.timeout = timeout
        
    def scan_probe(self, host: str, port: int) -> Dict[str, Any]:
        """
        Simulates connection probing, service identification, and banner grabbing.
        """
        # Model latency
        latency = random.uniform(config.SIMULATION_MIN_LATENCY, config.SIMULATION_MAX_LATENCY)
        
        # If simulated latency is longer than the socket timeout, return Filtered
        if latency > self.timeout:
            time.sleep(self.timeout)
            return {
                "host": host,
                "port": port,
                "state": "Filtered",
                "service": "Unknown",
                "banner": "None"
            }
            
        time.sleep(latency)
        
        # Determine port state based on random simulation settings
        rand_val = random.random()
        
        if rand_val < config.SIMULATION_OPEN_PROBABILITY:
            state = "Open"
            service_name = config.get_service_name(port)
            # Fetch simulated banner if present
            banner_text = config.get_simulated_banner(port)
        elif rand_val < (config.SIMULATION_OPEN_PROBABILITY + config.SIMULATION_FILTERED_PROBABILITY):
            state = "Filtered"
            service_name = "Unknown"
            banner_text = "None"
        else:
            state = "Closed"
            service_name = "Unknown"
            banner_text = "None"
            
        return {
            "host": host,
            "port": port,
            "state": state,
            "service": service_name,
            "banner": banner_text
        }

class ProgressTracker:
    """
    Thread-safe progress logger for multithreaded command line scripts.
    """
    def __init__(self, total: int):
        self.total = total
        self.current = 0
        self.lock = threading.Lock()
        self.start_time = time.time()

    def increment(self) -> Tuple[int, str]:
        """Increments completion counter and returns progress metrics."""
        with self.lock:
            self.current += 1
            percent = (self.current / self.total) * 100
            elapsed = time.time() - self.start_time
            eta = utils.calculate_eta(self.total, self.current, elapsed)
            return self.current, f"{percent:.1f}% ({self.current}/{self.total}) - {eta}"

def execute_scan(hosts: List[str], ports: List[int], threads: int, timeout: float, verbose: bool, logger) -> List[Dict[str, Any]]:
    """
    Manages thread allocation and aggregates scan outputs.
    """
    scanner = SimulatedNetworkScanner(timeout)
    results = []
    
    total_probes = len(hosts) * len(ports)
    progress = ProgressTracker(total_probes)
    
    logger.info(f"Scan initiated. Targets: {len(hosts)} hosts, Ports: {len(ports)} per host. Total probes: {total_probes}")
    print(f"{banner.INFO} Running simulation... Use Ctrl+C to abort.")
    
    open_count = 0
    filtered_count = 0
    
    # Establish dynamic pool executor
    with ThreadPoolExecutor(max_workers=threads) as executor:
        # Submit all tasks (host, port pairs)
        future_map = {}
        for host in hosts:
            for port in ports:
                f = executor.submit(scanner.scan_probe, host, port)
                future_map[f] = (host, port)
                
        try:
            for future in as_completed(future_map):
                host, port = future_map[future]
                result = future.result()
                results.append(result)
                
                # Check status counters
                if result["state"] == "Open":
                    open_count += 1
                    print(f"\r{banner.SUCCESS} Host: {host:<15} Port: {port:<5} State: {banner.GREEN}Open{banner.RESET}   Service: {result['service']} Banner: {result['banner']}")
                elif result["state"] == "Filtered" and verbose:
                    filtered_count += 1
                    print(f"\r{banner.WARNING} Host: {host:<15} Port: {port:<5} State: {banner.YELLOW}Filtered{banner.RESET}")
                elif verbose:
                    print(f"\r{banner.INFO} Host: {host:<15} Port: {port:<5} State: {banner.DIM}Closed{banner.RESET}")
                
                # Update progress in CLI
                _, prog_msg = progress.increment()
                sys.stdout.write(f"\r{banner.INFO} Progress: {prog_msg}  ")
                sys.stdout.flush()
                
        except KeyboardInterrupt:
            print(f"\n{banner.ERROR} Scan aborted by user (KeyboardInterrupt). Exporting partial results...")
            logger.warning("Scan interrupted by user.")
            
    # Clear the progress bar line
    sys.stdout.write("\r" + " " * 75 + "\r")
    sys.stdout.flush()
    
    return results

def main():
    """
    Main entry point for command-line parsing and validation execution flow.
    """
    banner.print_banner()
    
    parser = argparse.ArgumentParser(
        description="Educational Multithreaded Port Scanner Simulation Suite",
        epilog="Security Notice: Strictly intended for testing systems you own or have explicit authorization to audit."
    )
    parser.add_argument("-t", "--target", help="Target IP, hostname, or subnet range (e.g. 192.168.1.1, scanme.org, 192.168.1.0/24)")
    parser.add_argument("-p", "--ports", help="Ports to scan: single (80), list (22,80,443), or range (20-1024)")
    parser.add_argument("--top-ports", action="store_true", help="Scan pre-selected top common ports (default: 20 main ports)")
    parser.add_argument("--threads", type=int, default=config.DEFAULT_THREADS, help=f"Number of execution worker threads (default: {config.DEFAULT_THREADS})")
    parser.add_argument("--timeout", type=float, default=config.DEFAULT_TIMEOUT, help=f"Connection socket timeout duration (default: {config.DEFAULT_TIMEOUT}s)")
    parser.add_argument("-o", "--output", help="Save reports to specified base filename prefix")
    parser.add_argument("--json", action="store_true", help="Generate JSON format report")
    parser.add_argument("--csv", action="store_true", help="Generate CSV format report")
    parser.add_argument("-v", "--verbose", action="store_true", help="Show all port results (default: shows Open only)")
    
    # Check if run with no options
    if len(sys.argv) == 1:
        parser.print_help()
        sys.exit(0)
        
    args = parser.parse_args()
    
    # Initialize log session
    logger = report.setup_logger()
    
    # 1. Parse targets
    if not args.target:
        print(f"{banner.ERROR} Target specification is required (-t/--target).")
        sys.exit(1)
        
    try:
        hosts = utils.parse_target_network(args.target)
    except Exception as e:
        print(f"{banner.ERROR} Host parsing error: {e}")
        logger.error(f"Target validation failed: {args.target}. Error: {e}")
        sys.exit(1)
        
    # 2. Parse ports
    if args.top_ports:
        ports = config.TOP_PORTS
    elif args.ports:
        try:
            ports = utils.parse_ports(args.ports)
        except Exception as e:
            print(f"{banner.ERROR} Port parsing error: {e}")
            logger.error(f"Port range validation failed: {args.ports}. Error: {e}")
            sys.exit(1)
    else:
        print(f"{banner.ERROR} Must specify ports (-p/--ports) or use --top-ports mode.")
        sys.exit(1)
        
    # 3. Resolve single host resolved address context
    resolved_ip = ""
    if len(hosts) == 1:
        resolved_ip = hosts[0]
        
    # Render starting CLI dashboard
    banner.print_dashboard(
        target=args.target,
        resolved_ip=resolved_ip,
        total_hosts=len(hosts),
        total_ports=len(ports),
        threads=args.threads,
        timeout=args.timeout
    )
    
    start_time = time.time()
    
    # Execute ThreadPool scan
    results = execute_scan(
        hosts=hosts,
        ports=ports,
        threads=args.threads,
        timeout=args.timeout,
        verbose=args.verbose,
        logger=logger
    )
    
    elapsed_time = time.time() - start_time
    total_probes = len(results)
    
    open_found = sum(1 for r in results if r["state"] == "Open")
    filtered_found = sum(1 for r in results if r["state"] == "Filtered")
    rate = total_probes / elapsed_time if elapsed_time > 0 else 0.0
    
    stats = {
        "elapsed_time": elapsed_time,
        "total_scans": total_probes,
        "open_found": open_found,
        "filtered_found": filtered_found,
        "rate": rate
    }
    
    # Render ending CLI statistics dashboard
    banner.print_summary_dashboard(
        elapsed_time=elapsed_time,
        total_scans=total_probes,
        open_found=open_found,
        filtered_found=filtered_found,
        rate=rate
    )
    
    # Log session execution results
    logger.info(f"Scan finished. Elapsed: {elapsed_time:.2f}s. Probes: {total_probes}. Open: {open_found}. Filtered: {filtered_found}.")
    
    # 4. Generate serialized reports
    if args.output:
        base_name = args.output
        if args.json or (not args.json and not args.csv):
            json_file = f"{base_name}.json"
            path = report.write_json_report(json_file, args.target, results, stats)
            print(f"{banner.SUCCESS} JSON report exported to: {path}")
            logger.info(f"Exported JSON report to {path}")
            
        if args.csv:
            csv_file = f"{base_name}.csv"
            path = report.write_csv_report(csv_file, results)
            print(f"{banner.SUCCESS} CSV report exported to: {path}")
            logger.info(f"Exported CSV report to {path}")
    else:
        # Default report auto-saved if not specified
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        json_file = f"scan_{timestamp}.json"
        path = report.write_json_report(json_file, args.target, results, stats)
        print(f"{banner.SUCCESS} Session summary auto-exported to: {path}")

if __name__ == "__main__":
    main()
