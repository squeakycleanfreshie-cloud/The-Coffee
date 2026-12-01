### GalleryEXTRAS screen ############################################################
##
## Similar to the game menu screen but for the Image Gallery, Music Room, and Replay
##

############################################################
### EXTRAS SCREEN ###
############################################################

screen extras():
    style_prefix "ex"

    tag menu

    default page = 1

    use game_menu()

    if page == 2:
        textbutton _("gallery >"):
            style "gm_button"
            pos (1504, 925)
            action SetScreenVariable("page", 1)

            tooltip "Show image gallery."
    else:
        textbutton _("music >"):
            style "gm_button"
            pos (1504, 925)
            action SetScreenVariable("page", 2)

            tooltip "Show music room."


    if page == 2:
        use music_room()
    else:
        use gallery()


    
