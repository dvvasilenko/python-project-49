import random
import math

description = 'Answer "yes" if given number is prime. Otherwise answer "no".'

def prime_generator():
    number = random.randint(1, 100)
    expression = number
    if number % 2 == 0 or number < 2:
        correct_answer = 'no'
        return expression, correct_answer
    else:
        for divisor in range(2, int(math.sqrt(number))+1):
            if number % divisor == 0:
                correct_answer = 'no'
                return expression, correct_answer
    correct_answer = 'yes'
    return expression, correct_answer