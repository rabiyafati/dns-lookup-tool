import socket

import dns_lookup


def test_tells_ips_and_domains_apart():
    assert dns_lookup.is_ip("8.8.8.8")
    assert dns_lookup.is_ip("2001:4860:4860::8888")
    assert not dns_lookup.is_ip("example.com")


def test_forward_removes_duplicates(monkeypatch):
    row = (socket.AF_INET, socket.SOCK_STREAM, 6, "", ("192.0.2.1", 0))
    monkeypatch.setattr(socket, "getaddrinfo", lambda *a, **k: [row, row])
    assert dns_lookup.lookup("example.com") == ["Forward lookup: example.com", "  IPv4: 192.0.2.1"]


def test_reverse(monkeypatch):
    monkeypatch.setattr(socket, "gethostbyaddr", lambda ip: ("dns.example", [], [ip]))
    assert dns_lookup.lookup("192.0.2.1")[1] == "  Hostname: dns.example"


def test_missing_ptr_record_gives_a_message(monkeypatch):
    def fail(ip):
        raise socket.herror(1, "Unknown host")
    monkeypatch.setattr(socket, "gethostbyaddr", fail)
    assert dns_lookup.lookup("192.0.2.1")[0] == "Lookup failed: 192.0.2.1"
