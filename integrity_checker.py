# =================================
# Project: File Integrity Checker
# Author: Iqbal Hussain
# ==================================
# Step: 1
import hashlib
from datetime import datetime

# File integrity Checker 
print("=" * 50)
print("FILE INTEGRITY ChECKER")
print("= * 50")
# Step: 2
# Ask the user for file path
file_path = input("Enter file Path: ")

# Calculate SHA-256 Hash
def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path,"rb")as file:
        while True:
            data = file.read(4096)

            if not data:
                break

            sha256.update(data)

    return sha256.hexdigest()
# Step: 3
# Error Handing
try:
    hash_value = calculate_hash(file_path)
    print("- * 50")
    print("\nSHA-256 HASH")
    print("-" * 50)
    print(hash_value)

   # Save hash to log file.
    with open("logs/integrity_log.txt","a")as log:
        log.write("=" * 50 + "\n")
        log.write(f"Date: {datetime.now()}\n")
        log.write(f"File:{file_path}\n")
        log.write(f"SHA-256:{hash_value}\n\n")

    print("\nHash saved to log/integrity_log.txt")
    # Compare hashes 
    print("\n" + "+" * 50)
    old_hash = input("Enter original SHA-256 hash (or press Enter skip): ")

    if old_hash == "":
      print("Hash comparison skipped.")

    elif old_hash == hash_value:
        print("File is unchanged.")

    else:
        print("Warning File has been modified.")
    

except FileNotFoundError:
    print("\nError: File not found!")

except PermissionError:
    print("\nError: Permission denied!")

except Exception as e:
    print("\nUnexpected Error:",e)    