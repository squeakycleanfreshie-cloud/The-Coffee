### Main Menu screen ############################################################
##
## Used to display the main menu when Ren'Py starts.
##
## https://www.renpy.org/doc/html/screen_special.html#main-menu

## Replace this with your background image, if you like
image main_menu_background = "gui/menu_background.png"

############################################################
### MAIN MENU SCREEN ###
############################################################

screen main_menu():
    style_prefix "mm"

    ## This ensures that any other menu screen is replaced.
    tag menu

    add "main_menu_background"

    add "gui/title_background.png" ypos 540

    textbutton _("OPTIONS") action ShowMenu("preferences") xpos 160
    textbutton _("LOAD") action ShowMenu("file_slots") xpos 460

    textbutton _("START") action Start() style "mm_start"

    textbutton _("EXTRAS") action ShowMenu("extras") xpos 1460
    
    if renpy.variant("pc"):
        textbutton _("QUIT") action Quit() xpos 1765

    textbutton _("LICENSE") action Show("about") style "help_button" xalign 0.5 ypos 945


   

############################################################
### MAIN MENU STYLES ###
############################################################
style mm_start:
    pos (610, 600)

style mm_start_text:
    font YELLOWTAIL
    color RED
    hover_color GREEN
    outlines [(15, WHITE)]
    size 200

style mm_button:
    ypos 745
    size 50
    anchor (0.5, 0.5)
    left_padding 15
    hover_background Transform("gui/btn_hover_foreground.png", xysize=(68, 80), yoffset=-20)

style mm_button_text:
    color WHITE
    hover_color RED
    hover_outlines [(5, WHITE, 0, 0)]
    
    