import hashlib

# text hashes
def texttohashes(text: str) -> dict:
    data = text.encode("utf8")

    md5_digest = hashlib.md5(data).hexdigest()
    sha1_digest = hashlib.sha1(data).hexdigest()
    sha256_digest = hashlib.sha256(data).hexdigest()
    sha512_digest = hashlib.sha512(data).hexdigest()

    return {
        "md5": md5_digest,
        "sha1": sha1_digest,
        "sha256": sha256_digest,
        "sha512": sha512_digest
    }


# file hashing
def filetohash(filepath: str) -> dict:
    md5_hasher = hashlib.md5()
    sha1_hasher = hashlib.sha1()
    sha256_hasher = hashlib.sha256()
    sha512_hasher = hashlib.sha512()

    chunk_size = 65536  # 64kb

    with open(filepath, "rb") as f:
        while True:
            chunk = f.read(chunk_size)
            if not chunk:
                break
            md5_hasher.update(chunk)
            sha1_hasher.update(chunk)
            sha256_hasher.update(chunk)
            sha512_hasher.update(chunk)

    return {
        "md5": md5_hasher.hexdigest(),
        "sha1": sha1_hasher.hexdigest(),
        "sha256": sha256_hasher.hexdigest(),
        "sha512": sha512_hasher.hexdigest()
    }


def main():
    print("                                 ---------------------------------------------------------------")
    print("                                 -------------------------- HASH IT ----------------------------")
    print("                                 ===============================================================")

    fileorhash = input("Hash for:\n1. file\n2. text\nEnter number: ")

    if fileorhash == "1":
        filepath = input("Enter the filepath: ")
        hashes = filetohash(filepath)

        print("\nResults\n")
        print(f"MD5     : {hashes['md5']}")
        print(f"SHA1    : {hashes['sha1']}")
        print(f"SHA256  : {hashes['sha256']}")
        print(f"SHA512  : {hashes['sha512']}")

    elif fileorhash == "2":
        text = input("Enter the text to create hash:\n")
        if text == "":
            print("No input provided.")
            return

        hashes = texttohashes(text)

        print("\nResults\n")
        print(f"Input (len={len(text)}): {text!r}\n")
        print(f"MD5     : {hashes['md5']}")
        print(f"SHA1    : {hashes['sha1']}")
        print(f"SHA256  : {hashes['sha256']}")
        print(f"SHA512  : {hashes['sha512']}")

    else:
        print("Invalid Selection")


if __name__ == "__main__":
    main()
