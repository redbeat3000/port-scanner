#!/usr/bin/env python3
"""
Port & Service Scanner with Banner Grabbing
Author: Blessing Nyaberi Hamisi
Date: 2025-08-22
"""

import socket
import argparse
from concurrent.futures import ThreadPoolExecutor

def scan_port(host, port, timeout=1):
    """Attempt to connect to a port and grab service banner if possible."""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        result = sock.connect_ex((host, port))
        if result == 0:
            try:
                banner = sock.recv(1024).decode().strip()
            except Exception:
                banner = "No banner"
            return (port, banner)
        sock.close()
    except Exception:
        pass
    return None

def scan_host(host, ports, threads=50):
    """Scan a host for open ports."""
    results = []
    with ThreadPoolExecutor(max_workers=threads) as executor:
        futures = [executor.submit(scan_port, host, port) for port in ports]
        for f in futures:
            res = f.result()
            if res:
                results.append(res)
    return results

def main():
    parser = argparse.ArgumentParser(description="Simple Port & Service Scanner with Banner Grabbing")
    parser.add_argument("host", help="Target host to scan")
    parser.add_argument("-p", "--ports", default="1-1024", help="Port range, e.g. 1-65535")
    parser.add_argument("-t", "--threads", type=int, default=50, help="Number of threads (default: 50)")
    args = parser.parse_args()

    # Parse port range
    start_port, end_port = map(int, args.ports.split("-"))
    ports = range(start_port, end_port + 1)

    print(f"\n[+] Scanning {args.host} from port {start_port} to {end_port}...\n")
    open_ports = scan_host(args.host, ports, args.threads)

    if open_ports:
        print("[+] Open ports:")
        for port, banner in open_ports:
            print(f"  {port}/tcp  -->  {banner}")
    else:
        print("[-] No open ports found.")

if __name__ == "__main__":
    main()
