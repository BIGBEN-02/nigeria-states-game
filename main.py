import turtle
import pandas
from random import choice


# ---------- CONFIG ----------
MAP_IMAGE = "nigeria_map.gif"        # your map GIF file
STATES_CSV = "36_states.csv"     # CSV with State,X,Y columns
TOTAL_EXPECTED = 37                  # 36 states + FCT
HIGHLIGHT_COLOR = "green"
HIGHLIGHT_RADIUS = 18
TEXT_FONT = ("Arial", 10, "bold")

data = pandas.read_csv("36_states.csv")
all_states = data.State.to_list()
guessed_state = []

def load_data ():
# loading my data
    try:
        data
    except FileNotFoundError:
        print(f"Error: {STATES_CSV} not found. Put the CSV in the same folder as this script.")
        return


def make_screen (image_file: MAP_IMAGE, width = 1200 , height = 800 , title = "Nigeria States Game"):
    screen = turtle.Screen()
    screen.setup(width=width , height=height)
    screen.title(title)
    screen.addshape(image_file)
    turtle.shape(image_file)
    return screen

screen = make_screen(MAP_IMAGE, width= 1200 ,height= 800, title="Nigeria States Game")


def highlight_and_label (answer_state):
    """place a filled circle marker and write the state name ay x,y"""
    marker = turtle.Turtle()
    marker.hideturtle()
    marker.penup()
    # Draw Filled circle
    state_data = data[data.State == answer_state]
    marker.goto(state_data.X.item() , state_data.Y.item())
    marker.pendown()
    marker.fillcolor(HIGHLIGHT_COLOR)
    marker.pencolor(HIGHLIGHT_COLOR)
    marker.begin_fill()
    marker.circle(HIGHLIGHT_RADIUS)
    marker.end_fill()
    marker.penup()
    #write the state name
    marker.color("black")
    marker.write(answer_state,align="center" , font=TEXT_FONT)


def main():



    while len(guessed_state) < len(all_states):
        answer_state = screen.textinput(title=f"{len(guessed_state)}/50Guess states correctly",
                                        prompt="guess a state").title()

        if answer_state == "Exit":
            missing_states = [states for states in all_states if states not in guessed_state]
            new_data = pandas.DataFrame(missing_states)
            new_data.to_csv("Missing_states")

            break
        if answer_state in all_states:
            guessed_state.append(answer_state)
            highlight_and_label(answer_state)
        elif answer_state in guessed_state:
            screen.textinput(title="already guessed" , prompt=f"you already guessed {answer_state}")

        if len(guessed_state) == len(all_states):
            screen.textinput(title="Congratulations!", prompt="You guessed all states! Press OK to finish.")



main()




