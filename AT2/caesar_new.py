#!/usr/bin/env python
"""
SYNOPSIS

    python caeser_new.py

DESCRIPTION

    This script is a simple file encryption and decryption
    tool that uses the Caesar cipher method.

    The script allows the user to select either encryption
    or decryption, enter a file path and provide an integer
    password that determines the shift value.

    The encryption process reads the original text file,
    encrypts its content and saves it into a new file with
    the ".encrypted" extension.

    The decryption process verifies the password using
    SHA-256 hashing before decrypting the encrypted content
    and saving it back into the original file.

EXAMPLES

    Example 1: Encryption

    Run the script:
        python caesar_new.py

    Select operation: Encrypt
    File path: ~/encrypt.txt
    Password: 3

    Expected output file: encrypt.txt.encrypted

    Example 2: Decryption

    Run the script:
        python caesar_new.py

    Select operation: Decrypt
    File path: ~/encrypt.txt.encrypted
    Password: 3

    Expected output file: encrypt.txt

AUTHOR

    30148167@tafe.wa.edu.au

LICENSE

    This script is the exclusive and proprietary property of
    TiO2 Minerals Consultants Pty Ltd. It is only for use and
    distribution within the stated organisation and its
    undertakings.

VERSION

    1.0

Scenario 2: Caesar Cipher Encryption Script
Create a script file that follows the provided pseudocode in Scenario 2.
File Name: caesar_new.py
Requirements:
Include completed headers at the top of the script using the TMC_Header template.
Add comments above each major block of code to explain its purpose.
Double-check for any missing steps in your pseudocode and update the code as necessary.

"""
# used to check if the file exists
import os
# using pycryptodome to hash the password as password verification
# SHA-256 produces a fixed-length 256-bit hash password
from Crypto.Hash import SHA256

# a function to shift one uppercase letter.
def shift_char_uppercase(character, shift_value):
    # convert the uppercase letter into its ASCII number
    ascii_value = ord(character)
    # convert to a position from 0 to 25, add the shift, wrap around using modulo 26, and convert back to ASCII
    new_ascii_value = ((ascii_value - ord('A') + shift_value) % 26) + ord('A')
    # convert the new ASCII number back into a character
    return chr(new_ascii_value)

# a function to shift one lowercase letter.
def shift_char_lowercase(character, shift_value):
    # convert the lowercase letter into its ASCII number
    ascii_value = ord(character)
    # chift the letter within the lowercase alphabet, wrapping around after z
    new_ascii_value = ((ascii_value - ord('a') + shift_value) % 26) + ord('a')
    # convert the new ASCII number back into a character
    return chr(new_ascii_value)

# a function to shift all letters in the content
def caeser_shift(content, shift_value):
    # initialized a variable to put the results in
    result = ""
    # looping through every character in the content
    for character in content:
        # check whether the character is an uppercase alphabet
        if 'A' <= character <= 'Z':
            # call the uppercase shifting function
            shifted_char = shift_char_uppercase(character, shift_value)
        # else, check whether the character is a lowercase alphabet
        elif 'a' <= character <= 'z':
            # call the lowercase shifting function
            shifted_char = shift_char_lowercase(character, shift_value)
        # if the character is not an alphabet
        else:
            # keep other characters besides alphabets unchanged
            shifted_char = character
        # add the processed character to the result string
        result += shifted_char
    # return the complete shifted content after the loop finishes
    return result

# a function to encrypt a text file using an integer password
def encrypt_file(file_path, password):
    # open the original file for reading as UTF-8
    with open(file_path, 'r', encoding='utf-8', newline='') as file:
        # read the entire file into a string
        file_content = file.read()

    # encrypt the file content using the password as the shift value
    encrypted_content = caeser_shift(file_content, password)

    # convert the password to text, then bytes, and generate its SHA256 hash as hexadecimal text
    password_hash = SHA256.new(str(password).encode('utf-8')).hexdigest()

    # add the .encrypted extension to the original file path
    encrypted_file_path = file_path + '.encrypted'

    # open the encrypted output file for writing
    with open(encrypted_file_path, 'w', encoding='utf-8', newline='') as file:
        # write the password hash on the first line and go to the next line
        file.write(password_hash + '\n')
        # write the encrypted content after the hash
        file.write(encrypted_content)

    # prints the success message and encrypted file path to the user
    print('File encrypted successfully. Saved as ' + encrypted_file_path)

