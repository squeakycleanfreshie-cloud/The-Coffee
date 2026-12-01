### History screen ##############################
##
## This is a screen that displays the dialogue history to the player. While
## there isn't anything special about this screen, it does have to access the
## dialogue history stored in _history_list.
##
## https://www.renpy.org/doc/html/history.html


############################################################
### DEFAULT/DEFINE ###
############################################################

define config.history_length = 100

############################################################
### HISTORY SCREEN ###
############################################################

screen history():

    tag menu

    ## Avoid predicting this screen, as it can be very large.
    predict False


    use game_menu()

    viewport id "histvp":
        xysize (1250, 750)
        xalign 0.5
        ypos 180

        mousewheel True draggable True pagekeys True
        scrollbars None yinitial 1.0

        has vbox:
            spacing 25

        style_prefix "history"

        for h in _history_list:

            frame:
                has vbox:
                    spacing 20
                    yalign 0.5
                if h.who:
                    label h.who style 'history_name':
                        substitute False
                        ## Take the color of the who text
                        ## from the Character, if set
                        if "color" in h.who_args:
                            text_color h.who_args["color"]
                        ysize 80
                else:
                    null height 0
            
                
                $ what = renpy.filter_text_tags(h.what, allow=gui.history_allow_tags)
                text what:
                    substitute False

            

        if not _history_list:
            label _("The dialogue history is empty.")

    vbar value YScrollValue("histvp"):
        ysize 855
        yalign 0.5 xpos 1630

## This determines what tags are allowed to be displayed on the history screen.

define gui.history_allow_tags = { "alt", "noalt", "rt", "rb", "art" }

############################################################
### HISTORY STYLES ###
############################################################

style history_frame:
    xsize 1250
    ysize None
    padding (80, 80, 80, 100)


style history_name:
    xalign 0.0

style history_name_text:
    xpos 20
    color RED
    outlines [(5, BROWN, 10, 10), (5, WHITE)]
    xalign 0.0
    yalign 0.5
    size 100
    font YELLOWTAIL

style history_text:
    align (0.0, 1.0)
    color BROWN

style history_label:
    xalign 0.0

style history_label_text:
    xalign 0.5
