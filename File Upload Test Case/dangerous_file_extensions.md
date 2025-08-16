# ⚠️ Dangerous File Extensions

This document lists dangerous file extensions that could harm applications or devices across multiple platforms (Windows, Linux, macOS, iOS/iPadOS, Android).  
It serves as a reference for security analysts and developers to **restrict file uploads** and enforce proper validation.

---

## 🖥️ Windows

- **Executables & Installers**
  - `.exe` – Standard Windows executable
  - `.msi` – Windows installer package
  - `.bat`, `.cmd` – Batch scripts
  - `.com` – Old executable format

- **Scripts & Macros**
  - `.vbs`, `.vbe` – VBScript
  - `.js`, `.jse` – JavaScript (via WScript/CScript)
  - `.wsf`, `.wsc` – Windows Script Files
  - `.ps1` – PowerShell script

- **Others**
  - `.dll` – Dynamic Link Library
  - `.scr` – Screensaver (actually executable)
  - `.cpl` – Control Panel applet
  - `.reg` – Registry modification script

---

## 🐧 Linux / Unix

- **Executables**
  - No extension required (`chmod +x file`)
  - `.out` – Compiled executables
  - `.bin` – Binary files

- **Scripts**
  - `.sh` – Shell script
  - `.bash`, `.zsh`, `.ksh` – Shell-specific scripts
  - `.pl` – Perl script
  - `.py` – Python script
  - `.rb` – Ruby script
  - `.cgi` – Common Gateway Interface script

- **Shared Libraries**
  - `.so` – Shared object library

---

## 🍏 macOS

- **Apps & Executables**
  - `.app` – Application bundle
  - `.dmg` – Disk image (installer)
  - `.pkg` – Installer package

- **Scripts**
  - `.sh`, `.command` – Executable shell script
  - `.scpt` – AppleScript

- **Libraries**
  - `.dylib` – Dynamic library

---

## 📱 iOS / iPadOS

- **Dangerous File Types**
  - `.ipa` – iOS app package
  - `.mobileconfig` – Configuration profile (VPN, WiFi, cert hijack)
  - `.plist` – Property list (insecure parsing risk)

- **Document Exploits**
  - `.svg` – XSS payloads
  - `.pdf` – Embedded JavaScript or exploits

---

## 🤖 Android

- **Executables**
  - `.apk` – Android app package
  - `.dex` – Dalvik executable

- **Config/Exploit Carriers**
  - `.jar` – Java archive
  - `.so` – Shared object libraries

- **Documents**
  - `.pdf` – Exploitable readers
  - `.html`, `.js` – Malicious web payloads

---

## 📂 Cross-Platform Dangerous Types

- **Server-Side Scripts**
  - `.php`, `.asp`, `.aspx`, `.jsp`

- **Client-Side Scripts**
  - `.html`, `.htm`, `.js`

- **Office & Document Files**
  - `.doc`, `.docx`, `.docm`
  - `.xls`, `.xlsx`, `.xlsm`
  - `.ppt`, `.pptm`
  - `.rtf`
  - `.pdf`

- **Archives**
  - `.zip`, `.rar`, `.7z`, `.tar`, `.gz`
  - (zip bombs and traversal payloads)

---

## 🚫 High-Risk Extensions to Block

```txt
.exe, .msi, .bat, .cmd, .com, .scr, .dll, .cpl, .reg
.vbs, .vbe, .js, .jse, .wsf, .wsc, .ps1
.sh, .bash, .pl, .py, .rb, .cgi, .so, .out, .bin
.app, .dmg, .pkg, .command, .scpt, .dylib
.ipa, .mobileconfig, .plist
.apk, .dex, .jar
.php, .asp, .aspx, .jsp, .html, .htm
.docm, .xlsm, .pptm, .rtf, .pdf
.zip, .rar, .7z, .tar, .gz
```

---

## ✅ Best Practices for Secure File Upload

- Use **whitelisting** (only allow `.jpg`, `.png`, `.pdf`, etc.)
- Validate **MIME type** and **file magic bytes**
- Store uploaded files **outside webroot**
- Rename files to safe names and strip special characters

---
---

You can use ZIP [file validation](https://github.com/adityasingh108/tools/blob/master/File%20Upload%20Test%20Case/test_upload_files.zip) to ensure that all potentially dangerous file extensions are detected and blocked before extraction or upload
---
