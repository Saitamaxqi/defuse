import os
import time
import psutil
import winreg

MALWARE_NAME = "maltrack.exe"
REG_NAME = "Mal-Track"
FILE_PATH = r"C:\Users\Ahmed\Documents\maltrack\maltrack.exe"
ATTACKER_IP = "127.0.0.1"


def normalize_path(p):
    if not p:
        return ""
    return os.path.normcase(os.path.normpath(p.strip().strip('"')))


def kill_malware():
    print("[*] Scanning processes...")
    killed_any = False
    target_path = normalize_path(FILE_PATH)

    for proc in psutil.process_iter(['pid', 'name', 'exe', 'cmdline']):
        try:
            pid = proc.info.get('pid')
            name = proc.info.get('name') or ""
            exe = proc.info.get('exe') or ""
            cmdline = " ".join(proc.info.get('cmdline') or [])

            name_match = name.lower() == MALWARE_NAME.lower()
            exe_match = normalize_path(exe) == target_path
            cmd_match = target_path and target_path in normalize_path(cmdline)

            if name_match or exe_match or cmd_match:
                print(f"[+] Found malware process: PID={pid}, Name={name}, EXE={exe}")
                proc.kill()
                try:
                    proc.wait(timeout=3)
                except psutil.TimeoutExpired:
                    print(f"[!] Process PID={pid} did not exit in time.")
                else:
                    print(f"[+] Killed process PID={pid}")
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
            ok = delete_registry_value(
                root,
                subkey,
                REG_NAME,
                wow_flag,
                f"{label} ({wow_name})"
            )
            if ok:
                removed_any = True

    if not removed_any:
        print("[-] No registry persistence removed.")


def delete_file():
    print("[*] Deleting malware file...")
    try:
        if os.path.exists(FILE_PATH):
            os.remove(FILE_PATH)
            print(f"[+] Deleted file: {FILE_PATH}")
        else:
            print("[-] Malware file not found.")
    except PermissionError as e:
        print(f"[!] File delete permission error: {e}")
    except Exception as e:
        print(f"[!] Failed to delete file: {e}")


def show_attacker_ip():
    print(f"[+] Attacker IP address: {ATTACKER_IP}")


if __name__ == "__main__":
    print("=== Malware Removal Program Started ===")
    kill_malware()
    time.sleep(2)
    remove_registry()
    time.sleep(1)
    kill_malware()
    delete_file()
    show_attacker_ip()
    print("=== Malware Removal Program Finished ===")