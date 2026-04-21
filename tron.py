import time
import turtle
import threading
from flask import Flask, request, jsonify

app = Flask(__name__)

# Shared direction state
directions = {
    "player_1": None,
    "player_2": None
}


@app.route('/move', methods=['POST'])
def move():
    data = request.json
    player = data.get('player')   # "player_1" or "player_2"
    direction = data.get('direction')  # "up", "down", "left", "right"
    if player in directions and direction in ("up", "down", "left", "right"):
        directions[player] = direction
        return jsonify({"status": "ok"})
    return jsonify({"error": "invalid"}), 400


# Run Flask in a daemon thread so it doesn't block the game
threading.Thread(target=lambda: app.run(port=5000), daemon=True).start()


def apply_direction(player, direction):
    if direction == "left" and player.heading() != 0:
        player.setheading(180)
    elif direction == "right" and player.heading() != 180:
        player.setheading(0)
    elif direction == "up" and player.heading() != 270:
        player.setheading(90)
    elif direction == "down" and player.heading() != 90:
        player.setheading(270)


previous_positions = []
window = turtle.Screen()
window.setup(600, 600)
window.tracer(0)


def setup_player(starting_position, player_colour):
    player = turtle.Turtle()
    player.penup()
    player.setposition(starting_position)
    player.shape("square")
    player.color(player_colour)
    return player


def move_player(player):
    player.stamp()
    previous_positions.append(player.pos())
    player.forward(20)


def player_is_alive(player):
    if player.xcor() < -300 or player.xcor() > 300:
        return False
    if player.ycor() < -300 or player.ycor() > 300:
        return False
    for side in previous_positions:
        if player.distance(side) < 5:
            return False
    return True


player_1 = setup_player((-250, 200), "blue")
player_2 = setup_player((-250, -200), "red")

while player_is_alive(player_1) and player_is_alive(player_2):
    # Apply any pending direction from POST requests
    if directions["player_1"]:
        apply_direction(player_1, directions["player_1"])
        directions["player_1"] = None
    if directions["player_2"]:
        apply_direction(player_2, directions["player_2"])
        directions["player_2"] = None

    move_player(player_1)
    move_player(player_2)
    window.update()
    time.sleep(1)
