### Load and Save screens ############################################################
##
## These screens are responsible for letting the player save the game and load
## it again. Since they share nearly everything in common, both are implemented
## in terms of a third screen, file_slots.
##
## https://www.renpy.org/doc/html/screen_special.html#save
## https://www.renpy.org/doc/html/screen_special.html#load


############################################################
## DEFAULT/DEFINE ###
############################################################

## The width and height of thumbnails used by the save slots.
define config.thumbnail_width = 800
define config.thumbnail_height = 450

############################################################
### FILE SLOTS SCREEN ###
############################################################
##
## Screen for both save/load function.
## Players can't click on the slot, instead, they click on the buttons to save/load/delete
##
############################################################
screen file_slots():
    tag menu

    use game_menu()

    default curr_page = 1

    ### FIRST SAVE SLOT ###
    fixed:
        xysize (508, 750)
        pos (166, 155)

        style_prefix "sl_slot"


        # Show text only if there was a save here already
        if FileLoadable(curr_page):
            ## This is the slot image
            fixed:
                xysize (508, 512)
                add "gui/saveload/sl_slot_background.png"
                add AlphaMask(FileScreenshot(curr_page), mask="gui/saveload/sl_slot_mask.png")
                add "gui/saveload/sl_slot_foreground.png"
            
                ## SLOT TEXT
                vbox:
                    align (0.5, 0.5)
                    label "Slot #{}".format(curr_page)

                    text FileTime(curr_page,
                        format=_("{#file_time}%b %d %Y")
                    ) style "sl_time_text"

                    text FileTime(curr_page,
                        format=_("{#file_time}%T")
                    ) style "sl_time_text"


        else:
            add "gui/saveload/sl_slot_insensitive.png"

        ## DELETE BUTTON ##
        imagebutton auto "gui/saveload/sl_del_%s_btn.png":
            pos (345, 100)
            action FileDelete(curr_page)

        ## Slot Actions Buttons ##
        vbox:
            align (0.5, 1.0) xoffset -5
            spacing 5

            textbutton _("SAVE") action FileSave(curr_page)
            textbutton _("LOAD") action FileLoad(curr_page)
                

    ### SECOND SAVE SLOT ###
    fixed:
        xysize (508, 750)
        xalign 0.5
        ypos 180

        style_prefix "sl_slot"

        ## Slot Actions Buttons ##
        vbox:
            align (0.5, 0.0) xoffset -5
            spacing 5

            textbutton _("SAVE") action FileSave(1+curr_page)
            textbutton _("LOAD") action FileLoad(1+curr_page)


        # Show text only if there was a save here already
        if FileLoadable(1+curr_page):
            ## This is the slot image
            fixed:
                yalign 1.0
                # xysize (508, 512)
                add "gui/saveload/sl_slot_background.png"
                add AlphaMask(FileScreenshot(1+curr_page), mask="gui/saveload/sl_slot_mask.png")
                add "gui/saveload/sl_slot_foreground.png"
            
                ## SLOT TEXT
                vbox:
                    align (0.5, 0.5)
                    label "Slot #{}".format(1+curr_page)

                    text FileTime(1+curr_page,
                        format=_("{#file_time}%b %d %Y")
                    ) style "sl_time_text"

                    text FileTime(1+curr_page,
                        format=_("{#file_time}%T")
                    ) style "sl_time_text"

           

        else:
            add "gui/saveload/sl_slot_insensitive.png" yalign 1.0

        ## DELETE BUTTON ##
        imagebutton auto "gui/saveload/sl_del_%s_btn.png":
            pos (345, 340)
            action FileDelete(1+curr_page)

        

    ### THIRD SAVE SLOT ###
    fixed:
        xysize (508, 750)
        pos (1205, 155)

        style_prefix "sl_slot"


        # Show text only if there was a save here already
        if FileLoadable(2 + curr_page):
            ## This is the slot image
            fixed:
                # xysize (508, 512)
                add "gui/saveload/sl_slot_background.png"
                add AlphaMask(FileScreenshot(2 + curr_page), mask="gui/saveload/sl_slot_mask.png")
                add "gui/saveload/sl_slot_foreground.png"
            
                ## SLOT TEXT
                vbox:
                    align (0.5, 0.5)
                    label "Slot #{}".format(2 + curr_page)

                    text FileTime(2 + curr_page,
                        format=_("{#file_time}%b %d %Y")
                    ) style "sl_time_text"

                    text FileTime(2 + curr_page,
                        format=_("{#file_time}%T")
                    ) style "sl_time_text"


        else:
            add "gui/saveload/sl_slot_insensitive.png"

        ## DELETE BUTTON ##
        imagebutton auto "gui/saveload/sl_del_%s_btn.png":
            pos (345, 100)
            action FileDelete(2 + curr_page)

        ## Slot Actions Buttons ##
        vbox:
            align (0.5, 1.0) xoffset -5
            spacing 5

            textbutton _("SAVE") action FileSave(2 + curr_page)
            textbutton _("LOAD") action FileLoad(2 + curr_page)


    ### PAGE BUTTONS ###
    ## Will use same styles as gallery since it's already defined.
    hbox:
        style_prefix "galpages"

        xalign 0.5
        ypos 930
        spacing 15

        imagebutton auto "gui/nav/nav_arrow_%s_btn.png":
            yalign 0.5
            sensitive (curr_page > 1)
            at rot_imgbtn(-180) # this is defined in music_room.rpy
            action SetScreenVariable("curr_page", max(1, curr_page - 1))

        for page_num in range(1, 6): # This will give 5 pages total
            button:
                text "{}".format(page_num) align (0.5, 0.5)
                selected (curr_page == page_num)
                action SetScreenVariable("curr_page", page_num)


        imagebutton auto "gui/nav/nav_arrow_%s_btn.png":
            yalign 0.5
            sensitive (curr_page < 5)
            action SetScreenVariable("curr_page", min(5, curr_page + 1))



############################################################
### SAVE/LOAD ###
############################################################
style sl_slot_label:
    xalign 0.5

style sl_slot_label_text:
    size 80
    color RED
    outlines [(10, WHITE)]
    font YELLOWTAIL


style sl_time_text:
    xalign 0.5
    text_align 0.5
    size 25
    color BROWN
    outlines [(10, WHITE)]

style sl_slot_button:
    xysize (320, 125)
    padding (50, 15, 20, 15)
    background Frame("gui/nav/choice_[prefix_]btn.png", 108, 20, 66, 20)

style sl_slot_button_text:
    size 35
    align (0.5, 0.5)
    color BROWN
    hover_color BTN_HOVER_COLOR
    insensitive_color BTN_INSENSITIVE_COLOR

