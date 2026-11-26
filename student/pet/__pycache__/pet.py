class Pet:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "Unknown sound"

    def __str__(self):
        return f"Name: {self.name}"