import os
import time
import psutil
import winreg

MALWARE_NAMES = ["maltrack.exe", "mal-track.exe"]
REG_NAME = "Mal-Track"
ATTACKER_IP = "127.0.0.1"

FILE_PATHS = [
    r"C:\Users\Ahmed\Documents\maltrack\maltrack.exe",
    r"C:\Users\Ahmed\Downloads\mal-track\mal-track.exe"
]


def normalize_path(path):
    if not path:
        return ""
    return os.path.normcase(os.path.normpath(path.strip().strip('"')))


def kill_malware():
    print("[*] Scanning processes...")
    killed_any = False
    normalized_targets = [normalize_path(path) for path in FILE_PATHS]

    for proc in psutil.process_iter(['pid', 'name', 'exe', 'cmdline']):
        try:
            pid = proc.info.get('pid')
            name = (proc.info.get('name') or "").lower()
            exe = normalize_path(proc.info.get('exe') or "")
            cmdline = normalize_path(" ".join(proc.info.get('cmdline') or []))

            name_match = name in [n.lower() for n in MALWARE_NAMES]
            exe_match = exe in normalized_targets
            cmd_match = any(target and target in cmdline for target in normalized_targets)

            if name_match or exe_match or cmd_match:
                print(f"[+] Found malware process: PID={pid}, Name={proc.info.get('name')}, EXE={proc.info.get('exe')}")
                proc.kill()
                try:
                    proc.wait(timeout=3)
                    print(f"[+] Killed process PID={pid}")
                except psutil.TimeoutExpired:
                    print(f"[!] Process PID={pid} did not exit in time.")
                killed_any = True

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
        except Exception as e:
            print(f"[!] Process inspection error: {e}")

    if not killed_any:
        print("[-] No matching malware process found.")


def delete_registry_value(root, subkey, value_name, wow_flag, label):
    try:
        key = winreg.OpenKey(root, subkey, 0, winreg.KEY_ALL_ACCESS | wow_flag)
        try:
            current_value, _ = winreg.QueryValueEx(key, value_name)
            print(f"[+] Found registry value in {label}: {value_name} = {current_value}")
        except FileNotFoundError:
            print(f"[-] Value not present in {label}")
            winreg.CloseKey(key)
            return False

        winreg.DeleteValue(key, value_name)
        winreg.CloseKey(key)
        print(f"[+] Removed registry value from {label}")
        return True

    except FileNotFoundError:
        print(f"[-] Key not found: {label}")
        return False
    except PermissionError as e:
        print(f"[!] Permission denied in {label}: {e}")
        return False
    except Exception as e:
        print(f"[!] Failed in {label}: {e}")
        return False


def remove_registry():
    print("[*] Checking registry persistence...")
    locations = [
        (winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Run", "HKCU Run"),
        (winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\RunOnce", "HKCU RunOnce"),
        (winreg.HKEY_LOCAL_MACHINE, r"Software\Microsoft\Windows\CurrentVersion\Run", "HKLM Run"),
        (winreg.HKEY_LOCAL_MACHINE, r"Software\Microsoft\Windows\CurrentVersion\RunOnce", "HKLM RunOnce"),
    ]

    wow_flags = [
        (0, "native"),
        (getattr(winreg, "KEY_WOW64_64KEY", 0), "64-bit"),
        (getattr(winreg, "KEY_WOW64_32KEY", 0), "32-bit"),
    ]

    removed_any = False

    for root, subkey, label in locations:
        for wow_flag, wow_name in wow_flags:
            removed = delete_registry_value(
                root,
                subkey,
                REG_NAME,
                wow_flag,
                f"{label} ({wow_name})"
            )
            if removed:
                removed_any = True

    if not removed_any:
        print("[-] No registry persistence removed.")


def delete_files():
    print("[*] Deleting malware files...")
    deleted_any = False

    for path in FILE_PATHS:
        try:
            if os.path.exists(path):
                os.remove(path)
                print(f"[+] Deleted file: {path}")
                deleted_any = True
            else:
                print(f"[-] File not found: {path}")
        except PermissionError as e:
            print(f"[!] File delete permission error for {path}: {e}")
        except Exception as e:
            print(f"[!] Failed to delete {path}: {e}")

    if not deleted_any:
        print("[-] No malware files were deleted.")


def show_attacker_ip():
    print(f"[+] Attacker IP address: {ATTACKER_IP}")


if __name__ == "__main__":
    print("=== Malware Removal Program Started ===")
    kill_malware()
    time.sleep(2)
    remove_registry()
    time.sleep(1)
    kill_malware()
    delete_files()
    show_attacker_ip()
    print("=== Malware Removal Program Finished ===")