#!/usr/bin/python3

if __name__ == "__main__":
    print("=== CYBER ARCHIVES - VAULT SECURITY SYSTEM ===")
    print()
    print("Initiating secure vault access...")
    print("Vault connection established with failsafe protocols")
    print()
    with open("classified_data.txt", "r") as file:
        print("SECURE EXTRACTION:")
        print(file.read())
    print()
    with open("security_protocols.txt", "w") as file:
        data = "[CLASSIFIED] New security protocols archived"
        file.write(data)
        print("SECURE PRESERVATION:")
        print(data)
        print("Vault automatically sealed upon completion")
    print()
    print("All vault operations completed with maximum security.")
