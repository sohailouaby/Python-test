class appleCharacters:
    
    def __init__(self, fruit, color, size):
        self.fruit = fruit
        self.color = color
        self.size = size

    def classify(self):
         print(f"this is a {self.fruit}. it has the color {self.color}, and it is {self.size} big/small.")

    def addThemToList(self):
        with open("apples.txt", "a") as file:
            file.write(f"{self.fruit}, {self.color}, {self.size}\n")