# Krypton Decryption Challenge

This is a custom script with hard coded values that was designed and built to solve the stream cipher encryption used in the Krypton Levle 6 challenge.

The entire Krypton challenge was assigned as a lab for my "Cryptography & Data Encryption" college class.

This script takes the provided encrypted password and the discovered key and uses the stream cipher formula `C = (P + K) mod 26` and inverts it to `P = (C - K) mod 26` which is used with the key to decrypt the password.