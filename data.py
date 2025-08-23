import random
import string
class UserData:
    def random_char(char_num):
       return ''.join(random.choice(string.ascii_letters) for _ in range(char_num))
    
    correct_email = "tatyana.rybalko@gmail.com"
    password = "qwe123"
    random_email = random_char(7)+"@gmail.com"
    not_correct_email = "not_correct_email"
    name_product = "Гитара"
    description = "Классическая, 6-ти струнная "
    price = 1000