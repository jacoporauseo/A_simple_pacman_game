# contains the main program

from PacMan_game import play, total_pills, move_ghosts
from ui import ui_print, ui_key, ui_msg_lost, ui_msg_win

# Symbols
# @ -> our hero
# G -> ghosts
# P -> pills
# . -> empty spaces
# | and - -> walls


# Commands
# a <- Left
# d <- right
# w <- up
# s <- down


map = [
    "|--------|",
    "|G..|..G.|",
    "|...PP...|",
    "|G...@.|.|",
    "|........|",
    "|--------|"
]



game_finished = False


while not game_finished:
    # print(total_pills(map))
    ui_print(map)
    key = ui_key()
    valid_key, pacman_alive, won = play(map, key)

    pacman_hit = move_ghosts(map)

    if (not pacman_alive) or (pacman_hit):
        ui_msg_lost()
        game_finished = True

    if won: 
        ui_msg_win()
        game_finished = True



 
  
# You can be bold and implement more features, such as:

# A new pill appears in a random position of the map every 5 moves.
# A new type of pill that enables pacman to eat ghosts for the next 10 moves.
# Points and a leaderboard
# Read the map from a file
# A menu where the user can choose which map to play (the list of all the available maps can come from a directory)





