#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from __future__ import annotations

import itertools
import os
import platform
import shutil
import string
import subprocess
import sys
import time
import zipfile
from pathlib import Path
from typing import Iterable, Optional

try:
    import pyzipper  # type: ignore
except ImportError:
    pyzipper = None


VERSION = "1.0"
CHUNK_SIZE = 1024 * 1024
PROGRESS_EVERY = 10_000
MAX_PASSWORD_LENGTH = 32

# ANSI colors for Linux terminals.
RESET = "\033[0m"
CYAN = "\033[96m"
GREEN = "\033[92m"
MAGENTA = "\033[95m"
RED = "\033[91m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
DIM = "\033[2m"


def require_linux() -> None:
    """Show the artwork, then stop on every non-Linux operating system."""
    if not sys.platform.startswith("linux"):
        # Show the same startup artwork even when the tool is launched on Windows.
        banner()
        print(RED + "  [!] LINUX ONLY - EXECUTION BLOCKED" + RESET)
        print(YELLOW + "  ZIP UNLOCK can run only on Linux." + RESET)
        print(DIM + "  The artwork is displayed, but password recovery will not start." + RESET)
        print()
        try:
            input("  Press Enter to close...")
        except (EOFError, KeyboardInterrupt):
            pass
        raise SystemExit(1)

def maybe_open_terminal() -> None:
    """If launched from a Linux file manager, reopen in an available terminal."""
    try:
        if sys.stdin and sys.stdout and sys.stdin.isatty() and sys.stdout.isatty():
            return
    except Exception:
        pass

    import shlex

    script_path = str(Path(__file__).resolve())
    python_exe = sys.executable or "python3"
    command = (
        f"cd {shlex.quote(str(Path(script_path).parent))}; "
        f"{shlex.quote(python_exe)} {shlex.quote(script_path)}; "
        "printf '\\nPress Enter to close this window...'; read answer"
    )

    terminals = [
        ("x-terminal-emulator", ["-e", "sh", "-lc", command]),
        ("gnome-terminal", ["--", "bash", "-lc", command]),
        ("konsole", ["-e", "bash", "-lc", command]),
        ("xfce4-terminal", ["--command", f"sh -lc {shlex.quote(command)}"]),
        ("mate-terminal", ["--", "sh", "-lc", command]),
        ("xterm", ["-e", "sh", "-lc", command]),
    ]

    for executable, args in terminals:
        if shutil.which(executable):
            subprocess.Popen(args, close_fds=True)
            raise SystemExit(0)

    print("Could not detect a Linux terminal emulator.")
    print(f'Open a terminal and run: python3 "{script_path}"')
    raise SystemExit(1)


