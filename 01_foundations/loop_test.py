hp = 100
while True:
    
    message = input("hurt/look/quit/heal : ").strip().lower()
    if message == 'hurt':
        hp = max (0, hp - 25)
        print("HP : ",hp)
    elif message == 'look':
        print (hp)
    elif message == 'heal':
        hp = min(100, hp + 15)
        print (hp)
    elif message == 'quit':
        break
    else:
        print("Enter valid input")