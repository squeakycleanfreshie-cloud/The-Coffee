### Choice screen ############################################################
##
## This screen is used to display the in-game choices presented by the menu
## statement. The one parameter, items, is a list of objects, each with caption
## and action fields.
##
## https://www.renpy.org/doc/html/screen_special.html#choice

############################################################
### CHOICE SCREEN ###
############################################################

screen choice(items):
    style_prefix "choice"

    vbox:
        for i in items:
            textbutton i.caption action i.action

############################################################
### CHOICE STYLES ###
############################################################

style choice_vbox:
    xalign 0.5
    ypos 405
    yanchor 0.5
    spacing 33

style choice_button:
    is default # This means it doesn't use the usual button styling
    xysize (None, 125)
    xminimum 400
    padding (100, 15, 80, 15)
    background Frame("gui/nav/choice_[prefix_]btn.png", 108, 20, 66, 20)

style choice_button_text:
    is default # This means it doesn't use the usual button text styling
    xalign 0.5 yalign 0.5
    idle_color BTN_IDLE_COLOR
    hover_color BTN_HOVER_COLOR
    insensitive_color BTN_INSENSITIVE_COLOR
