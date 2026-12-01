#!/usr/bin/python3

def recover_archive(path: str) -> None:
    """Try to recover an archive

    Parameters
    ----------
    path : str
        The path of the archive
    """

    try:
        with open(path, "r") as file:
            print(f"SUCCESS: Archive recovered - ``{file.read()}''")
            print("STATUS: Normal operations resumed")
    except FileNotFoundError:
        print("RESPONSE: Archive not found in storage matrix")
        print("STATUS: Crisis handled, system stable")
    except PermissionError:
        print("RESPONSE: Security protocols deny access")
        print("STATUS: Crisis handled, security maintained")


if __name__ == "__main__":
    print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===")
    print()
    path = "lost_archive.txt"
    print(f"CRISIS ALERT: Attempting access to '{path}'...")
    recover_archive(path)
    print()
    path = "classified_vault.txt"
    print(f"CRISIS ALERT: Attempting access to '{path}'...")
    recover_archive(path)
    print()
    path = "standard_archive.txt"
    print(f"ROUTINE ACCESS: Attempting access to '{path}'...")
    recover_archive(path)
    print()
    print("All crisis scenarios handled successfully. Archives secure.")
