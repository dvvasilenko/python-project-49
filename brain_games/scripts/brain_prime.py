from brain_games.games.prime import description, prime_generator
from brain_games.scripts.game_logic import run_game

def play():
    run_game(description, prime_generator)

if __name__ == '__main__':
    play()