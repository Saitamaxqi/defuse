import psutil
import winreg
import os
import time

MALWARE_NAME = "maltrack.exe"
REG_NAME = "Mal-Track"
FILE_PATH = r"C:\Users\Ahmed\Documents\maltrack\maltrack.exe"
ATTACKER_IP = "127.0.0.1"


def kill_malware():
    found = False
    for proc in psutil.process_iter(['name', 'pid']):
        try:
            process_name = proc.info['name']
            if process_name and process_name.lower() == MALWARE_NAME.lower():
                proc.kill()
                print(f"[+] Killed process: {process_name} (PID: {proc.info['pid']})")
                found = True
        except Exception as e:
            print(f"[!] Could not inspect or kill a process: {e}")
    if not found:
        print("[-] Malware process not found.")


def remove_registry_value(root, subkey, value_name, label):
    try:
        key = winreg.OpenKey(root, subkey, 0, winreg.KEY_ALL_ACCESS)
        winreg.DeleteValue(key, value_name)
        winreg.CloseKey(key)
        print(f"[+] Removed registry persistence from {label}")
    except FileNotFoundError:
        print(f"[-] No registry entry found in {label}")
    except Exception as e:
        print(f"[!] Failed to remove registry entry from {label}: {e}")


def remove_registry():
    remove_registry_value(
        winreg.HKEY_CURRENT_USER,
        r"Software\Microsoft\Windows\CurrentVersion\Run",
        REG_NAME,
        "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run"
    )

    remove_registry_value(
        winreg.HKEY_CURRENT_USER,
        r"Software\Microsoft\Windows\CurrentVersion\RunOnce",
        REG_NAME,
        "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\RunOnce"
    )

    remove_registry_value(
        winreg.HKEY_LOCAL_MACHINE,
        r"Software\Microsoft\Windows\CurrentVersion\Run",
        REG_NAME,
        "HKLM\\Software\\Microsoft\\Windows\\CurrentVersion\\Run"
    )

    remove_registry_value(
        winreg.HKEY_LOCAL_MACHINE,
        r"Software\Microsoft\Windows\CurrentVersion\RunOnce",
        REG_NAME,
        "HKLM\\Software\\Microsoft\\Windows\\CurrentVersion\\RunOnce"
    )


def delete_file():
    try:
        if os.path.exists(FILE_PATH):
            os.remove(FILE_PATH)
            print(f"[+] Deleted malware file: {FILE_PATH}")
        else:
            print("[-] Malware file not found.")
    except Exception as e:
        print(f"[!] Failed to delete malware file: {e}")


def show_attacker_ip():
    print(f"[+] Attacker IP address: {ATTACKER_IP}")


if __name__ == "__main__":
    print("=== Malware Removal Program Started ===")
    kill_malware()
    time.sleep(1)
    remove_registry()
    delete_file()
    show_attacker_ip()
    print("=== Malware Removal Program Finished ===")