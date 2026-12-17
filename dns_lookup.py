"""DNS Lookup Tool: domain to IP (forward) and IP to hostname (reverse).

Usage:
    python dns_lookup.py example.com
    python dns_lookup.py 8.8.8.8
    python dns_lookup.py example.com 8.8.8.8
"""
import ipaddress
import socket
import sys


def is_ip(text):
    """Return True if the text is an IPv4 or IPv6 address."""
    try:
        ipaddress.ip_address(text)
        return True
    except ValueError:
        return False


def forward_lookup(domain):
    """Domain to IP. Returns a sorted list, because a domain can have many IPs."""
    results = socket.getaddrinfo(domain, None, type=socket.SOCK_STREAM)
    # Each result ends with an address tuple, and the IP is its first item.
    return sorted({result[4][0] for result in results})


def reverse_lookup(ip):
    """IP to hostname. Works only if the IP's owner has set a PTR record."""
    hostname, _aliases, _ips = socket.gethostbyaddr(ip)
    return hostname


def lookup(text):
    """Choose the right lookup and return the lines to print."""
    text = text.strip()
    try:
        if is_ip(text):
            return [f"Reverse lookup: {text}", f"  Hostname: {reverse_lookup(text)}"]
        lines = [f"Forward lookup: {text}"]
        for ip in forward_lookup(text):
            kind = "IPv6" if ":" in ip else "IPv4"
            lines.append(f"  {kind}: {ip}")
        return lines
    except (OSError, UnicodeError) as error:
        # OSError covers both DNS errors: gaierror (forward) and herror (reverse).
        return [f"Lookup failed: {text}", f"  Reason: {error}"]


def main():
    targets = sys.argv[1:]
    if targets:
        for target in targets:
            print("\n".join(lookup(target)))
        return

    print("Type a domain or an IP address. Press Enter on an empty line to stop.")
    while True:
        target = input("> ").strip()
        if not target:
            break
        print("\n".join(lookup(target)))


if __name__ == "__main__":
    main()
