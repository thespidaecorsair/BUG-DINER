# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.
init python:
    def mantisTalking(event,**kwargs):
        if event == "show":
            renpy.show("mn talk", at_list=[half_size], layer="master")
        if event == "slow_done":
            renpy.hide("mn2", layer="master")
            renpy.restart_interaction()


define m = Character("Angelo", color="#5f929e", callback=mantisTalking)

image mantis = "images/mn.png"

image mantisTalk:
    "images/mn.png"
    0.15
    "images.mn talk.png"
    0.15
    repeat


# The game starts here.
transform half_size:
    zoom 0.5


label start:
    
    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg room

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show mantis at half_size

    # These display lines of dialogue.

    m "You've created a new Ren'Py game."

    m "Once you add a story, pictures, and music, you can release it to the world!"

    # This ends the game.

    return
