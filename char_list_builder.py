"""_summary_

    Returns:
        _type_: _description_
    
    functions for building the password
"""
import string as st
import random as rd

def manual_char_list_builder():
    """_summary_

    Returns:
        _type_: _description_
        the user will be ask what will be included in the character set
        and return it
    """
    print('''Choose character set for password:
          1. Letters
          2. Digits
          3. Special characters
          4. Exit''')

    character_list = ''

    while True:
        choice = int(input("Pick a number: "))

        if choice == 1:
            character_list += st.ascii_letters
        elif choice == 2:
            character_list += st.digits
        elif choice == 3:
            character_list += st.punctuation
        elif choice == 4:
            break
        else:
            print(f'''Choice Invalid.\nChoice number {choice} don't exist''')

    return character_list


def auto_char_list_builder(length):
    """_summary_

    Args:
        length (_int_): _length of the password_

    Returns:
        _list_: _character list_
        
        this will get the length of the password and automatically build the
        password using the ascii lowercase uppercase and digits and punctuation
        then assemble the password then return it
    """
    s1 = list(st.ascii_lowercase)
    s2 = list(st.ascii_uppercase)
    s3 = list(st.digits)
    s4 = list(st.punctuation)

    rd.shuffle(s1)
    rd.shuffle(s2)
    rd.shuffle(s3)
    rd.shuffle(s4)

    part1 = round(length * (30/100))
    part2 = round(length * (20/100))

    character_list = []

    for i in range(part1):
        character_list.append(s1[i])
        character_list.append(s2[i])

    for i in range(part2):
        character_list.append(s3[i])
        character_list.append(s4[i])

    rd.shuffle(character_list)

    return character_list
