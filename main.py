from src.decrypt import decrypt
from src.encrypt import encrypt

while True:
    ui_text = """
======================================================
=  welcome to dypher!                                =
=  what are you going to do? encrypt? or decrypt?    =
=  1. encrypt (type 1)                               =
=  2. decrypt (type 2)                               =
=  3. exit (type 3)                                  =
======================================================"""
    print(ui_text)
    task_type = input("=> ")

    result = ""

    if task_type == "1":
        user_input = input("\nText to encrypt: ")
        shift_input = input("Alphabetical shift: ")

        shift_input = int(shift_input)
        if shift_input == 0 or shift_input % 26 == 0 or shift_input % 10 == 0:
            print("\nNOTE: It is recommended not to use 0, 10, 26, 10's multiples, and 26's multiples. So try again with other alphabetical shifts.")
            continue

        encrypted_output = encrypt(shift_input, user_input)
        result += f"\nEncrypted with {shift_input}: {encrypted_output}"

    elif task_type == "2":
        user_input = input("\nText to decrypt: ")
        shift_input = input("Alphabetical shift: ")

        shift_input = int(shift_input)

        decrypted_output = decrypt(shift_input, user_input)
        result += f"\nDecrypted with {shift_input}: {decrypted_output}"

    elif task_type == "3":
        break

    print(result)
