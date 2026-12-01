define e = Character("Eileen")
define e_nvl = Character("Eileen", kind=nvl)
image cafe_outside_bg = "cafe_street.jpg"
image cafe bg = "cafe_interior.jpg"
image player_angry = "sk_bc_angry.png"
image player_blush_smile = "sk_bc_blushsmile.png"
image player_confused = "sk_bc_confusedsmile.png"
image player_laugh = "sk_bc_happylaugh.png"
image player_happy = "game/images/sk_bc_happysmile.png"
image player_sad = "game/images/sk_bc_sad.png"
image worried = "game/images/sk_bc_worried.png"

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
            $ drink = "Cinnamon Bun Cold Foam Iced Latte"
            "Delicous. You write it down on the blackboard."

        "Banana Pudding Iced Matcha":
            $ drink = "Banana Pudding Iced Matcha"
            "Delicous. You write it down on the blackboard."

        "Mango & Coconut Cloud Iced Tea":
            $ drink = "Mango & Coconut Cloud Iced Tea"
            "Delicous. You write it down on the blackboard."

    "Everything is ready to open"

    $ renpy.notify("The store is open!")

    e_nvl "This is NVL mode."
    e_nvl "This is another line of NVL dialogue."

    $ answer = renpy.input("Type anything:")

    "This concludes the preview."

    return
