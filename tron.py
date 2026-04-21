import time
import turtle

previous_positions = []
game_is_running = True

window = turtle.Screen()
window.setup(600, 600)  # Set the size of our window
window.tracer(0)


def setup_player(starting_position, player_colour, key_up, key_down, key_left, key_right):
    player = turtle.Turtle()
    player.penup()
    player.setposition(starting_position)
    player.shape("square")
    player.color(player_colour)

    def turn_left():
        if player.heading() != 0:
            player.setheading(180)

    def turn_right():
        if player.heading() != 180:
            player.setheading(0)

    def turn_up():
        if player.heading() != 270:
            player.setheading(90)

    def turn_down():
        if player.heading() != 90:
            player.setheading(270)

    window.onkey(turn_left, key_left)
    window.onkey(turn_right, key_right)
    window.onkey(turn_up, key_up)
    window.onkey(turn_down, key_down)
    window.listen()

    return player

# New function to move the player


def move_player(player):
    player.stamp()
    previous_positions.append(player.pos())
    player.forward(20)

# New function, which tells whether the plays is still alive


def player_is_alive(player):
    if player.xcor() < -300 or player.xcor() > 300:
        # Trinket does not have window.title(), so we cannot use it.
        # window.title("Game Over - You have hit the border")
        return False

    if player.ycor() < -300 or player.ycor() > 300:
        # window.title("Game Over - You have hit the border")
        return False

    # Loop through `previous_positions` list
    for side in previous_positions:
        # If our distance to any coordinate in `previous_positions` is less than 5...
        if player.distance(side) < 5:
            #  ...change our title to tell us that we have lost the game.
            # window.title("Game Over - You have hit your own line")
            return False

    return True


player_1 = setup_player((-250, 200), "blue", "Up", "Down", "Left", "Right")
player_2 = setup_player((-250, -200), "red", "w", "s", "a", "d")
while player_is_alive(player_1) and player_is_alive(player_2):
    move_player(player_1)
    move_player(player_2)

    window.update()
    time.sleep(0.1)
