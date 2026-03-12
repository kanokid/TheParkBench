# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define h = Character("Henry") # The first character, he is sitting on a bench
define a = Character("Andrew") # The second character, they sit down and ask whether or not to approach the other person on the bench

# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg room

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    # show eileen happy

    a "Ah... such a beautiful day outside to take a stroll outside in Central Park."

    ##### This section is part of the storyline for later #####

    "You think the person next to you is an old friend from high school whose name is Henry."

    menu:
        "What do you want to do?"

        "Approach the person beside you who looks familiar.":
            jump approachperson
        "Just sit and relax.":
            jump sitandrelax

label approachperson:
    "You approach the person beside you who you think is definitely Henry."

    menu:
        "What will you say to him?"

        "Talk about the beautiful weather and views of Central Park.":
            jump start

        "Ask how their week has been going."
            jump start


label sitandrelax:
    a "Meh, it's not worth taking the risk of approaching a stranger and looking awkward."

    "You sat down and relaxed, Game Over"

    return

    # This ends the game.

    # return
