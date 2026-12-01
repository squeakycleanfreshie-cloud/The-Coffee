### Quick menu screen ############################################################
##
## The quick menu is displayed in-game to provide easy access to the out-of-game
## menus.

############################################################
### QUICK MENU SCREEN ###
############################################################

screen quick_menu():

    ## Ensure this appears on top of other screens.
    zorder 100

        
    frame:
        style_prefix "quick"
        background Frame('gui/quickmenu.png',52,25)
        xysize (747,60)
        xalign 0.5
        yalign 1.0

        hbox:

            textbutton _("Back") action Rollback()
            textbutton _("History") action ShowMenu('history')
            textbutton _("Skip") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("Auto") action Preference("auto-forward", "toggle")
            textbutton _("Save") action ShowMenu('file_slots')
            textbutton _("Options") action ShowMenu('preferences')


## This code ensures that the quick_menu screen is displayed in-game, whenever
## the player has not explicitly hidden the interface.

default quick_menu = True

#init python:
    #config.overlay_screens.append("quick_menu")


############################################################
### QUICK MENU STYLES ###
############################################################

style quick_hbox:
    align (0.5, 0.5)
    spacing 8

style quick_button:
    background None
    padding (15, 6, 15, 0)

style quick_button_text:

    size 25
    idle_color BTN_IDLE_COLOR
    hover_color RED
    selected_color GREEN