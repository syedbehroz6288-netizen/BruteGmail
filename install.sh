#!/data/data/com.termux/files/usr/bin/bash
set -e

APP_DIR="$HOME/BrutxGmail"
BIN_DIR="$PREFIX/bin"

echo "================================"
echo "          IRTAZA TECH"
echo "       BrutxGmail Installer"
echo "================================"
echo ""
echo "[*] Installing BrutxGmail..."
mkdir -p "$APP_DIR"
cp brutxgmail.py "$APP_DIR/brutxgmail.py"
chmod +x "$APP_DIR/brutxgmail.py"

cat > "$BIN_DIR/brutxgmail" <<'LAUNCHER'
#!/data/data/com.termux/files/usr/bin/bash
python "$HOME/BrutxGmail/brutxgmail.py" "$@"
LAUNCHER

chmod +x "$BIN_DIR/brutxgmail"
echo "[+] Installation complete."
echo "[+] Run the tool by typing: brutxgmail"
