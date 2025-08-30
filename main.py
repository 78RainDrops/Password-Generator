"""_summary_
    Password generator
    Manual password generator means that you will need to assemble the list of
    character choices, this includes ascii letters, digits, and punctuation
    you just need to pick among the three of just pick all
    Auth password generator Automatically assemple a character list for the 
    password base on the inputted length of the password by the user
"""

import char_list_builder as clb
from password_generator import Password as pw

def main():
    """_summary_
        In this function you will choose between a manual or auto password
        generator and call the method to build the password
    """
    while True:
        print('''Which password Generator To use?
        1. Manual picking of Character list
        2. Auto generated Character list
        3. Exit''')

        version_choice = int(input('Pick a number: '))

        character_list = []
        if version_choice == 1:
            character_list = clb.manual_char_list_builder()
        elif version_choice == 2:
            character_list = clb.auto_char_list_builder(pass_length)
        elif version_choice == 3:
            break
        else:
            print(f'''Choice Invalid.\nChoice number {version_choice} don't exist''')

        random_password.password = character_list
        print(f"Generated Password: {random_password.password}")


while True:
    print("Enter q to quit")
    pass_length = input('Please password length: ')
    if pass_length.lower() == 'q':
        print("K bye")
        break

    pass_length = int(pass_length)

    if pass_length < 8:
        print("Password should be atleast 8")
        continue

    # this will create a password object from the Password class in password_generator file
    random_password = pw(pass_length)
    print(f"Your password length is: {random_password.character_length}")

    main()
