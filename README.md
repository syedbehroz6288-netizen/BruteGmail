# BrutxGmail

**BrutxGmail v2.0** is a Python-based Gmail security helper designed for Termux.

## Features
- Check one Gmail address format
- Check multiple Gmail address formats
- Generate a strong random password locally
- Gmail security checklist
- Save a local security checklist report
- Simple colored terminal interface

## Install on Termux

```bash
pkg update
pkg install python git -y
git clone https://github.com/syedbehroz6288-netizen/BrutxGmail.git
cd BrutxGmail
bash install.sh
brutxgmail
```

## Run without installing the launcher

```bash
python brutxgmail.py
```

## Safety and limitations
This project does not connect to Google, verify whether an account exists, attempt logins, guess passwords, or access anyone's account. Email checks validate syntax only. The password generator runs locally; store generated passwords in a trusted password manager and never share them.

Official Google Security Checkup:
https://myaccount.google.com/security-checkup

## License
MIT License. See `LICENSE`.
