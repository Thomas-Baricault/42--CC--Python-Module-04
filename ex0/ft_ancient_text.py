#!/usr/bin/python3

if __name__ == "__main__":
    print("=== CYBER ARCHIVES - DATA RECOVERY SYSTEM ===")
    print()
    path = "ancient_fragment.txt"
    print(f"Accessing Storage Vault: {path}")
    try:
        file = open(path, "r")
        print("Connection established...")
        print()
        print("RECOVERED DATA:")
        print(file.read())
        print()
        file.close()
        print("Data recovery complete. Storage unit disconnected.")
    except FileNotFoundError:
        print("ERROR: Storage vault not found")
