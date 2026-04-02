# UDP Communication via Tailscale (Python)

## 📌 Overview

Project ini mendemonstrasikan komunikasi **UDP (User Datagram Protocol)** antara dua device berbeda menggunakan jaringan virtual dari Tailscale.

Sistem terdiri dari:

* **Receiver (Server)** → berjalan di Raspberry Pi
* **Sender (Client)** → berjalan di laptop / komputer lain

Komunikasi dilakukan melalui IP Tailscale (100.x.x.x), sehingga dapat berjalan lintas jaringan tanpa port forwarding.

---

## ⚙️ Requirements

* Python 3.x
* 2 device (contoh: Raspberry Pi & Laptop)
* Tailscale terinstall di kedua device
* Kedua device harus login ke akun Tailscale yang sama

---

## 🌐 Network Setup (Tailscale)

1. Install Tailscale di kedua device:
   https://tailscale.com/download

2. Login ke akun yang sama di kedua device

3. Cek IP Tailscale:

   ```bash
   tailscale ip -4
   ```

4. Pastikan kedua device terhubung:

   ```bash
   ping 100.xxx.xxx.xxx
   ```

---

## 📥 Receiver Setup (Raspberry Pi)

### 1. Buat file `receiver.py`

```python
import socket

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(("0.0.0.0", 5000))

print("Receiver ready...")

while True:
    data, addr = sock.recvfrom(1024)
    print(f"Received: {data.decode()} from {addr}")
    sock.sendto(b"Hello back from receiver!", addr)
```

### 2. Jalankan program

```bash
python3 receiver.py
```

---

## 📤 Sender Setup (Laptop / PC)

### 1. Buat file `sender.py`

```python
import socket

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.settimeout(5)

TARGET_IP = "100.xxx.xxx.xxx"  # Ganti dengan IP Raspberry Pi

sock.sendto(b"Hello from sender!", (TARGET_IP, 5000))

try:
    data, addr = sock.recvfrom(1024)
    print(f"Reply: {data.decode()}")
except socket.timeout:
    print("No response from receiver")

sock.close()
```

### 2. Jalankan program

```bash
python sender.py
```

---

## 🧪 Expected Output

### Receiver:

```
Receiver ready...
Received: Hello from sender! from ('100.xxx.xxx.xxx', port)
```

### Sender:

```
Reply: Hello back from receiver!
```

---

## ⚠️ Troubleshooting

* Pastikan menjalankan program reciver terlebih dahulu baru setelah itu sender, kedua device sudah login Tailscale
* 
