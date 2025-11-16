import random
import string


class Helper:
    @staticmethod
    def random_email():
        return f'test+123{random.randint(1000, 9999)}@gmail.com'
    
    @staticmethod
    def random_string(length=10):
        letters_and_digits = string.ascii_letters + string.digits
        return ''.join(random.choice(letters_and_digits) for _ in range(length))