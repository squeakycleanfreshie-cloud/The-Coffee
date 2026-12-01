# The game starts here.
define e = Character("Eileen")
define e_nvl = Character("Eileen", kind=nvl)
image cafe_outside_bg = "cafe_street.jpg"
image cafe bg = "cafe_interior.jpg"

label start:
    scene cafe_outside_bg
    $ renpy.notify("You have started the game!")
    "After months of preperation, your cafe is finally ready to open."
    "You have built this place from scratch"
    "Painted all the walls, designed all of the interior, and created all the drinks."
    "You write your name on a name tag"
    $ name = renpy.input("What is your name?")
    "[name]. What a good sounding name."
    "You then clean up the cafe, making sure everything is in its place. Their are five minutes until opening."
    "You quickly realise you have made a big mistake."
    "You haven't chosen the special yet!"
    "What drink do you put on the specials"
    menu:
        "Cinnamon Bun Cold Foam Iced Latte":

        "Banana Pudding Iced Matcha":

        "Mango & Coconut Cloud Iced Tea":


    e_nvl "This is NVL mode."
    e_nvl "This is another line of NVL dialogue."

    $ answer = renpy.input("Type anything:")



    "This concludes the preview."

    return
