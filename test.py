from Imports import appleCharacters

classifier = appleCharacters(input("enter fruit: "),
                             input("enter the fruit color: "),
                             input("enter size: "))

classifier.classify()
classifier.addThemToList()