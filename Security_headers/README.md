# Security Header Audit Tool

A Python-based CLI tool for security analysts to efficiently evaluate **web applications** and **API endpoints** for missing or misconfigured HTTP security headers.  
The tool supports **concurrent scanning**, **CORS checks**, **redirect tracking**, and outputs results in **console (Rich-powered)**, **CSV**, or **JSON** formats.

---

## Features

- **Asynchronous & Fast** — Uses `httpx` with configurable concurrency.
- **Security Headers Analysis** — Checks for:
  - `Strict-Transport-Security` (HSTS)
  - `Content-Security-Policy` (CSP)
  - `X-Content-Type-Options`
  - `X-Frame-Options`
  - `Referrer-Policy`
  - `Permissions-Policy`
  - `Cross-Origin-Opener-Policy` (COOP)
  - `Cross-Origin-Resource-Policy` (CORP)
  - `Cross-Origin-Embedder-Policy` (COEP)
  - `Cache-Control`
  - `Server` (server banner exposure)
- **CORS Validation** — Checks for insecure `Access-Control-*` configurations.
- **Beautiful Console Output** — Styled with `rich` tables and color-coded verdicts.
- **Multiple Outputs** — Console, CSV, JSON.
- **Redirect Tracking** — See full redirect chains.
- **HTTPS Enforcement** — Flags if HTTPS is not enforced.

---

## Installation

1. **Clone or Download** the script:
   ```bash
   git clone https://github.com/yourusername/security-header-audit.git
   cd security-header-audit
