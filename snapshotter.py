import hashlib
import json


def calculate_hash(filename):
    sha256 = hashlib.sha256()

    with open(filename, "rb") as file:
        while True:
            data = file.read(4096)

            if not data:
                break

            sha256.update(data)

    return sha256.hexdigest()


def create_snapshot(filename):
    file_hash = calculate_hash(filename)

    snapshot = {
        "filename": filename,
        "hash": file_hash
    }

    with open("baseline.json", "w") as file:
        json.dump(snapshot, file, indent=4)

    print("Snapshot created successfully.")
    print("Original SHA-256:", file_hash)


if __name__ == "__main__":
    create_snapshot("config.txt")