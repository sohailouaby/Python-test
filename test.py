from time import sleep

print("hello world")
variable = 5
class apples:
    def ap(c):
        xab = 0
        if c != 5:
            while True:
                print(xab)
                sleep(0.3)
                xab +=100
                if xab == 2100:
                    break 
        else:
            while True:
                print(xab)
                sleep(0.3)
                xab += 1
                if xab == 21:
                    break

apples.ap(1)