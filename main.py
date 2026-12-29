#!/usr/bin/env python3
"""OSINT Toolkit — modular passive reconnaissance CLI."""

import argparse
import sys

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box

from modules import username, email, domain, ip, phone, social
from utils import save_report, print_json

console = Console()

MODULES = {
    "username": username.run,
    "email": email.run,
    "domain": domain.run,
    "ip": ip.run,
    "phone": phone.run,
    "social": social.run,
}

def pretty_print(module: str, data: dict):
    console.print(Panel(f"[bold cyan]{module.upper()}[/] → [yellow]{data.get(list(data.keys())[0], '')}[/]", expand=False))

    if module == "username":
        table = Table(box=box.SIMPLE, show_header=True)
        table.add_column("Platform", style="cyan")
        table.add_column("Exists", style="green")
        table.add_column("URL")
        for p in data.get("profiles", []):
            exists = "✓" if p.get("exists") else "✗"
            style = "green" if p.get("exists") else "dim"
            table.add_row(p["platform"], exists, p.get("url", ""), style=style)
        console.print(table)
        console.print(f"Found: [green]{data.get('found', 0)}[/] / {data.get('checked', 0)}")

    elif module == "email":
        console.print(f"Valid format: {data.get('valid_format')}")
        console.print(f"Breaches: {data.get('breach_count', 0)}")
        for b in data.get("breaches", []):
            if "Name" in b:
                console.print(f"  • {b['Name']} ({b.get('BreachDate', '?')})")

    elif module == "domain":
        w = data.get("whois", {})
        console.print("[bold]WHOIS[/]")
        for k, v in w.items():
            console.print(f"  {k}: {v}")
        console.print("\n[bold]DNS[/]")
        for rtype, vals in data.get("dns", {}).items():
            if vals:
                console.print(f"  {rtype}: {', '.join(vals)}")

    elif module == "ip":
        console.print(f"Reverse DNS: {data.get('reverse_dns') or '—'}")
        geo = data.get("geo", {})
        for k, v in geo.items():
            console.print(f"  {k}: {v}")

    elif module == "phone":
        for k, v in data.items():
            if k != "input":
                console.print(f"  {k}: {v}")

    elif module == "social":
        for name, url in data.get("profiles", {}).items():
            console.print(f"  {name}: {url}")

    else:
        print_json(data)

def main():
    parser = argparse.ArgumentParser(description="OSINT Toolkit — passive recon")
    parser.add_argument("module", choices=list(MODULES.keys()), help="Module to run")
    parser.add_argument("target", help="Target (username / email / domain / ip / phone)")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    parser.add_argument("--save", action="store_true", help="Save report to Firebase (if configured)")
    args = parser.parse_args()

    func = MODULES[args.module]
    try:
        result = func(args.target)
    except Exception as e:
        console.print(f"[red]Error:[/] {e}")
        sys.exit(1)

    if args.save:
        doc_id = save_report(args.module, args.target, result)
        if doc_id:
            console.print(f"[dim]Saved to Firebase: {doc_id}[/]")
        else:
            console.print("[dim]Firebase not configured — skipped save[/]")

    if args.json:
        print_json(result)
    else:
        pretty_print(args.module, result)

if __name__ == "__main__":
    main()
