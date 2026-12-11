from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import pickle

def Encrypt(key: bytes, plaintext: bytes) -> bytes:
    nonce = get_random_bytes(12)
    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
    ciphertext, tag = cipher.encrypt_and_digest(plaintext)
    return nonce + ciphertext + tag

def Decrypt(key: bytes, data: bytes) -> bytes:
    nonce, ciphertext, tag = data[:12], data[12:-16], data[-16:]
    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
    return cipher.decrypt_and_verify(ciphertext, tag)

if __name__ == "__main__":
    key = get_random_bytes(32)      # AES-256: keep it secret keep it safe
    data = Encrypt(key, b"Attack at dawn")

    with open("./PythonModules/data.bin", "wb") as file:
        pickle.dump(data, file)
        pass
    
    # assert Decrypt(key, data) == b"Attack at dawn!"

    with open("./PythonModules/data.bin", "rb") as file:
        data = pickle.load(file)
        result = Decrypt(key, data)
        assert result == b"Attack at dawn!"
        pass
