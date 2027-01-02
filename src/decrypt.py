def decrypt(shift_input, user_input):
    decrypted_value = ""
    shift_input_w = shift_input
    
    for char in user_input:
        char_ascii = ord(char)
        decrypted_char = char
    
        if 65 <= char_ascii <= 90:
            if 26 < shift_input_w:
                shift_input_w %= 26
                
            decrypted_char_ascii = char_ascii - shift_input_w
            if decrypted_char_ascii < 65:
                decrypted_char_ascii = 90 - (shift_input_w - (char_ascii-65) - 1)
    
            decrypted_char = chr(decrypted_char_ascii)

        elif 48 <= char_ascii <= 57:
            if 10 < shift_input_w:
                shift_input_w %= 10

            decrypted_char_ascii = char_ascii - shift_input_w
            if decrypted_char_ascii < 48:
                decrypted_char_ascii = 57 - (shift_input_w - (char_ascii-48) - 1)
    
            decrypted_char = chr(decrypted_char_ascii)
    
        decrypted_value += decrypted_char
        shift_input_w = shift_input
    
    return decrypted_value
