import os
import enum
import pathlib
import random
import tkinter

from PIL import Image, ImageTk


class Options(enum.Enum):
    """Class for possible game options."""

    ROCK = "rock"
    PAPER = "paper"
    SCISSORS = "scissors"


class Result(enum.Enum):
    """Class for possible game results."""

    WIN = "You win!"
    LOSE = "You lose!"
    DRAW = "Draw!"


class Gui(tkinter.Tk):
    """GUI class."""

    def __init__(self) -> None:
        """Initializes the GUI, creates and packs all the widgets, and starts the main loop."""

        super().__init__()

        self.title("Rock, paper, scissors")
        self.geometry("500x300")
        self.resizable(False, False)

        choice_label = tkinter.Label(self, text="To start the game", width=40)
        image_label = tkinter.Label(self, text="pick your choice!", width=40)
        result_label = tkinter.Label(self, text="", width=40)
        counter_label = tkinter.Label(self, text=0, width=40)
        choice_label.pack(pady=5)
        image_label.pack(pady=5)
        result_label.pack(pady=5)
        counter_label.pack(pady=5)

        button_frame = tkinter.Frame(self)
        button_frame.pack(pady=10)

        root = os.path.dirname(os.path.abspath(__file__))

        rock_image = Image.open(pathlib.PurePath(root, "rock.png"))
        rock_image = rock_image.resize((32, 32))
        self.rock_image = ImageTk.PhotoImage(rock_image)

        paper_image = Image.open(pathlib.PurePath(root, "paper.png"))
        paper_image = paper_image.resize((32, 32))
        self.paper_image = ImageTk.PhotoImage(paper_image)

        scissors_image = Image.open(pathlib.PurePath(root, "scissors.png"))
        scissors_image = scissors_image.resize((32, 32))
        self.scissors_image = ImageTk.PhotoImage(scissors_image)

        rock_button = tkinter.Button(
            button_frame,
            command=lambda: self.on_rock_button_click(
                choice_label=choice_label,
                image_label=image_label,
                result_label=result_label,
                counter_label=counter_label
            ),
            image=self.rock_image,
            bd=0,
            highlightthickness=0
        )
        paper_button = tkinter.Button(
            button_frame,
            command=lambda: self.on_paper_button_click(
                choice_label=choice_label,
                image_label=image_label,
                result_label=result_label,
                counter_label=counter_label
            ),
            image=self.paper_image,
            bd=0,
            highlightthickness=0
        )
        scissors_button = tkinter.Button(
            button_frame,
            command=lambda: self.on_scissors_button_click(
                choice_label=choice_label,
                image_label=image_label,
                result_label=result_label,
                counter_label=counter_label
            ),
            image=self.scissors_image,
            bd=0,
            highlightthickness=0
        )

        rock_button.grid(row=0, column=0, padx=10)
        paper_button.grid(row=0, column=1, padx=10)
        scissors_button.grid(row=0, column=2, padx=10)

        self.mainloop()


