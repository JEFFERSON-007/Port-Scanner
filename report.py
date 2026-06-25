"""
Report serialization (JSON, CSV) and standard file logging functionality.
"""
import os
import json
import csv
import logging
from datetime import datetime
from typing import List, Dict, Any
from config import DEFAULT_REPORT_DIR, DEFAULT_LOG_FILE

def setup_logger(log_file: str = DEFAULT_LOG_FILE) -> logging.Logger:
    """
    Sets up a file-based logger to record the details of scanning operations.
    """
    logger = logging.getLogger("PortScanner")
    logger.setLevel(logging.INFO)
    
    # Clean previous handlers to avoid duplicate logs
    if logger.hasHandlers():
        logger.handlers.clear()
        
    file_handler = logging.FileHandler(log_file, encoding='utf-8')
    formatter = logging.Formatter('%(asctime)s - [%(levelname)s] - %(message)s')
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)
    
    return logger

def write_json_report(filename: str, target: str, results: List[Dict[str, Any]], stats: Dict[str, Any]) -> str:
    """
    Saves scan metadata and target result mapping to a JSON report.
    """
    # If the user specified a path, resolve it directly. Otherwise, place it in DEFAULT_REPORT_DIR.
    if "/" in filename or "\\" in filename or os.path.isabs(filename):
        filepath = os.path.abspath(filename)
    else:
        filepath = os.path.abspath(os.path.join(DEFAULT_REPORT_DIR, filename))
        
    parent_dir = os.path.dirname(filepath)
    if parent_dir and not os.path.exists(parent_dir):
        os.makedirs(parent_dir)
    
    report_data = {
        "scan_metadata": {
            "target_raw": target,
            "timestamp": datetime.now().isoformat(),
            "elapsed_time_seconds": round(stats.get("elapsed_time", 0.0), 3),
            "total_probes_sent": stats.get("total_scans", 0),
            "open_ports_found": stats.get("open_found", 0),
            "filtered_ports_found": stats.get("filtered_found", 0),
            "scan_rate_probes_per_sec": round(stats.get("rate", 0.0), 2)
        },
        "results": results
    }
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(report_data, f, indent=4)
        
    return filepath

def write_csv_report(filename: str, results: List[Dict[str, Any]]) -> str:
    """
    Saves scan result fields to a structured CSV format.
    """
    # If the user specified a path, resolve it directly. Otherwise, place it in DEFAULT_REPORT_DIR.
    if "/" in filename or "\\" in filename or os.path.isabs(filename):
        filepath = os.path.abspath(filename)
    else:
        filepath = os.path.abspath(os.path.join(DEFAULT_REPORT_DIR, filename))
        
    parent_dir = os.path.dirname(filepath)
    if parent_dir and not os.path.exists(parent_dir):
        os.makedirs(parent_dir)
        
    headers = ["host", "port", "state", "service", "banner"]
    
    with open(filepath, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        for row in results:
            writer.writerow({
                "host": row.get("host"),
                "port": row.get("port"),
                "state": row.get("state"),
                "service": row.get("service"),
                "banner": row.get("banner")
            })
            
    return filepath

