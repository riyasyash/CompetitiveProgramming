"""Caesar cipher for teaching only. It offers no real security.

Run python3 -m DSA.Ciphers.caesar_cipher from the repository root.
Enter the text on one line and an integer from -25 to 25 on the next.
For example, "Hello, Z!" followed by 3 prints "Khoor, C!".
Invalid shifts produce an error on stderr and a nonzero exit status.
"""

from string import ascii_letters, ascii_lowercase


SHIFT_ERROR = "Shift must be an integer from -25 to 25."


def caesar_cipher(text, shift):
    """Shift ASCII letters, preserving case. Raise ValueError for invalid shifts."""
    if type(shift) is not int or not -25 <= shift <= 25:
        raise ValueError(SHIFT_ERROR)

    # A negative slice index rotates the alphabet in the opposite direction.
    shifted = ascii_lowercase[shift:] + ascii_lowercase[:shift]
    table = str.maketrans(ascii_letters, shifted + shifted.upper())
    return text.translate(table)


def main():
    try:
        text = input()
        shift = int(input())
        result = caesar_cipher(text, shift)
    except EOFError:
        raise SystemExit("Expected text and shift on separate lines.") from None
    except ValueError:
        raise SystemExit(SHIFT_ERROR) from None
    print(result)


if __name__ == "__main__":
    main()
