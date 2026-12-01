### Auto indicator screen ############################################################
##
## This screen is used to indicate that auto-forward mode is in progress.
## Created by me, Feniks. You may remove this whole file if you don't need
## an auto-forward indicator screen.
##

############################################################
### PYTHON ###
############################################################

init python:
    def auto_indicator():
        """
        A function which, when called, determines if the Auto indicator
        should be shown on-screen or not.
        """

        # Auto mode is on
        if preferences.afm_enable and not renpy.get_screen('auto_indicator'):
            renpy.show_screen('auto_indicator')
        # Auto mode is off
        elif not preferences.afm_enable and renpy.get_screen('auto_indicator'):
            renpy.hide_screen('auto_indicator')

        return

    # This adds the auto indicator to a list of overlay functions
    # so that it can automatically show the Auto indicator.
    if auto_indicator not in config.overlay_functions:
        config.overlay_functions.append(auto_indicator)


############################################################
### AUTO INDICATOR SCREEN ###
############################################################

screen auto_indicator():

    zorder 100
    style_prefix "auto"

    add "gui/auto.png" at skip_blink() xalign 1.0 xoffset -20 ypos 20



