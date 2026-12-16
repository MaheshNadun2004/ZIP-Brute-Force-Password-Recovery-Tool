
# 🔐 ZIP Brute Force Password Recovery Tool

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
  A Python-based cybersecurity project exploring offline brute-force password recovery techniques for encrypted ZIP archives.
</p>

---

## 📌 About the Project

**ZIP UNLOCK** is a Python-based cybersecurity project developed to explore ZIP archive password recovery techniques using an offline brute-force approach.

The project demonstrates how password combinations can be generated and tested against encrypted ZIP archives using Python.

It explores concepts such as:

- Brute-force algorithms
- ZIP archive encryption
- Password combination generation
- File handling and validation
- Password verification
- Performance measurement

This project was developed as part of my practical learning journey in Python programming and cybersecurity.

## 🎥 Project Demonstration

I have shared a video demonstration of this project on LinkedIn, showcasing its interface and functionality.

<p align="center">
  <a href="https://lnkd.in/p/g_hZbJwD">
    <img src="https://img.shields.io/badge/Watch%20Project%20Demo-LinkedIn-blue?style=for-the-badge&logo=linkedin&logoColor=white" alt="Watch LinkedIn Demo">
  </a>
</p>

**🔗 Watch Video:**  
https://lnkd.in/p/g_hZbJwD

---

## ✨ Project Features

- 🔐 **Brute-Force Password Recovery** – Explores automated password combination testing.
- 🔠 **Custom Character Selection** – Supports lowercase letters, uppercase letters, numbers, and symbols.
- 🔢 **Custom Password Length** – Allows minimum and maximum password length configuration.
- 📦 **ZIP Archive Validation** – Checks ZIP archive validity.
- ⚡ **Live Progress Display** – Demonstrates progress and recovery statistics.
- ⏱️ **Recovery Statistics** – Displays attempts, elapsed time, and recovery speed.
- 🔍 **Password Verification** – Explores verification against encrypted ZIP entries.
- 🔑 **AES Support** – Supports WinZip AES archives through the optional `pyzipper` library.
- 💻 **Cross-Platform Concept** – Explores Python-based terminal application development.
- 🛑 **Interrupt Support** – Demonstrates process interruption using `Ctrl + C`.
- 🎨 **Terminal Interface** – Includes terminal-based output and a custom ASCII banner.

## 🛠️ Technologies & Concepts

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| itertools | Password combination generation |
| zipfile | ZIP archive handling |
| pyzipper | Optional AES-encrypted ZIP support |
| pathlib | File path handling |
| subprocess | Process and terminal operations |
| time | Execution time measurement |

## 🧠 How It Works

ZIP UNLOCK explores an offline brute-force password recovery process.

1. Validates the selected ZIP archive.
2. Identifies encrypted files inside the archive.
3. Creates a character set based on user selections.
4. Calculates possible password combinations.
5. Generates password candidates.
6. Tests candidates against encrypted ZIP entries.
7. Verifies a matching password.
8. Displays the recovery results.

### Password Combination Calculation

The total number of possible combinations is calculated using:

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

## 🎯 Learning Objectives

Through this project, I explored:

- Python programming and code organization.
- Brute-force algorithms and password generation.
- ZIP archive structures and encryption handling.
- File validation and exception handling.
- Terminal-based application development.
- Performance measurement and progress tracking.
- Password verification techniques.
- Practical cybersecurity concepts.

## ⚠️ Limitations

- Recovery time increases significantly with password length and character set size.
- Large password combinations may require impractical processing time.
- Recovery depends on whether the correct password exists within the selected character set and length range.
- AES-encrypted ZIP archives require the optional `pyzipper` dependency.
- Successful password recovery is not guaranteed.
- This project explores offline password testing, not online password attacks.

## 🔒 Security & Ethical Use

This project is intended for educational purposes and authorized password recovery.

Use these techniques only with ZIP archives that you own or have explicit permission to test.

Unauthorized access to other people's files is not acceptable.

## 👨‍💻 About the Developer

**Mahesh Nadun**

BICT Undergraduate | Cybersecurity & Ethical Hacking Enthusiast

Interested in Python Development, Cybersecurity, Ethical Hacking, and Information Security.

- GitHub: [@MaheshNadun2004](https://github.com/MaheshNadun2004)
- LinkedIn: [Watch Project Demonstration](https://lnkd.in/p/g_hZbJwD)

---

<p align="center">
  <b>Built with Python 🐍</b>
  <br>
  Learn • Build • Secure
</p>
