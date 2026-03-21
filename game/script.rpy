# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define h = Character("Henry") # The first character, he is sitting on a bench
define a = Character("[player]") # The second character, they sit down and ask whether or not to approach the other person on the bench

define music = ["music/park.mp3", "music/forest.mp3"]
# The game starts here.
image park:
    "images/park.jpg"
    zoom 7.5

image andrew normal:
    "images/andrew.png"
    zoom 3

image bg bench:
    "images/bg bench person.jpg"
    zoom 1.5

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene park

    $bgm = renpy.random.choice(music)
    play music bgm fadein 1

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.
    "Welcome to The Park Bench!"
    $player = renpy.input(prompt="Can you please tell me your name so I know what to call you?")

    show andrew normal

    a "Ah... such a beautiful day outside to take a run outside in Central Park."
    a "but it's so hot out here. I feel like I'm going to sweat a river."
    a "My legs are starting to feel like lead, and this sun is absolutely relentless. I really need to find some shade before I melt into the pavement."
    ##### This section is part of the storyline for later #####
    a "and I'm starving and super thirsty. I've been out here running in this sun for 3 hours. I'm going to stop for a lunch break now."

    "You sit on a bench near you, with someone sitting beside you."
    scene bg bench

    show andrew normal:
        xalign 0.25
        yalign 1.0
    a "I think the person sitting beside me is Henry, a friend of mine from high school."
    a "Should I say something to them, or is that a stupid idea?"

    menu:
        a "Should I approach the person beside me who I think is Henry, or should I just sit and relax, and not take the risk?"

        "Approach the person who is sitting beside me.":
            jump approachperson
        "Sit and chill.":
            jump sitandrelax

label approachperson:
    "I guess I'll approach the person beside me."

    menu:

        "What will you say to him?"

        "Talk about the beautiful weather and views of Central Park.":

            jump weatherandviews

        "Ask how their week has been going.":

            jump weekconversation

        #"Talk about the big headlines from the news.":
            #jump 1


label sitandrelax:
    a "Meh, I don't want to take the risk of approaching a stranger and looking awkward."

    "You sat down and relaxed, Game Over."

    jump end

label weatherandviews:
    a "Ah, what a beautiful day to enjoy the view and the nice weather. Wouldn't you agree?"
    h "I agree. This weather is so nice to just relax in this beautiful park."

    jump end

label weekconversation:
    a "Hey, how has your week been going?"
    h "Good. I have a lot of stuff I have to get done at my job though."
    a "Well, you're going to have that sometimes."
    a "But you can't change that stuff, so think of the positives of the stuff that happened during the week, like this nice weather."
label end:
    menu:

        "Would you like to play again?"

        "Yes":

            jump start

        "No":

            return
