import hashlib
import sys
import os

def calculate_checksum(filename, algo='md5'):
    """Calculate file checksum (MD5 or SHA1)."""
    h = hashlib.new(algo)
    with open(filename, 'rb') as f:
        for chunk in iter(lambda: f.read(4096), b""):
            h.update(chunk)
    return h.hexdigest()

def compare_files(file1, file2):
    """Compare two files by checksum, then line-by-line if different."""
    if not os.path.exists(file1) or not os.path.exists(file2):
        print("❌ One or both files do not exist.")
        return

    print(f"\n🔹 Comparing: {file1} ↔ {file2}")
    checksum1 = calculate_checksum(file1)
    checksum2 = calculate_checksum(file2)

    print(f"MD5 of {file1}: {checksum1}")
    print(f"MD5 of {file2}: {checksum2}")

    if checksum1 == checksum2:
        print("\n✅ Files are identical (same checksum). No differences found.")
        return

    print("\n⚠️ Checksums differ! Performing line-by-line comparison...\n")

    with open(file1, 'r') as f1, open(file2, 'r') as f2:
        lines1 = f1.readlines()
        lines2 = f2.readlines()

    max_len = max(len(lines1), len(lines2))
    diff_found = False

    for i in range(max_len):
        line1 = lines1[i].strip() if i < len(lines1) else ""
        line2 = lines2[i].strip() if i < len(lines2) else ""

        if line1 != line2:
            diff_found = True
            print(f"Line {i+1}:")
            print(f"  - File1: {line1}")
            print(f"  - File2: {line2}")
            print("-" * 40)

    if not diff_found:
        print("✅ No line differences found (but checksums differ, likely whitespace or encoding differences).")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python custom_diff.py <file1> <file2>")
        sys.exit(1)

    file1, file2 = sys.argv[1], sys.argv[2]
    compare_files(file1, file2)
