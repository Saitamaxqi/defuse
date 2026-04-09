🛡️ Malware Removal Program – Defuse Project
📌 Overview

This project focuses on analyzing and removing a Windows-based malware sample in a controlled virtual environment. The malware was observed to create persistence through the Windows Registry and maintain execution through system startup.

A Python-based removal program was developed to detect, terminate, and fully remove the malware from the system.

⚙️ Program Functionality

The malware removal program performs the following actions:

Process Termination
Scans all running processes
Identifies malware processes (maltrack.exe and mal-track.exe)
Terminates them if active
Persistence Removal
Checks registry locations:
HKCU\Software\Microsoft\Windows\CurrentVersion\Run
HKLM\Software\Microsoft\Windows\CurrentVersion\Run
RunOnce keys
Deletes the malicious registry entry (Mal-Track)
File Deletion
Removes malware files from:
C:\Users\Ahmed\Documents\maltrack\maltrack.exe
C:\Users\Ahmed\Downloads\mal-track.exe
Attacker Information

Displays attacker IP address:

127.0.0.1
🔍 Malware Analysis Walkthrough
1. Environment Setup
A Windows 10 virtual machine was created
The system was isolated to prevent external impact
A clean snapshot was taken before execution
2. Baseline Analysis

Before running the malware:

No suspicious processes were found
No abnormal startup entries existed
Registry Run keys contained only legitimate entries
3. Malware Execution

After executing the malware:

A process (maltrack.exe / mal-track.exe) appeared

A new registry entry was created:

HKCU\Software\Microsoft\Windows\CurrentVersion\Run
Name: Mal-Track
Value: C:\Users\Ahmed\Documents\maltrack\maltrack.exe
The malware copied itself into the Documents directory
4. Removal Process

The removal program was executed and successfully:

Terminated malware processes (if active)
Removed registry persistence
Deleted all malware files
5. Verification

After running the program:

No malware process remained in Task Manager
Registry entry was removed
Malware files were deleted
🛡️ Remediation Recommendations

To prevent similar malware infections:

Use endpoint protection (antivirus/EDR)
Monitor registry startup locations
Restrict user permissions (least privilege)
Avoid executing unknown files
Keep systems updated with security patches
📧 Malware Mitigation Report Email

Subject: Malware Analysis Report: Mitigation of Mal-Track

Dear Security Team,

A malware sample identified as "Mal-Track" was analyzed and successfully mitigated in a controlled environment.

Summary:
The malware established persistence by creating a registry entry in the Windows Run key and executed as a background process. It also created a copy of itself in the user’s Documents directory.

Proof of Mitigation:
The malware process was terminated, the registry persistence entry was removed, and all related files were deleted from the system.

Attacker Information:
The malware communicated with the following IP address:
127.0.0.1

Please let me know if further details are required.

Best regards,
Ahmed

⚖️ Ethical Considerations
The malware was executed only in an isolated virtual machine
No real systems or networks were affected
The analysis was conducted strictly for educational purposes
Malware samples were not shared or distributed