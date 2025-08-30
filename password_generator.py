"""_summary_
    This is the Password class, this will take the object instance, length of 
    the password, but it don't take a password it will be set to a default empty
    string
"""
import random as rd


class Password:
    """_summary_
        Password class
    """
    def __init__(self, character_length: int, password=""):
        """_summary_

        Args:
            character_length (int): _description_
            password (str, optional): _description_. Defaults to "".
        """
        self.character_length = character_length
        self._password = password

    @property
    def password(self):
        """_summary_

        Returns:
            password (str): _description_. Returns the generated password
        """
        return self._password

    @password.setter
    def password(self, character_list):
        """_summary_

        Args:
            character_list (str): _description_. list of charcter for the password
            generator
        """
        generated_password = []

        if len(character_list) > self.character_length:
            for _ in range(self.character_length):
                random_pass = rd.choice(character_list)
                generated_password.append(random_pass)

            self._password = "".join(generated_password)
        else:
            self._password = "".join(character_list)
