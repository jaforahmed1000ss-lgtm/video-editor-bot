# Bot Enhanced

class Bot:
    def __init__(self, name):
        self.name = name

    def greet(self):
        return f'Hello, I am {self.name}!'

if __name__ == '__main__':
    my_bot = Bot('EnhancedBot')
    print(my_bot.greet())