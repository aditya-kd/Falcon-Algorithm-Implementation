from tinyec import registry
import secrets
import time

curve = registry.get_curve('brainpoolP256r1')

def compress_point(point):
    return hex(point.x) + hex(point.y % 2)[2:]

def ecc_calc_encryption_keys(pubKey):
    ciphertextPrivKey = secrets.randbelow(curve.field.n)
    ciphertextPubKey = ciphertextPrivKey * curve.g
    sharedECCKey = pubKey * ciphertextPrivKey
    return (sharedECCKey, ciphertextPubKey)

def ecc_calc_decryption_key(privKey, ciphertextPubKey):
    sharedECCKey = ciphertextPubKey * privKey
    return sharedECCKey


all_times = []
for i in range(1000):
    start_time = time.perf_counter()
    privKey = secrets.randbelow(curve.field.n)
    pubKey = privKey * curve.g
    # print("private key:", hex(privKey))
    # print("public key:", compress_point(pubKey))


    (encryptKey, ciphertextPubKey) = ecc_calc_encryption_keys(pubKey)
    # print("ciphertext pubKey:", compress_point(ciphertextPubKey))
    # final_encrytion_key = compress_point(encryptKey)
    
    # print(f"Execution time: {execution_time_ms:.2f} milliseconds")
    decryptKey = ecc_calc_decryption_key(privKey, ciphertextPubKey)
    final_decryption_key = compress_point(decryptKey)

    end_time = time.perf_counter()
    execution_time_ms = (end_time - start_time) * 1000

    print(f"Execution time: {execution_time_ms:.2f} milliseconds")
    all_times.append(execution_time_ms)


print(f"Average execution time: {sum(all_times) / len(all_times):.2f} milliseconds")