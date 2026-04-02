import socket

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

TARGET_IP = "x.x.x.x"  # IP Tailscale Reciver

sock.sendto(b"Hello from sender!", (TARGET_IP, 5000))

data, addr = sock.recvfrom(1024)
print(f"Reply: {data.decode()}")

sock.close()