# a function to decrypt an encrypted text file
def decrypt_file(encrypted_file_path, password):

    # open the encrypted file for reading as UTF-8
    with open(encrypted_file_path, 'r', encoding='utf-8', newline='') as file:
        # read the first line containing the stored password hash and remove its trailing newline
        stored_hash = file.readline().rstrip('\n')
        # read the remaining encrypted content
        encrypted_content = file.read()

    # check if the password hash in the encrypted file is valid
    # check if the password hash contains 64 characters
    if len(stored_hash) != 64:
        print("Invalid password hash.")
        return
    # Check if each character is a valid hexadecimal character
    for char in stored_hash:
        if char not in "0123456789abcdef":
            print("Invalid password hash.")
            return

    # generate a SHA256 hash from the password entered by the user.
    password_hash = SHA256.new(str(password).encode('utf-8')).hexdigest()

    # compare the entered password hash with the stored password hash.
    if password_hash != stored_hash:
        # print an error message when the hashes do not match.
        print('Incorrect password.')
        # stop the function without creating a decrypted file.
        return

    # decrypt the content by reversing the Caesar cipher shift.
    decrypted_content = caeser_shift(encrypted_content, -password)
    # get original file path by excluding the .encrypted
    decrypted_file_path = encrypted_file_path[:-len('.encrypted')]

    # check whether the original output path already exists
    if os.path.exists(decrypted_file_path):
        # print an error message to the user to move or rename the existing file to avoid overwriting it
        print('Output file already exists. Rename or move it first.')
        # stop this function without writing the decrypted content.
        return

    # create a new UTF-8 file in exclusive creation mode (x) that refuses to overwrite existing files.
    with open(decrypted_file_path, 'x', encoding='utf-8', newline='') as file:
        # write the decrypted content to the new file.
        file.write(decrypted_content)

    # print the success message and decrypted file path.
    print('File decrypted successfully. Saved as ' + decrypted_file_path)


# the function that controls user input and program execution
def main():

    # ask the user for an operation, remove surrounding whitespace and convert it to lowercase
    operation_choice = input('Select operation either Encrypt or Decrypt: ').strip().lower()
    # check if the operation is neither encrypt nor decrypt
    if operation_choice not in ('encrypt', 'decrypt'):
        # prints an error message if its not encrypt or decrypt
        print('Invalid operation choice.')
        # exit the function
        return

    # ask from the user for the file path and remove whitespace
    file_path = input('Enter the file path: ').strip()
    # check if the path does not point to an existing regular file in the folder
    if not os.path.isfile(file_path):
        # prints an error message for a missing or invalid file path
        print('File not found. Please check the file path.')
        # exit the function
        return

    # check if the file lacks the required .encrypted for decryption process
    if operation_choice == 'decrypt' and not file_path.endswith('.encrypted'):
        # prints an error message for an invalid encrypted file extension.
        print('Invalid encrypted file extension.')
        # exit the function
        return

    # try block to handle invalid password input
    try:
        # ask the user for the password and convert the input string into an integer
        password = int(input('Enter an integer password: '))
    # throw a ValueError if the input cannot be converted to an integer.
    except ValueError:
        # tells the user that the password must be an integer
        print('Invalid password. Enter an integer.')
        # exit the function
        return

    # a try catch block to handle errors during file processing
    try:
        # check if the user selected encryption
        if operation_choice == 'encrypt':
            # call the file encryption function with the file path and password
            encrypt_file(file_path, password)
        # if the user did not encryption, its decryption process
        else:
            # call the file decryption function with the file path and password
            decrypt_file(file_path, password)
    # catch multiple file system errors, text encoding errors or invalid values
    except (OSError, UnicodeError, ValueError):
        # prints an error message instead of allowing the program to crash
        print('Unable to read or write the file.')

    print(f"\nID: 30148167, Initials:  NABMY")

# check if this Python file is being run directly rather than imported
if __name__ == '__main__':
    # call the main function to start the program
    main()