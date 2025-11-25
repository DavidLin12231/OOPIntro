class Character:
    backpack = []

    def __init__(self, name, hp, stamina):
        self.name = name
        self.hp = hp
        self.stamina = stamina
        self.backpack = []
    
    def show_backpack(self):
        for item in self.backpack:
            print(item)
    
    def fight(self, enemy):
        if self.stamina > enemy.stamina:
            print(f"{self.name} won the fight")
        elif self.stamina == enemy.stamina:
            print("The fight was a tie")
        else:
            self.hp -= 20
            print(f"{self.name} lost the fight and his HP is now {self.hp}")

    def pick_up_item(self, item: str):
        self.backpack.append(item)
    
    
    def eat_food(self, food):
        self.hp += food.calories//4
        print(f"{self.name} ate some {food.kind} and his hp is now {self.hp}")





class Food:
    def __init__(self, kind, calories):
        self.kind = kind
        self.calories = calories

