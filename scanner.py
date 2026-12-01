import socket
import argparse



def scan_port(target, port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(0.5)

        result = sock.connect_ex((target, port))

        return  result == 0

def main():
    parser = argparse.ArgumentParser(
        description="Simple TCP Port Scanner"
    )

    parser.add_argument("target", help="IPv4 address or hostname")
    parser.add_argument("--start", type=int, default=8000)
    parser.add_argument("--end", type=int, default=8010)
    
    args = parser.parse_args()

    if not 1 <= args.start <= args.end <= 65535:
        parser.error("Port range must be whitin 1-65535")

    try:
        target = socket.gethostbyname(args.target)
    except socket.gaierror:
        parser.error("Unable to resolve target")

    print(f"Scanning {target}: {args.start}-{args.end}")

    open_ports = []

    for port in range(args.start, args.end +1):

        if scan_port(target, port):
            print(f"[OPEN] {port}/tcp")
            open_ports.append(port)

    print(f"Finished. Open ports found: {len(open_ports)}")

if __name__ == "__main__":
    main()
