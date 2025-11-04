import hashlib
#convert text to hash
text=input("Enter the Text")

hash_object=hashlib.sha256(text.encode())
hash_hex=hash_object.hexdigest()


print("Text: ", text)
print("SHA-256 Hash : ", hash_hex)
# file turn into smaller parts
def hash_file(filename):
    hasher = hashlib.sha256()
    with open(filename,"rb") as f:
        while chunk := f.read(65536):
            hasher.update(chunk)
    return hasher.hexdigest()

print(hash_file("testfile.txt"))        