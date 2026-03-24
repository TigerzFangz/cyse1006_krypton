# Custom script to decipher the encrypted password from Krypton 6
# Written by Matthew Badzik on 03/21/2026

# Encrypted Password
cipher = 'PNUKLYLWRQKGKBE'

# Encryption/Decryption key
key = 'EICTDGYIYZKTHNSIRFXYCPFUEOCKRN'

# Hardcoded alphabet list with number assignment for calculations
letter_list = [('A', 0), ('B', 1), ('C', 2),('D', 3),('E', 4),('F', 5),('G', 6),('H', 7),('I', 8),('J', 9),('K', 10),('L', 11),('M', 12),('N', 13),('O', 14),('P', 15),('Q', 16),('R', 17),('S', 18),('T', 19),('U', 20),('V', 21),('W', 22),('X', 23),('Y', 24),('Z', 25)]

# Variable initialization
plain_text = ''
key_cursor = 0

# Main decryption loop takes each character one at a time in standard stream cipher pattern
for i in cipher:
    cipher_value = None
    key_value = None

    # Checks each character against the predefined list to assign number values for calculation
    for element in letter_list:
        if element[0] == i:
            cipher_value = element[1]
        if element[0] == key[key_cursor]:
            key_value = element[1]
        if cipher_value is not None and key_value is not None:
            break
    
    # Use the number values to decrypt the character and add it to the plain text string for output
    plain = (cipher_value - key_value) % 26
    plain_text += letter_list[plain][0]

    print(f"I: {i} | List: {letter_list[plain]} | Plain: {plain} | Cursor: {key_cursor}")     # Used for debugging
    key_cursor += 1

# Print the decrypted password
print(f"The password is: {plain_text}")