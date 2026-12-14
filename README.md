# 🔐 ZIP UNLOCK – ZIP Password Recovery Tool


<p align="center">
  <img src="Screenshot.jpg" alt="ZIP UNLOCK Screenshot" width="450">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Version-1.0-green?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Project-Educational-orange?style=for-the-badge" />
</p>

<p align="center">
  A Python-based command-line tool designed to recover passwords from ZIP archives using an offline brute-force approach.
</p>

---

## 📌 About the Project

**ZIP UNLOCK** is a Python-based ZIP password recovery tool that uses a brute-force approach to test possible passwords against encrypted ZIP archives.

The tool generates password combinations based on user-selected character groups and password length ranges. It then checks each candidate password against the encrypted ZIP archive until a valid password is found or all possible combinations have been tested.

This project was developed to explore Python programming, file handling, ZIP encryption, password recovery techniques, and brute-force algorithms.

## ✨ Features

- 🔐 **Brute-Force Password Recovery** – Tests automatically generated password combinations.
- 🔠 **Custom Character Selection** – Supports lowercase letters, uppercase letters, numbers, and symbols.
- 🔢 **Custom Password Length** – Allows users to specify minimum and maximum password lengths.
- 📦 **ZIP Archive Validation** – Checks whether the selected file is a valid ZIP archive.
- ⚡ **Live Progress Display** – Displays attempts, progress percentage, and attempts per second.
- ⏱️ **Recovery Statistics** – Shows total attempts, elapsed time, and recovery speed.
- 🔍 **Password Verification** – Verifies the discovered password against encrypted archive entries.
- 🔑 **AES Support** – Supports WinZip AES archives through the optional `pyzipper` library.
- 💻 **Cross-Platform Support** – Designed for Windows, Linux, and macOS.
- 🛑 **Interrupt Support** – Allows users to stop the recovery process using `Ctrl + C`.
- 🎨 **Terminal Interface** – Includes colored terminal output and a custom ASCII banner.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| itertools | Password combination generation |
| zipfile | ZIP archive handling |
| pyzipper | Optional AES-encrypted ZIP support |
| pathlib | File path handling |
| subprocess | Terminal launching |
| time | Execution time and performance measurement |

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/ZIP-UNLOCK.git
```

### 2. Navigate to the Project Directory

```bash
cd ZIP-UNLOCK
```

### 3. Install Dependencies

Python 3 is required.

For standard ZIP encryption, the built-in Python `zipfile` module is used.

For AES-encrypted ZIP archive support, install:

```bash
python -m pip install pyzipper
```

## 🚀 Usage

### Run the Program

**Windows:**

```bash
python zip_unlock.py
```

**Linux / Kali Linux / macOS:**

```bash
python3 zip_unlock.py
```

### Step 1 – Select ZIP File

Enter the location of the ZIP archive you want to test.

### Step 2 – Select Character Groups

Choose which character groups may exist in the password:

- Lowercase letters (a-z)
- Uppercase letters (A-Z)
- Numbers (0-9)
- Symbols (!@#$ and other punctuation)

### Step 3 – Set Password Length

Enter the minimum and maximum password lengths.

The tool generates candidate passwords within the selected range.

### Step 4 – Start Password Recovery

Confirm the settings and start the recovery process.

The tool will test possible combinations and display progress in the terminal.

### Step 5 – View Results

If a matching password is found, the program displays:

- Recovered password
- Total attempts
- Time taken
- Attempts per second
- Number of verified encrypted entries

## 🧠 How It Works

ZIP UNLOCK follows an offline brute-force password recovery process.

1. The program validates the ZIP archive.
2. It identifies encrypted files inside the archive.
3. It builds a character set using the user's selections.
4. It calculates the total number of possible combinations.
5. It generates password candidates using Python's `itertools.product()`.
6. Each candidate is tested against an encrypted ZIP entry.
7. When a candidate succeeds, the program verifies it against the other encrypted entries.
8. The results are displayed in the terminal.

### Password Combination Calculation

The total number of combinations is calculated using:

\[
N = \sum_{i=m}^{n} C^i
\]

Where:

- `N` = Total number of possible combinations
- `C` = Number of selected characters
- `m` = Minimum password length
- `n` = Maximum password length

**Example:**

If the selected character set contains 10 characters and the password length is between 1 and 4:

\[
N = 10^1 + 10^2 + 10^3 + 10^4
\]

\[
N = 11,110
\]

## 📂 Project Structure

```text
ZIP-UNLOCK/
│
├── zip_unlock.py
├── README.md
└── requirements.txt
```

## ⚠️ Limitations

- Recovery time increases significantly as password length and character set size increase.
- Large password combinations may require impractical amounts of processing time.
- The tool supports password recovery only when the correct password exists within the selected character set and length range.
- AES-encrypted ZIP archives require the optional `pyzipper` dependency.
- The tool does not guarantee successful password recovery.
- It performs offline brute-force testing rather than online password attacks.

## 🔒 Security & Ethical Use

This project is intended for educational purposes and authorized password recovery.

Use ZIP UNLOCK only with ZIP archives that you own or have explicit permission to test.

Do not use this tool to access files belonging to others without authorization.

## 🎯 Learning Objectives

Through this project, I explored:

- Python programming and modular code organization.
- Brute-force algorithms and password combination generation.
- ZIP archive structures and encryption handling.
- File validation and exception handling.
- Cross-platform terminal operations.
- Performance measurement and progress tracking.
- Password verification techniques.

## 👨‍💻 Author

**Mahesh Nadun**

BICT Undergraduate | Cybersecurity & Ethical Hacking Enthusiast

- GitHub: [@MaheshNadun2004](https://github.com/MaheshNadun2004)

---

<p align="center">
  <b>Built with Python 🐍 | Learn • Build • Secure</b>
</p>
