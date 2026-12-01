#!/usr/bin/python3

import sys

if __name__ == "__main__":
    print("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===")
    print()
    print("Input Stream active. Enter archivist ID:", end=' ')
    sys.stdout.flush()
    archivist_id = sys.stdin.readline()[:-1]
    print("Input Stream active. Enter status report:", end=' ')
    sys.stdout.flush()
    status_report = sys.stdin.readline()[:-1]
    print()
    sys.stdout.write(f"[STANDARD] Archive status from {archivist_id}: "
                     + f"{status_report}\n")
    sys.stdout.flush()
    sys.stderr.write("[ALERT] System diagnostic: "
                     + "Communication channels verified\n")
    sys.stderr.flush()
    sys.stdout.write("[STANDARD] Data transmission complete\n")
    sys.stdout.flush()
    print()
    print("Three-channel communication test successful")
