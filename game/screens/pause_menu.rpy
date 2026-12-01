### Pause Menu ############################################################
##
## Pause menu to replace the default 'esc' key action.
## Remember to change _game_menu to = "pause_menu" in "styles.rpy"
##
############################################################

############################################################
### SCREEN ###
############################################################
screen pause_menu():
    style_prefix "pm"
    add "main_menu_background"
    tag menu

    add OVERLAY

    vbox:
        xalign 0.5
        ypos 0
        spacing 0

        text "Pause"

        textbutton _("RESUME") action Return()
        textbutton _("HISTORY") action ShowMenu("history")
        textbutton _("SAVE/LOAD") action ShowMenu("file_slots")
        textbutton _("OPTIONS") action ShowMenu("preferences")
        textbutton _("EXTRAS") action NullAction()
        textbutton _("TITLE") action MainMenu()
        # textbutton _("QUIT") action Quit()

############################################################
### STYLES ###
############################################################
style pm_button:
    xysize (450, 125)
    padding (50, 15, 20, 15)
    background Frame("gui/nav/choice_[prefix_]btn.png", 108, 20, 66, 20)

style pm_button_text:
    size 35
    align (0.5, 0.5)

style pm_text:
    outlines [(15, WHITE)]
    color RED
    font YELLOWTAIL
    size 150
    xalign 0.5
