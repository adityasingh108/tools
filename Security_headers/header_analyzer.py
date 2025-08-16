#!/usr/bin/env python3

import requests
import argparse
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text

# --- Configuration: Headers to check ---
# This dictionary contains the security headers to analyze.
# Key: Header name (lowercase for case-insensitive matching).
# Value: A dictionary with a description and a recommended configuration.
SECURITY_HEADERS = {
    'strict-transport-security': {
        'description': 'Enforces secure (HTTPS) connections to the server.',
        'recommendation': 'Implement HSTS to prevent man-in-the-middle attacks. Example: "max-age=31536000; includeSubDomains"'
    },
    'content-security-policy': {
        'description': 'Helps prevent Cross-Site Scripting (XSS) and other code injection attacks.',
        'recommendation': 'Implement a strict CSP to control which resources can be loaded. This is a critical defense mechanism.'
    },
    'x-frame-options': {
        'description': 'Protects against clickjacking attacks by controlling if the page can be embedded in an <iframe>.',
        'recommendation': 'Set to "SAMEORIGIN" or "DENY" to prevent your site from being framed by malicious actors.'
    },
    'x-content-type-options': {
        'description': 'Prevents browsers from MIME-sniffing a response away from the declared Content-Type.',
        'recommendation': 'Set this header to "nosniff" to protect against MIME-sniffing vulnerabilities.'
    },
    'referrer-policy': {
        'description': 'Controls how much referrer information should be included with requests.',
        'recommendation': 'Set a policy like "strict-origin-when-cross-origin" or "no-referrer" to avoid leaking sensitive URL data.'
    },
    'permissions-policy': {
        'description': 'Allows a site to control which browser features and APIs can be used.',
        'recommendation': 'Define a policy to disable features not in use to reduce the attack surface. Example: "microphone=(), geolocation=()"'
    },
    'x-xss-protection': {
        'description': '[Deprecated] Stops pages from loading when reflected XSS attacks are detected.',
        'recommendation': 'Modern browsers recommend a strong Content-Security-Policy instead. Set to "0" to disable the browser\'s filter.'
    }
}

# Initialize the rich console for beautiful printing
console = Console()

def analyze_headers(url: str):
    """
    Fetches a URL, analyzes its security headers, and prints a report.

    Args:
        url (str): The target URL to analyze.
    """
    console.print(Panel(f"Analyzing headers for: [bold blue]{url}[/bold blue]", title="Target", expand=False))

    try:
        # Set a common user-agent to mimic a browser
        http_headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}
        
        # Make the request
        response = requests.get(url, headers=http_headers, timeout=10, allow_redirects=True)
        response.raise_for_status()  # Raise an HTTPError for bad responses (4xx or 5xx)

        response_headers = response.headers

        # Report basic response info
        console.print(f"\n[bold]✅ Final URL:[/bold] [link={response.url}]{response.url}[/link]")
        console.print(f"[bold]✅ HTTP Status Code:[/bold] [green]{response.status_code}[/green]")
        if response.history:
            console.print(f"[bold]↪️ Redirects:[/bold] {len(response.history)} redirect(s) occurred.")

        # Prepare the results table
        table = Table(title="\nSecurity Header Analysis", title_style="bold magenta")
        table.add_column("Header", style="cyan", no_wrap=True)
        table.add_column("Status", justify="center")
        table.add_column("Value / Recommendation")

        # Analyze each security header
        for header, info in SECURITY_HEADERS.items():
            if header in response_headers:
                # Header is present
                status_text = Text("✔ Present", style="bold green")
                value_text = Text(response_headers[header], style="bright_green")
                table.add_row(header.title(), status_text, value_text)
            else:
                # Header is missing
                status_text = Text("✖ Missing", style="bold red")
                recommendation_text = Text(info['recommendation'], style="yellow")
                table.add_row(header.title(), status_text, recommendation_text)

        console.print(table)
        console.print("\n[italic]Disclaimer: This tool provides a basic check and is not a substitute for a comprehensive security audit.[/italic]")

    except requests.exceptions.RequestException as e:
        console.print(f"\n[bold red]Error:[/bold red] Could not retrieve the URL. Please check the address and your network connection.")
        console.print(f"[italic red]Details: {e}[/italic red]")
    except Exception as e:
        console.print(f"\n[bold red]An unexpected error occurred:[/bold red] {e}")

def main():
    """
    Parses command-line arguments and initiates the header analysis.
    """
    parser = argparse.ArgumentParser(
        description="A tool to analyze the security headers of a web application or API.",
        epilog="Example: python header_analyzer.py -u https://www.google.com"
    )
    parser.add_argument(
        '-u', '--url',
        required=True,
        help='The full URL of the web application or API to analyze.'
    )
    args = parser.parse_args()

    url_to_check = args.url
    # Automatically add https:// if the URL scheme is missing
    if not url_to_check.startswith(('http://', 'https://')):
        url_to_check = 'https://' + url_to_check
        console.print(f"[yellow]Info:[/yellow] No protocol scheme found. Defaulting to HTTPS.")

    analyze_headers(url_to_check)

if __name__ == "__main__":
    main()