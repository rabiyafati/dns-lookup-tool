# DNS Lookup Tool

![Tests](https://github.com/rabiyafati/dns-lookup-tool/actions/workflows/tests.yml/badge.svg)

A Python tool that finds the IP addresses of a domain (forward lookup) and the hostname of an IP address (reverse lookup). It needs no extra libraries.

## Run it

You need Python 3.

```bash
git clone https://github.com/rabiyafati/dns-lookup-tool.git
cd dns-lookup-tool
python dns_lookup.py github.com 127.0.0.1
```

Example output (your addresses may differ):

```
Forward lookup: github.com
  IPv4: 140.82.112.3
Reverse lookup: 127.0.0.1
  Hostname: localhost
```

Run `python dns_lookup.py` with nothing after it to type names one by one.

## How it works

1. `ipaddress` checks whether the input is an IP address or a domain.
2. For a domain, `socket.getaddrinfo` asks for its IPv4 and IPv6 addresses.
3. For an IP address, `socket.gethostbyaddr` asks for its hostname.

Reverse lookup works only if the owner of the IP address has set a PTR record, so a failed reverse lookup is not always an error.

## Run the tests

```bash
pip install pytest
python -m pytest
```

## Next steps

- Show MX, CNAME and TXT records with the dnspython library
- Read a list of domains from a file