def banner() -> None:
    """Display a terminal-symbol version of the hooded hacker magnifier."""
    os.system("cls" if os.name == "nt" else "clear")

    # User-provided Unicode terminal artwork (hooded hacker at a laptop).
    hacker_art = r'''⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣧⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⣷⣄⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡔⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠭⣿⣿⣿⣶⣄⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣴⣾⡿⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⡿⣿⡿⣿⣿⣿⣿⣦⣴⣶⣶⣶⣶⣦⣤⣤⣀⣀⠀⠀⠀⠀⠀⢀⣀⣤⣲⣿⣿⣿⠟⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠐⡝⢿⣌⠿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣶⣤⣾⣿⣿⣿⣿⣿⡿⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠲⡝⡷⣮⣝⣻⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣛⣿⣿⠿⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣴⣿⣦⣝⠓⠭⣿⡿⢿⣿⣿⣛⠻⣿⠿⠿⣿⣿⣿⣿⣿⣿⡿⣇⣇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣴⣿⣿⣿⣿⣿⣿⣤⡀⠈⠉⠚⠺⣿⠯⢽⣿⣷⣄⣶⣷⢾⣿⣯⣾⣿⠿⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⣾⣿⣿⣿⣿⣿⣿⣿⣿⣧⠀⠀⠀⠀⡟⠀⠀⣴⣿⣿⣼⠈⠉⠃⠋⢹⠁⢀⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⢿⣿⡟⣿⣿⣿⣿⣿⣿⣿⣿⣷⣄⣀⣀⣀⣀⣴⣿⣿⡿⣿⠀⠀⠀⠀⠇⠀⣼⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠑⢿⢿⣾⣿⣿⡿⠿⠿⠿⢿⣿⣿⣿⣿⣿⣿⣿⣿⠟⠿⢿⡄⢦⣤⣤⣶⣿⣿⣷⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⠘⠛⠋⠁⠁⣀⢉⡉⢻⡻⣯⣻⣿⢻⣿⣀⠀⠀⠀⢠⣾⣿⣿⣿⣹⠉⣍⢁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⠠⠔⠒⠋⠀⡈⠀⠠⠤⠀⠓⠯⣟⣻⣻⠿⠛⠁⠀⠀⠣⢽⣿⡻⠿⠋⠰⠤⣀⡈⠒⢄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡀⠔⠊⠁⠀⣀⠔⠈⠁⠀⠀⠀⠀⠀⣶⠂⠀⠀⠀⢰⠆⠀⠀⠀⠈⠒⢦⡀⠉⠢⠀⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠊⠀⠀⠀⠀⠎⠁⠀⠀⠀⠀⠀⠀⠀⠀⠋⠀⠀⠀⠰⠃⠀⠀⠀⠀⠀⠀⠀⠈⠂⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣸⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠸⠿⠭⠯⠭⠽⠿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀'''


    print(CYAN + hacker_art + RESET)
    print(MAGENTA + "                         [ ZIP UNLOCK ]" + RESET)
    print(DIM + f"                          VERSION {VERSION}" + RESET)
    print(BLUE + "  " + "-" * 42 + RESET)

    if pyzipper is None:
        print(YELLOW + "  [!] AES support: not installed" + RESET)
        print(DIM + "      Install: python -m pip install pyzipper" + RESET)
        print(DIM + "      Standard ZIP/ZipCrypto is ready." + RESET)
    else:
        print(GREEN + "  [+] AES support: pyzipper detected" + RESET)

    print(CYAN + "  [i] Use only ZIP files you own or may test." + RESET)
    print(BLUE + "  " + "-" * 42 + RESET)
    print()


def ask_yes_no(prompt: str) -> bool:
    while True:
        answer = input(f"{CYAN}{prompt} [Y/N]: {RESET}").strip().upper()
        if answer in ("Y", "YES"):
            return True
        if answer in ("N", "NO"):
            return False
        print(RED + "Please enter Y or N." + RESET)


def ask_int(prompt: str, minimum: int, maximum: int) -> int:
    while True:
        raw = input(f"{CYAN}{prompt}: {RESET}").strip()
        try:
            value = int(raw)
        except ValueError:
            print(RED + "Please enter a whole number." + RESET)
            continue
        if minimum <= value <= maximum:
            return value
        print(RED + f"Enter a value from {minimum} to {maximum}." + RESET)


def get_archive_path() -> Path:
    while True:
        raw = input(f"{CYAN}ZIP file location (path): {RESET}").strip().strip('"').strip("'")
        if not raw:
            print(RED + "A file location is required." + RESET)
            continue
        path = Path(raw).expanduser()
        try:
            path = path.resolve(strict=True)
        except FileNotFoundError:
            print(RED + "File not found. Check the path and try again." + RESET)
            continue
        if not path.is_file():
            print(RED + "The selected path is not a file." + RESET)
            continue
        if not zipfile.is_zipfile(path):
            print(RED + "This file does not appear to be a valid ZIP archive." + RESET)
            continue
        return path


def build_charset() -> str:
    charset = ""
    if ask_yes_no("Does the password contain lowercase letters (a-z)?"):
        charset += string.ascii_lowercase
    if ask_yes_no("Does the password contain uppercase letters (A-Z)?"):
        charset += string.ascii_uppercase
    if ask_yes_no("Does the password contain numbers (0-9)?"):
        charset += string.digits
    if ask_yes_no("Does the password contain symbols (for example !@#$)?"):
        charset += string.punctuation

    # Keep characters unique while preserving their order.
    charset = "".join(dict.fromkeys(charset))
    if not charset:
        raise ValueError("No character groups were selected. At least one group is required.")
    return charset


def human_number(value: int) -> str:
    return f"{value:,}"


def candidate_count(charset_size: int, min_length: int, max_length: int) -> int:
    return sum(charset_size ** length for length in range(min_length, max_length + 1))


def candidates(charset: str, min_length: int, max_length: int) -> Iterable[str]:
    for length in range(min_length, max_length + 1):
        for combination in itertools.product(charset, repeat=length):
            yield "".join(combination)


