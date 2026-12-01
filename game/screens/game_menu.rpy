### Game Menu screen ############################################################
##
## This lays out the basic common structure of a game menu screen. It's called
## with the screen title, and displays the title and navigation.
##
## This screen no longer includes a background, and it no longer transcludes
## its contents. It is intended to be easily removable from any given menu
## screen and thus you are required to do some of the heavy lifting for
## setting up containers for the contents of your menu screens.
##

############################################################
### GAME MENU SCREEN ###
############################################################
screen game_menu():
    ### RETURN ###
    style_prefix "gm"

    add "main_menu_background"

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")

    textbutton _("< return") action Return() pos (80, 10)


############################################################
### GAME MENU STYLES ###
############################################################
style gm_button_text:
    text_align 0.5
    outlines [(15, WHITE)]
    font YELLOWTAIL
    size 80

    color RED
    hover_color GREEN
