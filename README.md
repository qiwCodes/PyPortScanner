# PyPortScanner

A lightweight TCP port scanner written in Python using the built-in socket library.


## Features

- TCP connect scanning
- Custom target IP address or hostname
- Custom port range
- Configurable target through CLI arguments
- Basic input validation
- Open port detection
- No external dependencies

## Requirements

- Python 3
- Linux, Windows, or macOS

## Usage

```bash
python3 scanner.py 127.0.0.1 --start 7998 --end 8002
```

## Example Output

```text
Scanning 127.0.0.1: 7998-8002
[OPEN] 8000/tcp
Finished. Open ports found: 1
```


## Learning Objectives

This project was developed to practice:

- Python socket programming
- TCP/IP networking
- TCP three-way handshake
- Command-line tool development
- Network reconnaissance fundamentals


## Limitations

- Supports IPv4 and TCP only.
- Uses sequential scanning
- Does not perform service or vulnerability detection.
- Unsuccessful connections do not necessarily indicate closed ports.

## Disclaimer

This tool is  intended for educational purposes and authorized security testing only. Scan only systems that you own or have explicit permission to test.
