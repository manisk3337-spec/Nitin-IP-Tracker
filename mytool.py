import sys
import ipaddress

def banner():
    print("=" * 45)
    print("            NITIN IP TOOL")
    print("=" * 45)

banner()

if len(sys.argv) != 3:
    print("\nUsage:")
    print("python3 mytool.py P <IP>    -> Private/Public")
    print("python3 mytool.py V <IP>    -> IP Version")
    print("python3 mytool.py A <IP>    -> ALL Information")
    sys.exit(0)

mode = sys.argv[1].upper()
target = sys.argv[2]

try:
    ip = ipaddress.ip_address(target)

    print("\n[+] Target Loaded")
    print(f"[*] IP Address: {ip}")

    if mode == "P":
        if ip.is_private:
            print("[*] This is a Private IP Address")
        else:
            print("[*] This is a Public IP Address")

    elif mode == "V":
        print(f"[*] IP Version: {ip.version}")

    elif mode == "A":
        print(f"[*] IP Version: {ip.version}")

        if ip.is_private:
            print("[*] This is a Private IP Address")
        else:
            print("[*] This is a Public IP Address")

    else:
        print("[-] Invalid Mode. Use P, V, or A.")

    print("\n[+] Completed")

except ValueError:
    print("\n[-] Invalid IP Address")