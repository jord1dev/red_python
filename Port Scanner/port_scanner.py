#!/usr/bin/env python3

import socket
import argparse
import sys
import os 
import signal
from concurrent.futures import ThreadPoolExecutor

def def_handler(sig, frame):
    print("\n\n[!] Exiting the script...\n")
    sys.exit(1)

signal.signal(signal.SIGINT, def_handler)

def get_arguments():
    p = argparse.ArgumentParser(description="Port Scanner")
    p.add_argument("-t", "--target", required=True)
    p.add_argument("-p", "--port", required=True)

    return p.parse_args()

def create_socket():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)

    return s

def parse_ports(port_input):
    if "-" in port_input:
        start, end = port_input.split("-")
        return range(int(start), int(end)+1)
    else:
        return [int(port_input)]

def scan_port(target, port):
    s = create_socket()

    try:
        s.connect((target, port))
        print(f"\n[+] Port {port} is OPEN!")
    except (ConnectionRefusedError, socket.timeout):
        pass
    finally:
        s.close()

def port_scanner(target, ports):
    with ThreadPoolExecutor(max_workers=100) as executor:
        for port in ports:
            executor.submit(scan_port, target, port)

def main():
    args = get_arguments()
    ports = parse_ports(args.port)
    port_scanner(args.target, ports)


if __name__ == '__main__':
    main()

# ~ jordi
