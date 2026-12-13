#!/usr/bin/env python3

# 11.8.1
def encode(message):
    binary = " ".join(format(ord(c), "08b") for c in message)
    print(f'11.8.1: {message} in Binary:', binary)

# 11.8.2
def hash(message):
    hash_value = ""
    for c in message:
        binary = format(ord(c), "08b")
        result = 0
        for bit in binary:
            result = result ^ int(bit)

        hash_value += str(result)
    return hash_value

if __name__ == "__main__":
    
    encode("CRYPTO")
    print("11.8.2: Hash value:", hash("CRYPTO"))

    # 11.8.3
    message1 = "CRYPTO"
    message2 = "CRYPTE"

    hash1 = hash(message1)
    hash2 = hash(message2)
    print("11.8.3:")
    print(f'Message 1: {message1} : {hash1}, Message 2: {message2} : {hash2}')

    if hash1 == hash2 and message1 != message2:
        print("Collision found")