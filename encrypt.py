user_input = input("Message: ")
shift_input = int(input("Shift: "))

encrypted_result = ""

for char in user_input:
    char_ascii = ord(char)

    if 97 <= char_ascii <= 122:
        char_ascii -= 32

    encrypted_ascii = char_ascii
    if 65 <= char_ascii <= 90:
        encrypted_ascii = char_ascii + shift_input
        if 90 < encrypted_ascii:
            encrypted_ascii = [n for n in range(65, 91)][shift_input - 1]

    encrypted_char = chr(encrypted_ascii)
    encrypted_result += encrypted_char

print(encrypted_result)
