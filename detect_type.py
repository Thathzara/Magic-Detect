#!/usr/bin/env python3
import binascii
import csv
import os
import re
from pathlib import Path

# Configuration
DB_FILE = "magicNumbers.csv"

# Extension aliases to prevent false "Tamper" alerts
ALIASES = {
    "jpg": "jpeg",
    "jpeg": "jpeg",
    "htm": "html",
    "html": "html",
    "txt": "text",
    "7z": "7z",
    "rar": "rar",
    "zip": "zip"
}

def clean_ext(ftype_string):
    """Extracts the primary extension from the CSV's FileType column."""
    match = re.search(r'^([a-zA-Z0-9]+)', ftype_string)
    if match:
        return match.group(1).lower()
    return ftype_string.lower()

def load_db(db_path):
    """Load the CSV with defensive header and encoding handling."""
    signatures = {}
    if not os.path.exists(db_path):
        print(f"[-] Error: Database '{db_path}' not found.")
        return None
    
    try:
        with open(db_path, mode='r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f, delimiter=';')
            reader.fieldnames = [name.strip() for name in reader.fieldnames]
            for row in reader:
                sig = (row.get('MagicNumber') or "").strip().upper()
                ftype = (row.get('FileType') or "").strip()
                if sig and ftype:
                    signatures[sig] = ftype
    except Exception as e:
        print(f"[-] Error loading CSV: {e}")
        return None
    
    return dict(sorted(signatures.items(), key=lambda x: len(x[0]), reverse=True))

def analyze_file(file_location, db):
    """Performs binary analysis and tamper check."""
    clean_path = file_location.strip().strip("'").strip('"')
    if not clean_path: return None
    
    path_obj = Path(clean_path)
    if not path_obj.is_file():
        return f"[-] Error: '{clean_path}' is not a valid file."

    current_ext = path_obj.suffix.lower().replace('.', '') or "none"
    real_full_name = "unknown"
    found_hex = ""
    try:
        with open(clean_path, 'rb') as f:
            header = f.read(32) 
            found_hex = binascii.hexlify(header).upper().decode()
        for sig, name in db.items():
            if found_hex.startswith(sig):
                real_full_name = name
                break
    except Exception as e:
        return f"[-] Error reading file: {e}"

    real_short = clean_ext(real_full_name)
    curr_norm = ALIASES.get(current_ext, current_ext)
    real_norm = ALIASES.get(real_short, real_short)

    is_tampered = "No"
    if real_full_name != "unknown":
        if curr_norm != real_norm:
            is_tampered = "!! YES (Type Mismatch) !!"
    else:
        if current_ext != "none":
            is_tampered = "? Possible (Unknown Signature) ?"

    return {
        "name": path_obj.name,
        "current": current_ext,
        "real": real_full_name,
        "tampered": is_tampered
    }

def print_welcome():
    """Prints a styled welcome message and instructions."""
    os.system('clear' if os.name == 'posix' else 'cls')
    print("=" * 60)
    print("           ✨ Welcome to Magic Detect ✨")
    print("=" * 60)
    print(" INSTRUCTIONS:")
    print(" 1. Locate the file you want to check.")
    print(" 2. Drag the file directly into this terminal window")
    print("    to automatically get the file location.")
    print(" 3. Press ENTER to analyze.")
    print("-" * 60)
    print(" Commands: 'exit' to quit | 'clear' to reset screen")
    print("-" * 60 + "\n")

def main():
    db = load_db(DB_FILE)
    if not db: return

    print_welcome()

    while True:
        try:
            user_input = input("Enter file location: ").strip()
            
            if user_input.lower() in ['exit', 'quit', 'q']:
                print("Exiting tool... Goodbye!")
                break
            
            if user_input.lower() == 'clear':
                print_welcome()
                continue

            if not user_input:
                continue

            result = analyze_file(user_input, db)
            
            if isinstance(result, str):
                print(result)
            else:
                print("\n" + "━" * 60)
                print(f" FILE NAME:         {result['name']}")
                print(f" CURRENT FILE TYPE: {result['current']}")
                print(f" REAL FILE TYPE:    {result['real']}")
                print(f" IS TAMPERED:       {result['tampered']}")
                print("━" * 60 + "\n")
        except KeyboardInterrupt:
            print("\nExiting tool...")
            break

if __name__ == "__main__":
    main()