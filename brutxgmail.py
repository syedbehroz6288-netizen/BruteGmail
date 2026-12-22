#!/usr/bin/env python3
print(paint(f"             IRTAZA TECH • GMAIL SECURITY HELPER v{VERSION}", "magenta"))No Gmail login attempts, password guessing, scraping, or account access.
"""
import re
import secrets
import string
from datetime import datetime
from pathlib import Path

VERSION = "2.0.0"
C = {
    "reset": "\033[0m", "cyan": "\033[96m", "green": "\033[92m",
    "yellow": "\033[93m", "red": "\033[91m", "magenta": "\033[95m",
    "bold": "\033[1m",
}

def paint(s, color):
    return C[color] + str(s) + C["reset"]

def banner():
    print(paint(r"""
 ____             _     __  __           _ _
| __ ) _ __ _   _| |_  |  \/  | __ _ ___| | |
|  _ \| '__| | | | __| | |\/| |/ _` / __| | |
| |_) | |  | |_| | |_  | |  | | (_| \__ \ | |
|____/|_|   \__,_|\__| |_|  |_|\__,_|___/_|_|
""", "cyan"))
    print(paint(f"             GMAIL SECURITY HELPER v{VERSION}", "magenta"))
    print(paint("             TERMUX • PYTHON • LOCAL CHECKS", "yellow"))
    print("-" * 54)

def valid_gmail(address):
    address = address.strip()
    return bool(re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9.]*[A-Za-z0-9])?@gmail\.com", address, re.I)
                and ".." not in address.split("@")[0])

def check_one_email():
    value = input("\nGmail address to check: ").strip()
    if valid_gmail(value):
        print(paint("[+] Address format looks valid.", "green"))
        print(paint("[i] Format check only; it does not confirm the account exists.", "yellow"))
    else:
        print(paint("[-] This does not look like a valid @gmail.com format.", "red"))

def check_many_emails():
    print("\nEnter Gmail addresses separated by commas.")
    raw = input("> ")
    addresses = [x.strip() for x in raw.split(",") if x.strip()]
    if not addresses:
        print(paint("No addresses entered.", "yellow"))
        return
    for address in addresses:
        status = "VALID FORMAT" if valid_gmail(address) else "INVALID FORMAT"
        color = "green" if status == "VALID FORMAT" else "red"
        print(f"{paint(status, color)}  {address}")
    print(paint("This checks syntax only, not account existence or ownership.", "yellow"))

def password_generator():
    alphabet = string.ascii_letters + string.digits + "!@#$%_-+="
    while True:
        value = "".join(secrets.choice(alphabet) for _ in range(22))
        if (any(x.islower() for x in value) and any(x.isupper() for x in value)
                and any(x.isdigit() for x in value)
                and any(x in "!@#$%_-+=" for x in value)):
            break
    print(paint("\nGenerated password (store it in a trusted password manager):", "green"))
    print(paint(value, "bold"))
    print(paint("Do not share it or reuse it on other websites.", "yellow"))

def checklist():
    tasks = [
        "Turn on 2-Step Verification in your Google Account.",
        "Review recovery email and phone; keep them up to date.",
        "Review devices and recent security activity.",
        "Remove third-party app access you do not recognize.",
        "Use a unique password and a trusted password manager.",
        "Never share verification codes with anyone.",
        "Sign out from devices you no longer use.",
    ]
    print(paint("\nGMAIL SECURITY CHECKLIST", "bold"))
    for n, task in enumerate(tasks, 1):
        print(f"{n}. [ ] {task}")
    print("\nOfficial Security Checkup:")
    print("https://myaccount.google.com/security-checkup")

def save_report():
    filename = Path("brutxgmail-security-report.txt")
    lines = [
        "BrutxGmail Security Report",
        f"Created: {datetime.now().astimezone().isoformat(timespec='minutes')}",
        "",
        "This report is a general checklist, not a scan of a Google account.",
        "No Gmail login was attempted. No password or verification code was collected.",
        "",
        "[ ] 2-Step Verification enabled",
        "[ ] Recovery email and phone reviewed",
        "[ ] Devices and recent security activity reviewed",
        "[ ] Unknown third-party app access removed",
        "[ ] Unique password stored in a password manager",
        "[ ] Verification codes kept private",
        "",
        "Google Security Checkup: https://myaccount.google.com/security-checkup",
    ]
    filename.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(paint(f"\n[+] Report created: {filename.resolve()}", "green"))

def about():
    print(paint("\nABOUT BRUTXGMAIL", "bold"))
    print("BrutxGmail is a local Gmail security helper.")
    print("It can check email syntax, generate a password, and provide a checklist.")
    print("It does not connect to Google or test whether accounts exist.")
    print(paint("No brute-force, password guessing, or unauthorized access features.", "yellow"))

def menu():
    while True:
        print("\n" + paint("[1]", "cyan") + " Check one Gmail address format")
        print(paint("[2]", "cyan") + " Check multiple Gmail address formats")
        print(paint("[3]", "cyan") + " Generate a strong password")
        print(paint("[4]", "cyan") + " Gmail security checklist")
        print(paint("[5]", "cyan") + " Save a security checklist report")
        print(paint("[6]", "cyan") + " About this tool")
        print(paint("[0]", "red") + " Exit")
        choice = input("\nBrutxGmail > ").strip()
        actions = {
            "1": check_one_email, "2": check_many_emails,
            "3": password_generator, "4": checklist,
            "5": save_report, "6": about,
        }
        if choice == "0":
            print(paint("Goodbye!", "green"))
            return
        action = actions.get(choice)
        if action:
            action()
            input("\nPress Enter to return to menu...")
        else:
            print(paint("Invalid option. Choose 0-6.", "red"))

def main():
    banner()
    print(paint("Use only for your own account-security awareness.", "yellow"))
    menu()

if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n" + paint("Exited.", "yellow"))
