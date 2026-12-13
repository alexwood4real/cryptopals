#######################################################################################################################
##### SET 2, CHALLENGE 10 #############################################################################################
##### https://cryptopals.com/sets/2/challenges/10 #####################################################################

### Imports
import base64
from utils.blocks import decrypt_aes_128_cbc, encrypt_aes_128_cbc, decrypt_aes_128_xor, encrypt_aes_128_xor
from utils.file_io import read_input_raw, write_output

### Constants

# Challenge 10 output directory
CHALLENGE_10_OUTPUTS = "challenge_10_outputs/"

def set_2_challenge_10():
    # set up key, message, and initialization vector
    key = b"YELLOW SUBMARINE"
    msg = base64.b64decode(read_input_raw("challenge_10.txt"))
    iv = b"\x00" * 16

    # 1. decrypt in CBC the easy way
    decrypt_cbc_easy = decrypt_aes_128_cbc(key, msg, iv)
    output_path = CHALLENGE_10_OUTPUTS + "decrypt_cbc_easy.txt"
    write_output(output_path, decrypt_cbc_easy.decode("utf-8"))

    # 2. verify be encrypting in CBC the easy way
    encrypt_cbc_easy = encrypt_aes_128_cbc(key, decrypt_cbc_easy, iv)
    output_path = CHALLENGE_10_OUTPUTS + "encrypt_cbc_easy.txt"
    write_output(output_path, base64.b64encode(encrypt_cbc_easy))

    # 3.1. decrypt in CBC the long way
    decrypt_cbc_long = decrypt_aes_128_xor(key, msg, iv)
    output_path = CHALLENGE_10_OUTPUTS + "decrypt_cbc_long.txt"
    write_output(output_path, decrypt_cbc_long.decode("utf-8"))

    # 3.2 encrypt in CBC the long way
    encrypt_cbc_long = encrypt_aes_128_xor(key, decrypt_cbc_long, iv)
    output_path = CHALLENGE_10_OUTPUTS + "encrypt_cbc_long.txt"
    write_output(output_path, base64.b64encode(encrypt_cbc_long))