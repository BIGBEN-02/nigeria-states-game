

import turtle

import pandas


screen = turtle.Screen()
screen.setup(width=1200 , height=800)
screen.title("Nigeria States Game")

image = "nigeria_map (1).gif"
screen.addshape(image)
turtle.shape(image)


data = pandas.read_csv("36_states.csv")
all_states = data.State.to_list()
print(all_states)
guessed_state = []


while len(guessed_state) < 36:

    answer_state = screen.textinput(title = f"{len(guessed_state)}/50Guess states correctly", prompt="guess a state").title()
    if answer_state == "Exit":
        missing_states = [states for states in all_states if states not in guessed_state ]
        for missing in all_states:
            if missing not in guessed_state:
                missing_states.append(missing)

                new_data = pandas.DataFrame(missing_states)
                new_data.to_csv("Missing_states")


        break

    if answer_state in all_states:
        guessed_state.append(answer_state)
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        state_data =data[data.State == answer_state]
        t.goto(state_data.X.item() , state_data.Y.item())
        t.write(answer_state)
