### Confirm screen ############################################################
##
## The confirm screen is called when Ren'Py wants to ask the player a yes or no
## question.
##
## https://www.renpy.org/doc/html/screen_special.html#confirm

############################################################
### TABLE OF CONTENTS ###
# Confirm Screen
# Confirm Styles
# Skip Indicator Screen
# Skip Indicator Styles
# Notify Screen
# Notify Styles

############################################################
### CONFIRM SCREEN ###
############################################################

screen confirm(message, yes_action, no_action=None, title="NOTICE"):

    ## Ensure other screens do not get input while this screen is displayed.
    modal True

    zorder 200

    style_prefix "confirm"

    add OVERLAY

    fixed:
        xysize (953, 757)
        xalign 0.5
        ypos 80

        add "gui/popup_background.png"
        
        vbox:

            label title style "confirm_notice"
            text _(message) style "confirm_prompt" 

            hbox:

                textbutton _("Confirm") action yes_action
                # Modified so you can just have a confirmation prompt
                if no_action is not None:
                    textbutton _("Cancel") action no_action

    ## Right-click and escape answer "no".
    if no_action is not None:
        key "game_menu" action no_action
    else:
        key "game_menu" action yes_action


############################################################
### CONFIRM STYLES ###
############################################################

style confirm_vbox:
    align (0.5, 0.5)
    xoffset 20 
    spacing 45

style confirm_notice:
    xalign 0.5

style confirm_notice_text:
    font YELLOWTAIL
    size 80
    color BROWN

style confirm_prompt:
    xalign 0.5
    color BROWN
    textalign 0.5
    align (0.5, 0.5)
    layout "subtitle"
    xsize 600
    

style confirm_hbox:
    xalign 0.5
    spacing 45
    ypos 100

style confirm_button:
    xalign 0.5
    xysize (315, 125)
    padding (50, 15, 20, 15)
    background Frame("gui/nav/choice_[prefix_]btn.png", 108, 20, 66, 20)

style confirm_button_text:
    textalign 0.5
    align (0.5, 0.5)
    



############################################################
### SKIP INDICATOR SCREEN ###
############################################################
##
## The skip_indicator screen is displayed to indicate that skipping is in
## progress.
##
## https://www.renpy.org/doc/html/screen_special.html#skip-indicator

screen skip_indicator():

    zorder 100
    style_prefix "skip"

    text _("skipping >>>") at skip_blink() pos (20, 20)


transform skip_blink():
    linear 0.5 alpha 1.0
    pause 0.5
    linear 1.0 alpha 0.3
    repeat
    



############################################################
### SKIP INICATOR STYLES ###
############################################################

style skip_text:
    size 80
    font YELLOWTAIL
    color RED
    outlines [(15, WHITE)]

############################################################
### NOTIFY SCREEN ###
############################################################
##
## The notify screen is used to show the player a message. (For example, when
## the game is cksaved or a screenshot has been taken.)
##
## https://www.renpy.org/doc/html/screen_special.html#notify-screen

screen notify(message):

    zorder 100
    style_prefix "notify"

    frame at notify_appear:
        text "[message!tq]"

    timer 3.25 action Hide('notify')


transform notify_appear:
    on show:
        alpha 0
        linear .25 alpha 1.0
    on hide:
        linear .5 alpha 0.0

############################################################
### NOTIFY STYLES ###
############################################################

style notify_frame:
    is tt_frame
    ypos 20

style notify_text:
    size 25
    color BROWN
    font HAPPYMONKEY



