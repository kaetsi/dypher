# dypher

**dypher** is a personal learning project built to explore the fundamentals of classical cryptography, ASCII character manipulation, and modular arithmetic in Python.

> **Note:** Classical substitution ciphers like the Caesar cipher are for educational purposes only and are not secure for protecting sensitive data.


## Features

- **Alphabetical Shifting:** Encrypts and decrypts English letters (`A`–`Z`) with automatic wrap-around (`mod 26`). Lowercase letters are converted to uppercase upon encryption.
- **Numeric Shifting:** Independently shifts digits (`0`–`9`) with wrap-around (`mod 10`) so numbers are encrypted alongside text.
- **Symbol Preservation:** Spaces, punctuation, and non-alphanumeric characters remain unchanged.
- **Interactive CLI:** Simple menu-driven terminal interface for encrypting, decrypting, and exiting.
- **Shift Validation:** Warns against using `0` or multiples of `10` and `26` during encryption to prevent unshifted letters or digits.

## Project Structure

```text
dypher/
├── src/
│   ├── encrypt.py   # Encryption logic for letters and digits
│   └── decrypt.py   # Decryption logic for letters and digits
├── main.py          # Interactive CLI entry point
├── LICENSE
└── README.md
```

## Getting Started

### Prerequisites

- **Python 3.x** (no external third-party libraries required)

### Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd dypher
   ```

2. **Run the program:**
   ```bash
   python main.py
   ```

3. **Follow the on-screen menu:**
   ```text
   ======================================================
   =  welcome to dypher!                                =
   =  what are you going to do? encrypt? or decrypt?    =
   =  1. encrypt (type 1)                               =
   =  2. decrypt (type 2)                               =
   =  3. exit (type 3)                                  =
   ======================================================
   =>
   ```

## Example

**Encrypting:**
```text
=> 1

Text to encrypt: There are 652 eggs.
Alphabetical shift: 8

Encrypted with 8: BPMZM IZM 430 MOOA.
```

**Decrypting:**
```text
=> 2

Text to decrypt: BPMZM IZM 430 MOOA.
Alphabetical shift: 8

Decrypted with 8: THERE ARE 652 EGGS.
```

## License

See the [LICENSE](LICENSE) file for details.
