def decrypt(shift_input, user_input):
    decrypted_value = ""

    if 26 < shift_input:
        shift_input %= 26
    
    for char in user_input:
        char_ascii = ord(char)
        decrypted_char = char
    
        if 65 <= char_ascii <= 90:
            decrypted_char_ascii = char_ascii - shift_input
    
            if decrypted_char_ascii < 65:
                decrypted_char_ascii = 90 - (shift_input - (char_ascii-65) - 1)
    
            decrypted_char = chr(decrypted_char_ascii)
    
        decrypted_value += decrypted_char
    
    return decrypted_value
