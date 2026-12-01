### Input screen ############################################################
##
## This screen is used to display renpy.input. The prompt parameter is used to
## pass a text prompt in.
##
## This screen must create an input displayable with id "input" to accept the
## various input parameters.
##
## https://www.renpy.org/doc/html/screen_special.html#input


############################################################
### INPUT SCREEN ###
############################################################

screen input(prompt):
    style_prefix "input"

    window:
        # This makes the background the same as the ADV dialogue box
        background Transform(Image("gui/textbox.png", xalign=0.5, yalign=1.0), alpha=persistent.dialogue_window_alpha)

        vbox:
            xanchor 0.0 ypos 20 spacing 10
            text prompt:
                style "input_prompt"
                color persistent.dialogue_color
                font persistent.dialogue_typeface

                outlines [(3, WHITE)]
                
            input id "input":
                color persistent.dialogue_color
                font persistent.dialogue_typeface


############################################################
### INPUT STYLES ###
############################################################

style input_prompt:
    xalign 0.0

style input:
    xalign 0.0
    xmaximum 1116




