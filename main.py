from src.decrypt import decrypt
from src.encrypt import encrypt

while True:
    task_type = input("1. Encrypt\n2. Decrypt\n:")

    user_input = input("Message: ")
    shift_input = input("Shift: ")

    if user_input == "quit" or shift_input == "quit" or task_type == "quit":
        break

    result = ""

    task_type = int(task_type)
    shift_input = int(shift_input)
    if task_type == 1:
        encrypted_output = encrypt(shift_input, user_input)
        result += encrypted_output
    elif task_type == 2:
        decrypted_output = decrypt(shift_input, user_input)
        result += decrypted_output

    print(result)
