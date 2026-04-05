import platform
import psutil
import socket

def get_system_info():
    print("\n===== System Information =====\n")

    # OS Info
    print(f"OS          : {platform.system()} {platform.version()}")

    # CPU Info
    print(f"CPU         : {platform.processor()}")
    print(f"CPU Cores   : {psutil.cpu_count(logical=True)}")

    # RAM Info
    ram = psutil.virtual_memory()
    print(f"RAM         : {round(ram.total / (1024**3), 2)} GB")

    # IP Info
    hostname = socket.gethostname()
    ip_address = socket.gethostbyname(hostname)
    print(f"IP Address  : {ip_address}")

    print("\n==============================\n")


if __name__ == "__main__":
    get_system_info()