def get_archive_reader(path: Path):
    """Prefer pyzipper (AES + traditional ZIP); otherwise use zipfile."""
    if pyzipper is not None:
        return pyzipper.AESZipFile(str(path), mode="r"), "pyzipper"
    return zipfile.ZipFile(path, mode="r"), "Python zipfile"


def is_aes_or_strong_encryption(info: zipfile.ZipInfo) -> bool:
    # WinZip AES uses method 99; general-purpose bit 6 indicates strong encryption.
    return info.compress_type == 99 or bool(info.flag_bits & 0x40)


def encrypted_members(archive) -> list:
    return [info for info in archive.infolist() if (info.flag_bits & 0x1) and not info.is_dir()]


def stream_verify_member(archive, info, password_bytes: bytes) -> None:
    """Read to EOF so CRC/HMAC validation is performed; never extract to disk."""
    with archive.open(info, mode="r", pwd=password_bytes) as stream:
        while True:
            chunk = stream.read(CHUNK_SIZE)
            if not chunk:
                break


def is_password_failure(exc: Exception) -> bool:
    message = str(exc).lower()
    if isinstance(exc, (zipfile.BadZipFile, RuntimeError)):
        return True
    # A wrong legacy ZIP password can surface as a decompression error.
    if exc.__class__.__module__ == "zlib" and exc.__class__.__name__ == "error":
        return True
    return any(text in message for text in ("bad password", "wrong password", "bad crc", "crc-32", "hmac", "authentication"))


def try_password(archive, info, password: str) -> bool:
    password_bytes = password.encode("utf-8")
    try:
        stream_verify_member(archive, info, password_bytes)
        return True
    except Exception as exc:
        if is_password_failure(exc):
            return False
        raise


def verify_other_members(archive, members: list, password: str) -> tuple[int, int]:
    passed = 0
    for info in members:
        try:
            stream_verify_member(archive, info, password.encode("utf-8"))
            passed += 1
        except Exception:
            pass
    return passed, len(members)


