# 🔒 File Integrity Checker

A Python-based cybersecurity tool that calculates and verifies the SHA-256 hash of files to detect unauthorized modifications.

## 📌 Features

- Calculate SHA-256 hash of any file
- Verify file integrity
- Detect file modifications
- Save hash records to a log file
- Simple command-line interface
- Beginner-friendly Python project

## 🛠 Technologies Used

- Python 3
- hashlib
- os
- datetime

## 📂 Project Structure

```
File_Integrity_Checker/
│
├── integrity_checker.py
├── requirements.txt
├── README.md
└── logs/
    └── integrity_log.txt
```

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/iqbalhussainas/File-Integrity-Checker.git
```

Go to the project folder:

```bash
cd File-Integrity-Checker
```

Install requirements:

```bash
pip install -r requirements.txt
```

## ▶️ Run

```bash
python integrity_checker.py
```

## 💻 Example Output

```
FILE INTEGRITY CHECKER

Enter File Path:
requirements.txt

SHA-256 HASH
----------------------------------------
22192759c887c157f637920b7da0db603367abf747c5d83e66e5c4c36e177398

Hash saved to log/integrity_log.txt

Enter original SHA-256 hash:
File is unchanged.
```

## 🎯 Learning Objectives

- Python File Handling
- SHA-256 Hashing
- Cybersecurity Basics
- Digital Forensics
- Integrity Verification
- Logging

## 📄 License

This project is licensed under the MIT License.

## 👨‍💻 Author

**Iqbal Hussain**

- GitHub: https://github.com/iqbalhussainas
- LinkedIn: https://www.linkedin.com/in/iqbal-hussain-196a683ab

⭐ If you found this project useful, consider giving it a star.