def encrypt(shift_input, user_input):
    encrypted_result = ""
    shift_input_w = shift_input
    
    for char in user_input:
        char_ascii = ord(char)
    
        if 97 <= char_ascii <= 122:
            char_ascii -= 32
    
        encrypted_ascii = char_ascii
        if 65 <= char_ascii <= 90:
            if 26 < shift_input_w:
                shift_input_w %= 26
                
            encrypted_ascii = char_ascii + shift_input_w
            if 90 < encrypted_ascii:
                encrypted_ascii = 65 + (shift_input_w - (90 - char_ascii)) - 1

        elif 48 <= char_ascii <= 57:
            if 10 < shift_input_w:
                shift_input_w %= 10

            encrypted_ascii = char_ascii + shift_input_w
            if 57 < encrypted_ascii:
                encrypted_ascii = 48 + (shift_input_w - (57 - char_ascii)) - 1
    
        encrypted_char = chr(encrypted_ascii)
        encrypted_result += encrypted_char

        shift_input_w = shift_input
    
    return encrypted_result