class RockPaperScissors(Gui):
    """Main game core."""

    def __init__(self) -> None:
        """Initialize RockPaperScissors class."""

        super().__init__()

    @staticmethod
    def decide(player_value: Options, enemy_value: Options) -> Result:
        """
        Decide whether player or enemy won.

        :param Options player_value: player value
        :param Options enemy_value: enemy value
        :return: result of the round
        :raises ValueError: when values are wrong
        """

        if (
            ((player_value == Options.ROCK) and (enemy_value == Options.PAPER)) or
            ((player_value == Options.PAPER) and (enemy_value == Options.SCISSORS)) or
            ((player_value == Options.SCISSORS) and (enemy_value == Options.ROCK))
        ):
            return Result.LOSE

        elif (
            ((player_value == Options.ROCK) and (enemy_value == Options.SCISSORS)) or
            ((player_value == Options.PAPER) and (enemy_value == Options.ROCK)) or
            ((player_value == Options.SCISSORS) and (enemy_value == Options.PAPER))
        ):
            return Result.WIN

        elif (
            ((player_value == Options.ROCK) and (enemy_value == Options.ROCK)) or
            ((player_value == Options.PAPER) and (enemy_value == Options.PAPER)) or
            ((player_value == Options.SCISSORS) and (enemy_value == Options.SCISSORS))
        ):
            return Result.DRAW

        raise ValueError("Wrong values!")

    @staticmethod
    def draw() -> Options:
        """
        Get random option.

        :return: random option
        """

        return random.choice(list(Options))

    def judge(
        self,
        choice_label: tkinter.Label,
        image_label: tkinter.Label,
        result_label: tkinter.Label,
        counter_label: tkinter.Label,
        enemy_pick: Options,
        result: Result
    ) -> None:
        """
        Judge the round, update the labels and counter.

        :param tkinter.Label choice_label: label to update with enemy pick
        :param tkinter.Label image_label: label to update with enemy image pick
        :param tkinter.Label result_label: label to update result of the round
        :param tkinter.Label counter_label: label to update points
        :param Options enemy_pick: enemy pick
        :param Result result: result of the round
        """

        enemy_image = None
        if enemy_pick == Options.ROCK:
            enemy_image = self.rock_image
        elif enemy_pick == Options.PAPER:
            enemy_image = self.paper_image
        elif enemy_pick == Options.SCISSORS:
            enemy_image = self.scissors_image

        choice_label.config(text=f"Enemy picked:")
        image_label.config(image=enemy_image)

        if result == Result.WIN:
            counter_label.config(text=int(counter_label.cget("text"))+1)
            result_label.config(text=Result.WIN.value)
        elif result == Result.LOSE:
            counter_label.config(text=int(counter_label.cget("text"))-1)
            result_label.config(text=Result.LOSE.value)
        elif result == Result.DRAW:
            result_label.config(text=Result.DRAW.value)

    def on_rock_button_click(
        self,
        choice_label: tkinter.Label,
        image_label: tkinter.Label,
        result_label: tkinter.Label,
        counter_label: tkinter.Label
    ) -> None:
        """
        Action on rock button click.

        :param tkinter.Label choice_label: label to update with enemy pick
        :param tkinter.Label image_label: label to update with enemy image pick
        :param tkinter.Label result_label: label to update result of the round
        :param tkinter.Label counter_label: label to update points
        """

        enemy_pick = RockPaperScissors.draw()
        self.judge(
            choice_label=choice_label,
            image_label=image_label,
            result_label=result_label,
            counter_label=counter_label,
            enemy_pick=enemy_pick,
            result=RockPaperScissors.decide(player_value=Options.ROCK, enemy_value=enemy_pick)
        )

    def on_paper_button_click(
        self,
        choice_label: tkinter.Label,
        image_label: tkinter.Label,
        result_label: tkinter.Label,
        counter_label: tkinter.Label
    ) -> None:
        """
        Action on paper button click.

        :param tkinter.Label choice_label: label to update with enemy pick
        :param tkinter.Label image_label: label to update with enemy image pick
        :param tkinter.Label result_label: label to update result of the round
        :param tkinter.Label counter_label: label to update points
        """

        enemy_pick = RockPaperScissors.draw()
        self.judge(
            choice_label=choice_label,
            image_label=image_label,
            result_label=result_label,
            counter_label=counter_label,
            enemy_pick=enemy_pick,
            result=RockPaperScissors.decide(player_value=Options.PAPER, enemy_value=enemy_pick)
        )

    def on_scissors_button_click(
        self,
        choice_label: tkinter.Label,
        image_label: tkinter.Label,
        result_label: tkinter.Label,
        counter_label: tkinter.Label
    ) -> None:
        """
        Action on scissors button click.

        :param tkinter.Label choice_label: label to update with enemy pick
        :param tkinter.Label image_label: label to update with enemy image pick
        :param tkinter.Label result_label: label to update result of the round
        :param tkinter.Label counter_label: label to update points
        """

        enemy_pick = RockPaperScissors.draw()
        self.judge(
            choice_label=choice_label,
            image_label=image_label,
            result_label=result_label,
            counter_label=counter_label,
            enemy_pick=enemy_pick,
            result=RockPaperScissors.decide(player_value=Options.SCISSORS, enemy_value=enemy_pick)
        )


def main() -> None:
    """Main function."""

    RockPaperScissors()


if __name__ == "__main__":
    main()
