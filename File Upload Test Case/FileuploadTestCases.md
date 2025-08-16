# 📁 File Upload Vulnerability Test Cases

A curated collection of payloads and test cases designed for testing file upload vulnerabilities in web applications. This repository serves as a practical resource for security researchers, penetration testers, and developers.



---

## ⚠️ Disclaimer

The payloads and methods described here are for **educational and authorized security testing purposes only**. Using these test cases against systems you do not have explicit permission to test is illegal. The author is not responsible for any misuse or damage caused by the information in this repository. **Always act ethically and responsibly.**

---

## 📖 How to Use This Repository

1.  **Identify the Target:** Analyze the file upload functionality of the application you are authorized to test.
2.  **Understand the Validation:** Determine what kind of client-side and server-side validation is in place (e.g., checking file extensions, MIME types, or file content).
3.  **Select a Payload:** Choose a relevant test case from the categories below based on the validation you are trying to bypass. The files in this repository are named descriptively (e.g., `shell.php.jpg`).
4.  **Execute the Test:** Attempt to upload the malicious file. You may need to use a web proxy like **Burp Suite** or **OWASP ZAP** to intercept and modify the request, especially for bypassing `Content-Type` validation.
5.  **Verify the Upload:** Check if the file was successfully uploaded to the server and if you can access it. The final goal is often to achieve code execution or another impact like Cross-Site Scripting (XSS).

---

## 🧪 Test Case Categories

The test cases are organized by the type of validation bypass they are designed to achieve.

### 1. File Extension Bypasses

This technique is used when the server relies on checking the file's extension to determine if it's safe.

* **Double Extensions:** Appending a legitimate extension after the malicious one.
    * `shell.php.jpg`
    * `shell.aspx.png`
* **Case Sensitivity:** Using mixed-case letters in the extension.
    * `shell.PhP`
    * `shell.AsPx`
* **Alternative Executable Extensions:** Using less common but still executable extensions for a given technology.
    * **PHP:** `.phtml`, `.php3`, `.php4`, `.php5`, `.phar`
    * **ASP/ASP.NET:** `.cer`, `.asa`, `.aspx`
* **Trailing Characters:** Appending trailing dots or spaces (can bypass some regex filters).
    * `shell.php.`
    * `shell.php ` (URL encoded: `shell.php%20`)
* **Null Byte Injection (Legacy):** Tricking the server into ignoring the latter part of the filename.
    * `shell.php%00.jpg`

### 2. Content-Type (MIME) Bypasses

This is used when the server trusts the `Content-Type` header sent by the client.

* **Method:** Upload a file with a malicious extension (e.g., `shell.php`) but change the `Content-Type` header in the request to a permitted type.
    * `Content-Type: image/jpeg`
    * `Content-Type: image/png`
    * `Content-Type: application/pdf`
    * `Content-Type: application/file-extension example bat/exe `

### 3. Malicious File Content & Polyglots

These payloads are valid files of one type (like an image) but also contain executable code.

* **EXIF Metadata:** Hiding malicious code (e.g., PHP tags) inside the metadata of an image file (e.g., JPEG, GIF).
* **Polyglot Files:** A single file that is a valid image *and* a valid script. When rendered as an image it appears normal, but when executed by the server, it runs the malicious code.
* **SVG Uploads for XSS:** Scalable Vector Graphics (SVG) files are XML-based and can contain embedded JavaScript. If the server allows SVG uploads and serves them directly, it can lead to Stored XSS.
    * Example payload inside an `.svg` file: `<svg xmlns="http://www.w3.org/2000/svg" onload="alert('XSS')"/>`

### 4. Server Misconfiguration & Other Techniques

* **Directory Traversal:** Using `../` to try and save the file outside of the intended directory.
    * Filename: `../../uploads/shell.php`
* **.htaccess Overwrite:** If the server is Apache and allows `.htaccess` file uploads, you can overwrite it with rules to execute non-executable files as scripts.
    * Example `.htaccess` content: `AddType application/x-httpd-php .jpg` (This would make the server execute `.jpg` files as PHP).

### 5. Client & Error Handling
- Disable or bypass **JavaScript validation**  
- Ensure server-side revalidation exists  
- Upload invalid files and review **error messages**  
- Confirm no sensitive information or stack traces are leaked  

### 6. Authentication & Authorization
- Test if unauthenticated users can upload files  
- Test if low-privileged users can upload restricted files  
- Check **IDOR** vulnerabilities in accessing others’ uploaded files  

### 7. Malware & Antivirus Evasion
- Upload **EICAR test file** for AV detection check
  ``` X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H* ```  
- Attempt **obfuscation** of malicious payload (e.g., base64, embedding in PDF)  

### 8. Business Logic Abuse
- Upload multiple files when only one allowed  
- Test duplicate filenames for overwrites  
- Attempt upload of **symbolic links / shortcuts**  

### 9. Big file
- Upload big file on the server  
- Test if any limitation is implemeted  
- You can use the https://testfile.org/ to download Big test files
  
  
## 📜 License

Distributed under the MIT License. See the `LICENSE` file for more information.