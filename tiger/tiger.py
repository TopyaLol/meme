import random
import time
class Rabbit:
    x = random.choice([0, 1, 2, 3, 4])
    y = random.choice([0, 1, 2, 3, 4])
    def move(self):
        self.x += random.choice([-1, 0, 1])
        self.y += random.choice([-1, 0, 1])
        self.x = max(0, min(self.x, 4))
        self.y = max(0, min(self.y, 4))

class Tiger:
    x = 0
    y = 0
    def hunt(self):
        print("Тигр выслеживает добычу...")
        self.x += random.choice([-1, 1])
        self.y += random.choice([-1, 1])
        self.x = max(0, min(self.x, 4))
        self.y = max(0, min(self.y, 4))
      
    def is_near_rabbit(self, rabbit):
        return abs(self.x - rabbit.x) <= 1 and abs(self.y - rabbit.y) <= 1
        
    def __str__(self):
        print(f"Тигр находится в клетке ({self.x}, {self.y})")
        time.sleep(2)

    def success(self, x, y, rabbit, success):
        print("Кролик находится на соседней клетке. \nТигр пытается поймать кролика...")
        if success:
            print("Тигр поймал кролика!")
            time.sleep(2)
            self.x = 0
            self.y = 0
            print('Тигр бежит домой...')
            time.sleep(2)
            self.__str__()
            time.sleep(2)    
        else:
            print('Кролик убежал!')
            rabbit.move()
            time.sleep(2)

tiger = Tiger()
rabbit = Rabbit()
tiger_rabbit = True
while tiger_rabbit == True:
    tiger.hunt()
    tiger.__str__()
    if tiger.is_near_rabbit(rabbit):
        tiger.success(tiger.x, tiger.y, rabbit, success = random.choice([True, False]))
        if tiger.success:
            tiger_rabbit = False
