import os
import random
import string
import sys
import time

WIDTH = 80

fake_targets = [
    "proxy-node-17",
    "satellite-uplink",
    "vault-mainframe",
    "auth-cluster",
    "backup-relay",
    "encrypted-host",
    "remote-shell",
    "firewall-gateway",
]

fake_actions = [
    "Injecting payload",
    "Bypassing firewall",
    "Escalating privileges",
    "Spoofing credentials",
    "Decrypting packets",
    "Enumerating ports",
    "Routing through proxy chain",
    "Forging session token",
    "Scanning subnet",
    "Extracting hashes",
]

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def rand_hex(n=8):
    return "".join(random.choice("0123456789ABCDEF") for _ in range(n))

def rand_ip():
    return ".".join(str(random.randint(1, 255)) for _ in range(4))

def rand_str(n=16):
    chars = string.ascii_uppercase + string.digits
    return "".join(random.choice(chars) for _ in range(n))

def type_out(text, delay=0.01):
    for ch in text:
        print(ch, end="", flush=True)
        time.sleep(delay)
    print()

def progress_bar(label, steps=20):
    for i in range(steps + 1):
        bar = "#" * i + "-" * (steps - i)
        percent = int((i / steps) * 100)
        print(f"\r{label:<24} [{bar}] {percent:3d}%", end="", flush=True)
        time.sleep(random.uniform(0.03, 0.08))
    print()

def matrix_burst(lines=25, width=WIDTH):
    chars = string.ascii_letters + string.digits + "{}[]<>/=+-*#@$%"
    for _ in range(lines):
        print("".join(random.choice(chars) for _ in range(width)))
        time.sleep(0.03)

def fake_log_line():
    action = random.choice(fake_actions)
    target = random.choice(fake_targets)
    port = random.randint(20, 9000)
    status = random.choice(["OK", "WARN", "ACCESS GRANTED", "RETRY", "SUCCESS"])
    return f"[{rand_hex(6)}] {action:<22} {target:<18} @ {rand_ip()}:{port:<5} -> {status}"

def show_banner():
    print("=" * WIDTH)
    print("      QUANTUM OVERRIDE TERMINAL v4.9.13".center(WIDTH))
    print("      UNAUTHORIZED ACCESS SIMULATION".center(WIDTH))
    print("=" * WIDTH)
    print()

def main():
    clear()
    show_banner()

    type_out("Initializing ghost tunnel...", 0.03)
    time.sleep(0.3)
    type_out("Connecting to relay nodes...", 0.03)
    time.sleep(0.3)
    type_out("Establishing encrypted shell...", 0.03)
    time.sleep(0.5)

    progress_bar("Proxy chain sync")
    progress_bar("Firewall bypass")
    progress_bar("Packet decryption")
    progress_bar("Privilege escalation")

    print()
    type_out("LIVE STREAM:", 0.04)
    print()

    for _ in range(18):
        print(fake_log_line())
        time.sleep(0.08)

    print()
    type_out("Dumping memory blocks...", 0.03)
    time.sleep(0.4)

    for _ in range(10):
        print(f"0x{rand_hex(8)}  {rand_str(12)}  {rand_str(12)}  0x{rand_hex(8)}")
        time.sleep(0.05)

    print()
    type_out("Rendering encrypted stream...", 0.02)
    matrix_burst()

    print()
    type_out("ACCESS POINT STATUS: ROOT-LIKE SESSION ACQUIRED", 0.025)
    type_out("Downloading confidential archive...", 0.025)
    progress_bar("Archive transfer", 30)

    print()
    for _ in range(8):
        print(f"[{rand_hex(4)}] ARCHIVE_BLOCK::{rand_str(24)}")
        time.sleep(0.05)

    print()
    type_out("Finalizing session...", 0.03)
    time.sleep(0.4)
    type_out("TRACE MASKED // EXIT NODE SEALED // DISCONNECTED", 0.03)
    print("\nSession complete.")

if __name__ == "__main__":
    main()
