#!/usr/bin/env python3
import argparse
import asyncio
import json
import re
import sys
from dataclasses import dataclass, field
from typing import List, Optional

import aiohttp
from aiohttp import ClientSession, ClientTimeout

from rich.console import Console
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, BarColumn, TimeElapsedColumn
from rich.text import Text

console = Console()

# ------------------ Data Structures ------------------
@dataclass
class URLReport:
    url: str
    final_url: str
    status_code: Optional[int]
    https: bool
    score: int
    max_score: int
    issues: List[str] = field(default_factory=list)


# ------------------ Security Headers to Check ------------------
SECURITY_HEADERS = {
    "Strict-Transport-Security": "FAIL if missing",
    "Content-Security-Policy": "FAIL if missing",
    "X-Frame-Options": "FAIL if missing",
    "X-Content-Type-Options": "FAIL if missing",
    "Referrer-Policy": "WARN if missing",
    "Permissions-Policy": "WARN if missing",
    "Cross-Origin-Embedder-Policy": "WARN if missing",
    "Cross-Origin-Opener-Policy": "WARN if missing",
    "Cross-Origin-Resource-Policy": "WARN if missing"
}


# ------------------ URL Audit Function ------------------
async def audit_one(session: ClientSession, url: str, method: str = "GET") -> URLReport:
    try:
        async with session.request(method, url, allow_redirects=True) as resp:
            headers = {k.lower(): v for k, v in resp.headers.items()}
            final_url = str(resp.url)
            https = final_url.lower().startswith("https")
            issues = []
            score = 0
            max_score = len(SECURITY_HEADERS)

            for h, rule in SECURITY_HEADERS.items():
                if h.lower() in headers:
                    score += 1
                else:
                    issues.append(f"{rule}: {h}")

            return URLReport(
                url=url,
                final_url=final_url,
                status_code=resp.status,
                https=https,
                score=score,
                max_score=max_score,
                issues=issues
            )
    except Exception as e:
        return URLReport(url, "", None, False, 0, len(SECURITY_HEADERS), [f"Error: {e}"])


# ------------------ Many URL Audit with Progress ------------------
async def audit_many(urls: List[str], method: str = "GET") -> List[URLReport]:
    timeout = ClientTimeout(total=15)
    connector = aiohttp.TCPConnector(ssl=False)
    sem = asyncio.Semaphore(10)

    async with ClientSession(timeout=timeout, connector=connector) as client:
        with Progress(
            SpinnerColumn(),
            "[progress.description]{task.description}",
            BarColumn(),
            TimeElapsedColumn(),
            console=console
        ) as progress:
            task = progress.add_task("[cyan]Scanning URLs...", total=len(urls))

            async def bound_audit(u: str) -> URLReport:
                async with sem:
                    res = await audit_one(client, u, method=method)
                    progress.update(task, advance=1)
                    return res

            tasks = [asyncio.create_task(bound_audit(u)) for u in urls]
            return await asyncio.gather(*tasks)


# ------------------ Rich Output ------------------
def print_results_rich(reports: List[URLReport]):
    table = Table(title="Security Header Audit Results", show_lines=True)
    table.add_column("URL", style="cyan", no_wrap=True)
    table.add_column("Final URL", style="cyan")
    table.add_column("Code", justify="center")
    table.add_column("HTTPS", justify="center")
    table.add_column("Score", justify="center")
    table.add_column("Pct", justify="center")
    table.add_column("Issues", style="magenta")

    for r in reports:
        pct = (r.score / r.max_score * 100) if r.max_score else 0
        status_style = "green" if pct >= 80 else "yellow" if pct >= 50 else "red"
        pct_str = f"{pct:.1f}%"

        https_str = "[green]✅[/green]" if r.https else "[red]❌[/red]"

        if not r.issues:
            issue_str = "[green]PASS all headers[/green]"
        else:
            issue_str = "; ".join(r.issues)
            issue_str = issue_str.replace("FAIL", "[red]FAIL[/red]").replace("WARN", "[yellow]WARN[/yellow]")

        table.add_row(
            r.url,
            r.final_url if r.final_url else "-",
            str(r.status_code) if r.status_code else "ERR",
            https_str,
            f"{r.score}/{r.max_score}",
            f"[{status_style}]{pct_str}[/{status_style}]",
            issue_str
        )

    console.print(table)


# ------------------ Main Entry ------------------
def main():
    parser = argparse.ArgumentParser(description="Security Header Audit Tool (Rich Enhanced)")
    parser.add_argument("urls", nargs="+", help="List of URLs to scan")
    parser.add_argument("-m", "--method", default="GET", help="HTTP method (default: GET)")
    args = parser.parse_args()

    console.print("[bold cyan]Starting Security Header Audit...[/bold cyan]")
    reports = asyncio.run(audit_many(args.urls, method=args.method))
    print_results_rich(reports)


if __name__ == "__main__":
    main()
