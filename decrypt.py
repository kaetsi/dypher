user_input = input("Encrypted message: ")
shift_input = int(input("Shift: "))

decrypted_value = ""

for char in user_input:
    char_ascii = ord(char)
    decrypted_char = char
    
    if 65 <= char_ascii <= 90:
        decrypted_char_ascii = char_ascii - shift_input

        if decrypted_char_ascii < 65:
            decrypted_char_ascii = 90 - shift_input + 2

        decrypted_char = chr(decrypted_char_ascii)

    decrypted_value += decrypted_char

print(decrypted_value)