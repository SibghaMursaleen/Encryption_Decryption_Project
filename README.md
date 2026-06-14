<h1 align="center">🔒 Secure Message Encryption Tool</h1>

<p align="center">
  A terminal-based <strong>AES encryption & decryption tool</strong> built in Python using the Fernet cryptography library.<br/>
  Encrypt text and emojis, decrypt on demand, and maintain a persistent history log — all from the command line.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Cryptography-Fernet%20AES-E01F27?style=for-the-badge&logo=letsencrypt&logoColor=white"/>
  <img src="https://img.shields.io/badge/Encryption-AES--128%20%2B%20HMAC-6f42c1?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge"/>
</p>

---

## 📌 Overview

This project is a lightweight **secure messaging tool** that demonstrates real-world cryptographic principles using Python's `cryptography` library. It uses **Fernet symmetric encryption**, which combines AES-128 in CBC mode with an HMAC-SHA256 signature to guarantee both **confidentiality** and **integrity** of your messages.

The tool supports plain text, special characters, and emojis — and automatically generates and persists a secret key for seamless reuse.

> **Key:** `secret.key` is auto-generated on first run and reused on subsequent runs — **never share or delete it**.

---

## ⚙️ How It Works

| Step | Stage | Description |
|------|-------|-------------|
| 1 | **Key Loading** | Checks for `secret.key`; generates a new Fernet key if not found and saves it to disk |
| 2 | **Cipher Init** | Initializes a `Fernet` cipher object using the loaded key |
| 3 | **Encrypt** | Takes user input, encodes to bytes, encrypts using AES-128 CBC + HMAC, outputs base64 ciphertext |
| 4 | **Decrypt** | Accepts ciphertext input, verifies HMAC signature, decrypts and decodes back to readable text |
| 5 | **History Log** | Appends original + encrypted message pairs to `history.txt` for every encrypt operation |

---

## 📁 Project Structure

```
Encryption-Decryption/
│
├── AES.py          # Main program — encrypt, decrypt, and view history
├── secret.key      # Auto-generated Fernet encryption key (DO NOT share)
├── history.txt     # Log of all encrypted messages (auto-created on first encrypt)
└── README.md
```

> **Note:** `secret.key` and `history.txt` are generated at runtime. `secret.key` is excluded from version control — **losing it makes all previously encrypted messages unrecoverable.**

---

## 🚀 Getting Started

### Prerequisites

- Python 3.x

Install the required library:

```bash
pip install cryptography
```

---

### Step 1 — Run the Tool

```bash
python AES.py
```

You will see the main menu:

```
=== Secure Message Encryption Tool ===
1. Encrypt a new message
2. Decrypt an old message
3. View history
Choose an option (1/2/3):
```

---

### Step 2 — Choose an Action

| Option | Action | Description |
|--------|--------|-------------|
| `1` | **Encrypt** | Enter any text or emoji — outputs a base64-encoded ciphertext |
| `2` | **Decrypt** | Paste a previously encrypted ciphertext — outputs original text |
| `3` | **View History** | Displays all past original + encrypted message pairs from `history.txt` |

---

### Step 3 — Optional Instant Decrypt

After encrypting a message, the tool prompts:

```
Do you want to decrypt this message right now? (yes/no):
```

| Input | Action |
|-------|--------|
| `yes` / `y` | Immediately decrypts and displays the original message |
| `no` / any other | Exits after showing the ciphertext |

---

## 🎨 Encryption Details

| Property | Value | Status |
|----------|-------|--------|
| Algorithm | AES-128 (CBC mode) | ✅ Active |
| Authentication | HMAC-SHA256 | ✅ Active |
| Key format | Fernet (URL-safe base64) | ✅ Active |
| Emoji support | UTF-8 encoded | ✅ Active |
| Key persistence | `secret.key` file | ✅ Active |

---

## 🛠️ Tech Stack

| Technology | Role |
|------------|------|
| **Python 3** | Core programming language |
| **cryptography (Fernet)** | AES-128-CBC encryption + HMAC-SHA256 authentication |
| **os module** | Key file existence check and file I/O |
| **history.txt** | Plaintext log of all encrypt operations |

---

## ⚠️ Tips for Best Results

- **Guard `secret.key`** — Add it to `.gitignore` immediately; committing it exposes all your encrypted data.
- **Key mismatch** — Decryption will fail with an error if `secret.key` was regenerated after encryption; always use the same key.
- **Emoji support** — Works natively since the tool uses UTF-8 encoding before encrypting.
- **History is plaintext** — `history.txt` stores original messages in plain text; keep it private if messages are sensitive.

---

## 📄 License

This project is released under the [MIT License](LICENSE) — free to use, modify, and distribute for educational and personal purposes.

---

<p align="center">
  Built with 🐍 Python &nbsp;·&nbsp; Powered by 🔐 Fernet AES &nbsp;·&nbsp; A hands-on intro to real-world cryptography
</p>
