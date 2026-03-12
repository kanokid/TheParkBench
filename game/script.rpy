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

    show eileen happy

    # These display lines of dialogue.

    a "Ah... such a beautiful day outside to take a stroll outside in Central Park."

    ##### This section is part of the storyline for later #####

    a "You think you know the person next to you as an old friend from high school."

    menu:
        "Approach the person beside you.":
            jump approachperson
        "Just sit and relax.":
            jump sitandrelax

label approachperson:


label sitandrelax:
    a "Meh, I'm not taking the risk of an awkward conversation."

    "You sat and relaxed, Game Over"

    return

    # This ends the game.

    return
