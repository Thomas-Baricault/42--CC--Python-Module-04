#!/usr/bin/python3

if __name__ == "__main__":
    print("=== CYBER ARCHIVES - PRESERVATION SYSTEM ===")
    print()
    path = "new_discovery.txt"
    print(f"Initializing new storage unit: {path}")
    file = open(path, "w")
    print("Storage unit created successfully...")
    print()
    print("Inscribing preservation data:")
    for entry in [
        "[ENTRY 001] New quantum algorithm discovered",
        "[ENTRY 002] Efficiency increased by 347%",
        "[ENTRY 003] Archived by Data Archivist trainee"
    ]:
        print(entry)
        file.write(entry + '\n')
    file.close()
    print()
    print("Data inscription complete. Storage unit sealed.")
    print(f"Archive '{path}' ready for long-term preservation.")
