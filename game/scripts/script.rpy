# The game starts here.
define e = Character("Eileen")
define e_nvl = Character("Eileen", kind=nvl)
image placholder_bg = "placeholder.jpg"

label start:
    scene placholder_bg
    $ renpy.notify("You have now started the GUI preview.")

    "Welcome to the Strawberry Jam GUI Preview!"
    "This GUI Pack was created in collabration between Otoke Neko and SolarProtag."
    
    "This is a super long text sentence meant to showcase how very long text sentences will look with the current settings."

    e "Hi! My name is Eileen. I'm a named character."
    e "This is a longer spoken dialogue line from me to see how the log will look with a character name."

    menu:
        "This is the first choice.":
            "You chose choice 1."
        "This is the second choice.":
            "You chose choice 2."
    e_nvl "This is NVL mode."
    e_nvl "This is another line of NVL dialogue."

    $ answer = renpy.input("Type anything:")

    "You typed [answer]."

    "This concludes the preview."

    return
