from tinyec import registry
from Crypto.Cipher import AES
import hashlib, secrets, binascii
import time

def encrypt_AES_GCM(msg, secretKey):
    aesCipher = AES.new(secretKey, AES.MODE_GCM)
    ciphertext, authTag = aesCipher.encrypt_and_digest(msg)
    return (ciphertext, aesCipher.nonce, authTag)

def decrypt_AES_GCM(ciphertext, nonce, authTag, secretKey):
    aesCipher = AES.new(secretKey, AES.MODE_GCM, nonce)
    plaintext = aesCipher.decrypt_and_verify(ciphertext, authTag)
    return plaintext

def ecc_point_to_256_bit_key(point):
    sha = hashlib.sha256(int.to_bytes(point.x, 32, 'big'))
    sha.update(int.to_bytes(point.y, 32, 'big'))
    return sha.digest()

curve = registry.get_curve('brainpoolP256r1')

def encrypt_ECC(msg, pubKey):
    ciphertextPrivKey = secrets.randbelow(curve.field.n)
    sharedECCKey = ciphertextPrivKey * pubKey
    secretKey = ecc_point_to_256_bit_key(sharedECCKey)
    ciphertext, nonce, authTag = encrypt_AES_GCM(msg, secretKey)
    ciphertextPubKey = ciphertextPrivKey * curve.g
    return (ciphertext, nonce, authTag, ciphertextPubKey)

def decrypt_ECC(encryptedMsg, privKey):
    (ciphertext, nonce, authTag, ciphertextPubKey) = encryptedMsg
    sharedECCKey = privKey * ciphertextPubKey
    secretKey = ecc_point_to_256_bit_key(sharedECCKey)
    plaintext = decrypt_AES_GCM(ciphertext, nonce, authTag, secretKey)
    return plaintext

def string_to_binary(s):
    return ''.join(format(ord(char), '08b') for char in s)


msg = b'Text to be encrypted by ECC public key and ' \
      b'decrypted by its corresponding ECC private key'
print("original msg:", msg)
size = 16
while (size <= 1024): 
    file_name = "./DataFiles/msg" + str(size) + 'kb.txt'
    print("Data File name: ", file_name)
    file = open(file_name, 'r')
    data = file.read()
    bin_data = string_to_binary(data)
    msg = bytes(bin_data, 'utf-8')
    # Encryption program
    
    # print("Data tuype:",type(msg))
    
    print("Performing Process:")
    privKey = secrets.randbelow(curve.field.n)
    pubKey = privKey * curve.g
    encryptedMsg = encrypt_ECC(msg, pubKey)

    all_times = []
    result_file_name = "results" + str(size) + "kb.txt"
    result_file = open(result_file_name, 'w')

    for i in range(1000):
        start_time = time.perf_counter()

        decrypt_ECC(encryptedMsg, privKey)

        end_time = time.perf_counter()

        execution_time_ms = (end_time - start_time) * 1000
        all_times.append(execution_time_ms)
        # print(f"Execution time: {execution_time_ms:.5f} milliseconds")
    

    result_file.write(str(all_times))
    print("Results written to file: ", result_file_name)
    print(f"Average execution time: {sum(all_times) / len(all_times):.5f} milliseconds")
    print('---------------------------------------------------')
    size *= 2 
    # encryptedMsgObj = {
#     'ciphertext': binascii.hexlify(encryptedMsg[0]),
#     'nonce': binascii.hexlify(encryptedMsg[1]),
#     'authTag': binascii.hexlify(encryptedMsg[2]),
#     'ciphertextPubKey': hex(encryptedMsg[3].x) + hex(encryptedMsg[3].y % 2)[2:]
# }
# print("encrypted msg:", encryptedMsgObj)

# decryptedMsg = decrypt_ECC(encryptedMsg, privKey)
# print("decrypted msg:", decryptedMsg)