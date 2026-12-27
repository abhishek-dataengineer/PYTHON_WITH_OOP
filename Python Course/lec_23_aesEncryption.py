# pip install pycryptodome
# pip install pycryptodomex

# AES: Advanced Encryption Standard
# If we have some credentials like password:
    # so first it'll take in plain text and it'll convert it into the Cipher text which we call it Encryption
    # Plain text ---> cipher text (AES)
    

# AES Encryption Name:
   # 1.) AES-128 means 16 Byte ,because  1 Byte = 8 Bit
   # 2.) AES-192 means 24 Byte
   # 3.) AES-256 means 32 Byte
   
# Our Encrypted Password stored in config file and by using the encryption key we use it.


import base64
from Cryptodome.Cipher import AES
from Cryptodome.Protocol.KDF import PBKDF2
import os, sys
from loguru import logger

try:
    key = "key1"
    iv = "my_username_pass"
    salt = "salt"
    
    if not (key and iv and salt):
        raise Exception(F"Error while fetching details for key/iv/salt")

except Exception as e:
    logger.error("Error occurred. Details: %s", e)
    sys.exit(0)
    
BS = 16
pad = lambda s: bytes(s + (BS - len(s) % BS) * chr(BS - len(s) % BS), 'utf-8')
unpad = lambda s: s[0:-ord(s[-1:])]

def get_private_key():
    Salt = salt.encode('utf-8')
    kdf = PBKDF2(key, Salt, 64, 1000)
    key32 = kdf[:32]
    return key32

def encrypt(raw):
    raw = pad(raw)
    cipher = AES.new(get_private_key(), AES.MODE_CBC, iv.encode('utf-8'))
    return unpad(cipher.decrypty(base64.b64decode(enc))).decode('utf8')

logger.info(encrypt("manish"))
    
    
    
    

   
