def encrypt(shift_input, user_input):
    encrypted_result = ""

    if 26 < shift_input:
        shift_input %= 26
    
    for char in user_input:
        char_ascii = ord(char)
    
        if 97 <= char_ascii <= 122:
            char_ascii -= 32
    
        encrypted_ascii = char_ascii
        if 65 <= char_ascii <= 90:
            encrypted_ascii = char_ascii + shift_input
            if 90 < encrypted_ascii:
                encrypted_ascii = 65 + (shift_input - (90 - char_ascii)) - 1
    
        encrypted_char = chr(encrypted_ascii)
        encrypted_result += encrypted_char
    
    return encrypted_result