def recover_password(path: Path, charset: str, min_length: int, max_length: int) -> Optional[str]:
    archive = None
    try:
        archive, backend = get_archive_reader(path)
        infos = archive.infolist()

        if pyzipper is None and any(is_aes_or_strong_encryption(info) for info in infos):
            print(RED + "\n[ERROR] This archive appears to use strong/AES encryption" + RESET)
            print(YELLOW + "Python's built-in zipfile module cannot decrypt WinZip AES archives." + RESET)
            print(GREEN + "Install AES support with this command:" + RESET)
            print("  python -m pip install pyzipper")
            print("Then run ZIP UNLOCK again. The archive will not be modified.")
            return None

        members = encrypted_members(archive)
        if not members:
            print(RED + "\n[ERROR] No encrypted files were found inside this ZIP archive." + RESET)
            print(YELLOW + "The archive may be unencrypted, or may use an unsupported encryption layout." + RESET)
            return None

        # A single encrypted member is enough for each candidate test. Once found,
        # the candidate is checked against every encrypted member for confirmation.
        target = members[0]
        print(GREEN + f"\n[+] Archive opened using: {backend}" + RESET)
        print(f"[+] Encrypted file entries: {len(members)}")
        print(f"[+] Testing against: {target.filename}")

        total = candidate_count(len(charset), min_length, max_length)
        print(f"[+] Character set size: {len(charset)}")
        print(f"[+] Password length range: {min_length} - {max_length}")
        print(f"[+] Total combinations: {human_number(total)}")
        print(YELLOW + "\n[!] Search time depends heavily on ZIP encryption, CPU, and password length." + RESET)
        print(DIM + "    This is an offline search; large keyspaces can take an impractical amount of time." + RESET)
        if total > 100_000_000:
            if not ask_yes_no("This is a very large search space. Continue anyway?"):
                print(YELLOW + "Search cancelled before starting." + RESET)
                return None

        print(GREEN + "\n[+] HIGH-SPEED BRUTE-FORCE ATTACK STARTED" + RESET)
        print(DIM + "    Press Ctrl+C to stop at any time." + RESET)
        started = time.perf_counter()
        attempts = 0
        last_update = started

        for password in candidates(charset, min_length, max_length):
            attempts += 1
            try:
                matched = try_password(archive, target, password)
            except (NotImplementedError, OSError) as exc:
                print(RED + f"\n[ERROR] ZIP reader could not process this archive: {exc}" + RESET)
                print(YELLOW + "Check whether the archive uses an unsupported compression/encryption method." + RESET)
                return None

            if matched:
                elapsed = max(time.perf_counter() - started, 0.000001)
                print("\n" + GREEN + "=" * 58 + RESET)
                print(GREEN + "                 PASSWORD FOUND!" + RESET)
                print(GREEN + "=" * 58 + RESET)
                print(CYAN + f"  Password: {RESET}{MAGENTA}{password}{RESET}")
                print(f"  Attempts: {human_number(attempts)}")
                print(f"  Time:     {elapsed:.2f} seconds")
                print(f"  Speed:    {attempts / elapsed:,.2f} attempts/second")
                passed, total_members = verify_other_members(archive, members, password)
                print(f"  Verified encrypted entries: {passed}/{total_members}")
                if passed != total_members:
                    print(YELLOW + "  Note: this password did not verify every encrypted entry; the ZIP may use different passwords or contain damaged entries." + RESET)
                print(GREEN + "=" * 58 + RESET)
                return password

            if attempts % PROGRESS_EVERY == 0:
                now = time.perf_counter()
                elapsed = max(now - started, 0.000001)
                speed = attempts / elapsed
                percent = (attempts / total) * 100 if total else 100
                print(
                    f"\r{CYAN}[RUNNING]{RESET} {attempts:,}/{total:,} | "
                    f"{percent:.6f}% | {speed:,.1f} attempts/sec",
                    end="",
                    flush=True,
                )
                last_update = now

        elapsed = max(time.perf_counter() - started, 0.000001)
        print("\n\n" + RED + "[-] Password was not found in the selected character/length range." + RESET)
        print(f"    Attempts: {human_number(attempts)} | Time: {elapsed:.2f}s | Speed: {attempts / elapsed:,.2f}/s")
        print(YELLOW + "    Re-check the character groups and length range. The real password may include characters not selected." + RESET)
        return None

    except zipfile.BadZipFile as exc:
        print(RED + f"\n[ERROR] Could not read ZIP archive: {exc}" + RESET)
        return None
    except PermissionError:
        print(RED + "\n[ERROR] Permission denied while opening the ZIP file." + RESET)
        return None
    except Exception as exc:
        print(RED + f"\n[ERROR] Unexpected ZIP processing error: {exc}" + RESET)
        return None
    finally:
        if archive is not None:
            try:
                archive.close()
            except Exception:
                pass


def main() -> None:
    require_linux()
    maybe_open_terminal()
    banner()

    print()

    try:
        archive_path = get_archive_path()
        print(GREEN + f"[+] Selected ZIP: {archive_path}" + RESET)

        print("\n" + BLUE + "--- PASSWORD CHARACTER SETTINGS ---" + RESET)
        charset = build_charset()
        print(f"\n{GREEN}[+] Selected character set: {len(charset)} unique characters{RESET}")

        min_length = ask_int(f"Minimum password length (1-{MAX_PASSWORD_LENGTH})", 1, MAX_PASSWORD_LENGTH)
        max_length = ask_int(f"Maximum password length ({min_length}-{MAX_PASSWORD_LENGTH})", min_length, MAX_PASSWORD_LENGTH)

        print("\n" + BLUE + "--- READY ---" + RESET)
        print(f"ZIP: {archive_path.name}")
        print(f"Length: {min_length}-{max_length}")
        print(f"Character set size: {len(charset)}")
        if ask_yes_no("Start password recovery now?"):
            recover_password(archive_path, charset, min_length, max_length)
        else:
            print(YELLOW + "Recovery cancelled." + RESET)

    except ValueError as exc:
        print(RED + f"\n[ERROR] {exc}" + RESET)
    except KeyboardInterrupt:
        print("\n" + YELLOW + "[!] Cancelled by user (Ctrl+C)." + RESET)
    except EOFError:
        print("\n" + YELLOW + "Input closed. Exiting." + RESET)

    print("\n" + BLUE + "-" * 58 + RESET)
    print(MAGENTA + f"    ZIP UNLOCK | VERSION {VERSION} " + RESET)
    print(BLUE + "-" * 58 + RESET)
    try:
        input("Press Enter to exit...")
    except EOFError:
        pass


if __name__ == "__main__":
    main()
