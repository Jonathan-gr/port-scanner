
import socket
from colorama import Fore, Style, init

init(autoreset=True)

common_ports = {
    20: "FTP (File Transfer - Data)",
    21: "FTP (File Transfer - Control)",
    22: "SSH (Secure Shell)",
    23: "Telnet (Unsecure Remote Login)",
    25: "SMTP (Email Sending)",
    53: "DNS (Domain Name System)",
    67: "DHCP (Server)",
    68: "DHCP (Client)",
    80: "HTTP (Web Traffic)",
    110: "POP3 (Email Retrieval)",
    445: "SMB (Windows File Sharing)",
    143: "IMAP (Email Retrieval)",
    161: "SNMP (Network Management)",
    389: "LDAP (Directory Services)",
    443: "HTTPS (Secure Web Traffic)",
    3306: "MySQL Database",
    3389: "RDP (Remote Desktop Protocol)",
    5432: "PostgreSQL Database",
    6379: "Redis (In-Memory Database)",
    27017: "MongoDB"
}


def scan_ports(target):
    print(f"Scanning {target}...")
    for port_num,port_name in common_ports.items():
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)  # short timeout for faster scans
        result = sock.connect_ex((target, port_num))
        if result == 0:
            print(Fore.RED + f"Port {port_num} {port_name} is OPEN")
        else:
            print(Fore.GREEN + f"Port {port_num} {port_name} is CLOSED")
        sock.close()

if __name__ == "__main__":
    target_host = "127.0.0.1"  # replace with target IP or domain

    scan_ports(target_host)
