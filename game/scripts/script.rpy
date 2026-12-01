# vn character definitions
define p = Character("[name]")

# scenes
image cafe_outside_bg = "images/Cafe_Street.jpg"
image cafe bg = "images/Cafe_Interior.jpg"

# player sprites
image player_angry = "images/sk_bc_angry.png"
image player_blush_smile = "images/sk_bc_blushsmile.png"
image player_confused = "images/sk_bc_confusedsmile.png"
image player_laugh = "images/sk_bc_happylaugh.png"
image player_happy = "images/sk_bc_happysmile.png"
image player_sad = "images/sk_bc_sad.png"
image player_worried = "images/sk_bc_worried.png"

# boy n1 sprites
image boy_n1_angry = "images/aravind_modnhoodieblond_angry.png"
image boy_n1_happy = "images/aravind_modnhoodieblond_happysmile.png"
image boy_n1_sad = "images/aravind_modnhoodieblond_sad.png"

# boy n2 sprites
image boy_n2_angry = "images/aravind_modnhoodiecocoa_angry.png"
image boy_n2_happy = "images/aravind_modnhoodiecocoa_happysmile.png"
image boy_n2_sad = "images/aravind_modnhoodiecocoa_sad.png"

# boy n3 sprites
image boy_n3_angry = "images/aravind_modnhoodietan_angry.png"
image boy_n3_happy = "images/aravind_modnhoodietan_happysmile.png"
image boy_n3_sad = "images/aravind_modnhoodietan_sad.png"

# boy n4 sprites
image boy_n4_angry = "images/modnh_bgd_angry.png"
image boy_n4_happy = "images/modnh_bgd_happysmile.png"
image boy_n4_sad = "images/modnh_bgd_sad.png"

# Old man Sprites
image old_man_angry = "images/mmk_mdnylw_happylaugh.png"
image old_man_happy = "images/sk_bc_happysmile.png"
image old_man_sad = "images/sk_bc_sad.png"

# girl sprites
image girl_n1_angry = "images/sk_bc_angry.png"
image girl_n1_happy = "images/sk_bc_happysmile.png"
image girl_n1_sad = "images/sk_bc_sad.png"

# drinks
image b_matcha = "images/ban_matcha.png"
image iced_tea = "images/iced tea.png"
image cin_latte = "images/cin_latte.png"

# typewriter animation
define config.default_textshader = "typewriter"
default preferences.text_cps = 40

# charcater transform
transform bigger:
    zoom 1.3

# drink shake animation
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


# game start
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

    "Everything in the store is ready to open"
    "You are so exited to see all your hardwork pay off."
    "And you can't wait for people to try your delicoius drinks"
    "You open the door, and flip the open sign"
    $ renpy.notify("The store is open!")
    "And then you wait for your first customer."
    $ renpy.pause(2.5, hard=True)
    "An old man walks through the door."
    e_nvl "This is NVL mode."
    e_nvl "This is another line of NVL dialogue."

    return