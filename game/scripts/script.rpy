define e = Character("Eileen")
define e_nvl = Character("Eileen", kind=nvl)
image cafe_outside_bg = "images/Cafe_Street.jpg"
image cafe bg = "images/Cafe_Interior.jpg"
image player_angry = "images/sk_bc_angry.png"
image player_blush_smile = "images/sk_bc_blushsmile.png"
image player_confused = "images/sk_bc_confusedsmile.png"
image player_laugh = "images/sk_bc_happylaugh.png"
image player_happy = "images/sk_bc_happysmile.png"
image player_sad = "images/sk_bc_sad.png"
image worried = "images/sk_bc_worried.png"
image b_matcha = "images/ban_matcha.png"
image iced_tea = "images/iced tea.png"
image cin_latte = "images/cin_latte.png"

transform bigger:
    zoom 1.3

transform shake:
    xalign 0.5
    yalign 0.88
    zoom 0.6
    subpixel True
    block:
        ease 0.1 yoffset -20 rotate -6
        ease 0.1 yoffset 20 rotate 6
        repeat 4
    ease 0.15 yoffset 0 rotate 0

label start:
    scene cafe_outside_bg
    $ renpy.notify("You have started the game!")
    show player_happy at center, bigger
    "After months of preperation, your cafe is finally ready to open."
    "You have built this place from scratch"
    scene cafe bg with fade
    show player_happy at center, bigger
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
            show cin_latte at shake
            "Delicous. You write it down on the blackboard."
            hide cin_latte

        "Banana Pudding Iced Matcha":
            $ drink = "Banana Pudding Iced Matcha"
            show b_matcha at shake
            "Delicous. You write it down on the blackboard."
            hide b_matcha

        "Mango & Coconut Cloud Iced Tea":
            $ drink = "Mango & Coconut Cloud Iced Tea"
            show iced_tea at shake
            "Delicous. You write it down on the blackboard."
            hide iced_tea

    "Everything is ready to open"

    $ renpy.notify("The store is open!")
    e_nvl "This is NVL mode."
    e_nvl "This is another line of NVL dialogue."

    return