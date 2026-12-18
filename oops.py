
import random


# Base Class
class Player:
    def __init__(self, name):
        self.name = name
        self.choice = None

    def make_choice(self):
        pass


# Human Player Class
class HumanPlayer(Player):

    def make_choice(self):
        choices = ["Rock", "Paper", "Scissors"]

        while True:
            user_choice = input(
                "\nEnter your choice (Rock, Paper, Scissors): "
            ).strip().capitalize()

            if user_choice in choices:
                self.choice = user_choice
                break
            else:
                print("Invalid choice! Please try again.")


# Computer Player Class
class ComputerPlayer(Player):

    def make_choice(self):
        self.choice = random.choice(
            ["Rock", "Paper", "Scissors"]
        )


# Game Class
class Game:

    def __init__(self):
        self.human = HumanPlayer("Alice")
        self.computer = ComputerPlayer("Computer")

        self.human_score = 0
        self.computer_score = 0
        self.draws = 0

    def determine_winner(self):

        human = self.human.choice
        computer = self.computer.choice

        if human == computer:
            print("\nIt's a Draw!")
            self.draws += 1

        elif (
            (human == "Rock" and computer == "Scissors") or
            (human == "Scissors" and computer == "Paper") or
            (human == "Paper" and computer == "Rock")
        ):
            print("\nAlice Wins!")
            self.human_score += 1

        else:
            print("\nComputer Wins!")
            self.computer_score += 1

    def play_round(self):

        self.human.make_choice()
        self.computer.make_choice()

        print("\n------ Round Result ------")

        print(
            self.human.name,
            "chooses",
            self.human.choice
        )

        print(
            self.computer.name,
            "chooses",
            self.computer.choice
        )

        self.determine_winner()

    def display_score(self):

        print("\n------ Final Score ------")
        print("Alice:", self.human_score)
        print("Computer:", self.computer_score)
        print("Draws:", self.draws)

    def start_game(self):

        print("==============================")
        print(" Welcome to Rock Paper Scissors")
        print("==============================")

        while True:

            self.play_round()

            play_again = input(
                "\nDo you want to play again? (yes/no): "
            ).strip().lower()

            if play_again not in ["yes", "y"]:
                break

        self.display_score()

        print("\nThank you for playing!")


# Main Program
if __name__ == "__main__":

    game = Game()
    game.start_game()