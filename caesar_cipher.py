def shift_character(char, shift):
    """
    Shifts a single character by the given amount.
    Considers both uppercase and lowercase letters.
    Non-letter characters (spaces, punctuation) remain unchanged.
    """
    if char.isalpha():
        # Base is 'A' for uppercase letters, 'a' for lowercase letters
        base = ord('A') if char.isupper() else ord('a')
        # Shift the character and handle wrap-around in the alphabet
        return chr((ord(char) - base + shift) % 26 + base)
    else:
        return char  # Return unchanged if not a letter

def encrypt_message(text, shift):
    """
    Shifts each character in the message by the shift value
    and returns the encrypted text.
    """
    result = ""
    for ch in text:
        result += shift_character(ch, shift)
    return result

def decrypt_message(text, shift):
    """
    Decryption means shifting characters in the reverse direction.
    Calls the encrypt function with a negative shift value.
    """
    return encrypt_message(text, -shift)

def get_choice():
    """
    Asks the user to choose Encrypt (E) or Decrypt (D).
    If invalid input is given, asks again.
    """
    while True:
        choice = input("Do you want to Encrypt (E) or Decrypt (D)? ").strip().upper()
        if choice == 'E' or choice == 'D':
            return choice
        print("Please enter only E or D.")

def get_message():
    """
    Gets the message input from the user.
    """
    return input("Enter your message: ")

def get_shift():
    """
    Gets the shift value as an integer.
    If invalid input is entered, asks again.
    """
    while True:
        try:
            val = int(input("Enter shift value (number): "))
            return val
        except ValueError:
            print("That's not a number, please enter a valid number.")

def main():
    print("=== Welcome to Caesar Cipher! ===")
    choice = get_choice()
    message = get_message()
    shift = get_shift()

    if choice == 'E':
        encrypted = encrypt_message(message, shift)
        print("Encrypted message:", encrypted)
    else:
        decrypted = decrypt_message(message, shift)
        print("Decrypted message:", decrypted)

if __name__ == "__main__":
    main()

