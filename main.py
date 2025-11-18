# main.py

from game import Game

def main():
    game = Game()
    print("Welcome to Checkers!")

    while True:
        game.board.display()
        st = game.status()

        if st["winner"]:
            print("\nGame over! Winner:", st["winner"])
            break

        print("\nCurrent player:", st["current"])
        move = input("Enter move (e.g., a3 b4 or a3 c5 e3): ").strip()

        if move.lower() in ("quit", "exit"):
            print("Goodbye!")
            break

        tokens = move.split()
        try:
            game.validate_and_apply_move_sequence(tokens)
        except Exception as e:
            print("Invalid move:", e)

if __name__ == "__main__":
    main()



