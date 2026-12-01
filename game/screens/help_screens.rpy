### Help Screen ############################################################
##
## A screen that gives information about key and mouse bindings. It uses other
## screens (keyboard_help, mouse_help, and gamepad_help) to display the actual
## help.


############################################################
### HELP SCREENS ###
############################################################        

screen help():
    style_prefix "help"

    default device = "keyboard" if pad_config.is_using_keyboard() else "mouse" if pad_config.is_using_mouse() else "gamepad"
    default tabs = ["keyboard", "mouse", "gamepad"]

    tag menu

    use game_menu()

    textbutton _("options >"):
        style "gm_button"
        pos (1504, 925)
        action ShowMenu("preferences")

    hbox:
        xalign 0.5
        ypos 165
        spacing 15

        if pad_config.is_using_controller():
            icon_button caption _("Previous Page") kind icn.page_left:
                action CycleScreenVariable("device", tabs, reverse=True)
                keymap_only True
        
        textbutton _("KEYBOARD") action SetScreenVariable("device", "keyboard") keyboard_focus False
        textbutton _("MOUSE") action SetScreenVariable("device", "mouse") keyboard_focus False
        textbutton _("CONTROLLER") action SetScreenVariable("device", "gamepad") keyboard_focus False

        if pad_config.is_using_controller():
            icon_button caption _("Next Page") kind icn.page_right:
                action CycleScreenVariable("device", tabs)
                keymap_only True

    frame:
        xysize (1700, 700)
        xalign 0.5
        ypos 280
        has hbox
        

        if device == "keyboard":
            use keyboard_help()
        elif device == "mouse":
            use mouse_help()
        elif device == "gamepad":
            use gamepad_help()


### KEYBOARD SCREEN ###

screen keyboard_help():
    grid 2 6:

        label _("Enter")
        text _("Advances dialogue and activates the interface.")
        

        label _("Space")
        text _("Advances dialogue without selecting choices.")

        label _("Arrow Keys")
        text _("Navigate the interface.")

        label _("Escape")
        text _("Accesses the game menu.")

        label _("Ctrl")
        text _("Skips dialogue while held down.")

        label _("Tab")
        text _("Toggles dialogue skipping.")

    grid 2 6:
        label _("Page Up")
        text _("Rolls back to earlier dialogue.")

        label _("Page Down")
        text _("Rolls forward to later dialogue.")

        label "H"
        text _("Hides the user interface.")

        label "S"
        text _("Takes a screenshot.")

        label "V"
        text _("Toggles assistive {a=https://www.renpy.org/l/voicing}self-voicing{/a}.")

        label "Shift+A"
        text _("Opens the accessibility menu.")


### MOUSE SCREEN ###

screen mouse_help():

    grid 2 5:

        label _("Left Click")
        text _("Advances dialogue and activates the interface.")

    
        label _("Middle Click")
        text _("Hides the user interface.")

    
        label _("Right Click")
        text _("Accesses the game menu.")

    
        label _("Mouse Wheel Up\nClick Rollback Side")
        text _("Rolls back to earlier dialogue.")

    
        label _("Mouse Wheel Down")
        text _("Rolls forward to later dialogue.")



### GAMEPAD SCREEN ###

screen gamepad_help():
    grid 2 6:
        label _("Right Trigger\nA/Bottom Button")
        text _("Advances dialogue and activates the interface.")

        label _("Left Trigger\nLeft Shoulder")
        text _("Rolls back to earlier dialogue.")

        label _("Right Shoulder")
        text _("Rolls forward to later dialogue.")


        label _("D-Pad, Sticks")
        text _("Navigate the interface.")

        label _("Start, Guide, B/Right Button")
        text _("Accesses the game menu.")

        label _("Y/Top Button")
        text _("Hides the user interface.")

    textbutton _("Calibrate") action GamepadCalibrate() align (0.5, 1.0)

############################################################
### HELP STYLES ###
############################################################
style help_button:
    xysize (450, 125)
    padding (50, 15, 20, 15)
    background Frame("gui/nav/choice_[prefix_]btn.png", 108, 20, 66, 20)
    selected_background Frame("gui/nav/choice_hover_btn.png", 108, 20, 66, 20)

style help_button_text:
    size 35
    align (0.5, 0.5)

style help_hbox:
    xsize 1550
    ysize 550
    spacing 10
    

style help_grid:
    xspacing 35
    yfill True
    align (0.0, 0.0)

style help_label:
    xalign 0.0

style help_label_text:
    color RED
    size 25

style help_text:
    color BROWN
    size 25
    xsize 300
    