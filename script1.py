import random
import time


choice = random.randint(1,20)
counter = 0

while True:
    start_time=time.time()
    choosen = int(input('Enter a number: '))
    if choosen > choice:
        print( 'Number too high')
        counter+=1
    elif choosen < choice:
        print( 'Number too low')
        counter+=1
    else:
        print(f'The number is correct {choice}')
        print(f'You tried {counter} times')
        end_time = time.time()
        print(f'Time taken:  {round(end_time - start_time)} seconds')
        break
    pass
