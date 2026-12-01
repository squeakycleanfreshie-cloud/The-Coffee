### Gallery ############################################################
##
## A basic setup for a gallery screen, using Ren'Py's built-in Gallery
## system. More information here:
## https://www.renpy.org/doc/html/rooms.html#image-gallery
##

image pink = Transform("#FF556CFF", xysize=(50, 50))
############################################################
### TABLE OF CONTENTS ###
############################################################
# 1. Python
# 2. Images
# 3. Gallery Screen
# 4. Gallery Styles

############################################################
### PYTHON ###
############################################################

init python:

    ## First, some constants to speed up declarations

    ## The size of gallery buttons/thumbnails
    GAL_BTN_SIZE = (571, 386)


    ## For convenience's sake: list off all the gallery image
    ## names we're going to use in this gallery
    GAL_BTNS = [
        'cg_1', 'cg_2', 'cg_3', 'cg_4', 'cg_5', 'cg_6'
    ]

    ## Define the number of pages based on total number of CGs
    ## This gallery displays 3 images per page
    GAL_PAGES = len(GAL_BTNS)//3

    ## Set up the gallery
    gal = Gallery()
    gal.locked_button = "gui/extras/gal_slot_locked.png"
    gal.idle_border = "gui/extras/gal_slot_foreground.png"
    gal.hover_border = "gui/extras/gal_slot_foreground.png"

    ## And declare the various gallery images
    ## These use the names declared in the GAL_BTNS list

    gal.button("cg_1")
    gal.image("cg 1")

    gal.button("cg_2")
    gal.image("cg 2")

    gal.button("cg_3")
    gal.unlock_image("cg 3")

    gal.button("cg_4")
    gal.unlock_image("cg 4")

    gal.button("cg_5")
    gal.unlock_image("cg 5")

    gal.button("cg_6")
    gal.unlock_image("cg 6")


############################################################
### CGs ###
############################################################

## Declarations for the images used in the gallery. May or may not
## be needed if you're using Ren'Py's automatic image names.
image cg 1 = Transform("placeholder.jpg", xysize=(config.screen_width, config.screen_height))
image cg 2 = Transform(GREEN, xysize=(config.screen_width, config.screen_height))
image cg 3 = Transform(CREAM, xysize=(config.screen_width, config.screen_height))
image cg 4 = Transform(RED, xysize=(config.screen_width, config.screen_height))
image cg 5 = Transform(PINK, xysize=(config.screen_width, config.screen_height))
image cg 6 = Transform(BROWN, xysize=(config.screen_width, config.screen_height))



## This is just the button name + _thumb to make it easier to iterate
image cg_1_thumb = Transform("placeholder.jpg", xysize=GAL_BTN_SIZE)
image cg_2_thumb = Transform(GREEN, xysize=GAL_BTN_SIZE)
image cg_3_thumb = Transform(CREAM, xysize=GAL_BTN_SIZE)
image cg_4_thumb = Transform(RED, xysize=GAL_BTN_SIZE)
image cg_5_thumb = Transform(PINK, xysize=GAL_BTN_SIZE)
image cg_6_thumb = Transform(BROWN, xysize=GAL_BTN_SIZE)


############################################################
### GALLERY SCREENS ###
############################################################

screen gallery():
    style_prefix "gal"

    text "PAGES: [GAL_PAGES]" color BROWN
    default curr_page = 1
    $ start_index = (curr_page - 1) * GAL_PAGES
    $ middle_index = start_index + 1
    $ end_index = start_index + 2

    
    ## Display first gallery image
    $ first_img = GAL_BTNS[start_index]
    add gal.make_button(first_img, AlphaMask("{}_thumb".format(first_img), mask="gui/extras/gal_slot_mask.png")):
        pos (100, 145)
    

    ## Display second gallery image
    $ second_img = GAL_BTNS[middle_index]
    add gal.make_button(second_img, AlphaMask("{}_thumb".format(second_img), mask="gui/extras/gal_slot_mask.png")):
        pos (675, 467)

    ## Display third gallery image
    $ third_img = GAL_BTNS[end_index]
    add gal.make_button(third_img, AlphaMask("{}_thumb".format(third_img), mask="gui/extras/gal_slot_mask.png")):
        pos (1245, 138)
    



    ### PAGE BUTTONS ###
    hbox:
        style_prefix "galpages"

        xalign 0.5
        ypos 930
        spacing 15

        if pad_config.is_using_controller():
            icon_button caption _("Previous Page") kind icn.page_left:
                action SetLocalVariable("curr_page", max(1, curr_page - 1))
                sensitive (curr_page > 1)
                keymap_only True
        
        imagebutton auto "gui/nav/nav_arrow_%s_btn.png":
            yalign 0.5
            sensitive (curr_page > 1)
            at rot_imgbtn(-180) # this is in music_room.rpy
            action SetLocalVariable("curr_page", max(1, curr_page - 1))

        for page_num in range(1, GAL_PAGES+1):
            button:
                text "{}".format(page_num) align (0.5, 0.5)
                selected (curr_page == page_num)
                action SetLocalVariable("curr_page", page_num)


        imagebutton auto "gui/nav/nav_arrow_%s_btn.png":
            yalign 0.5
            sensitive (curr_page < GAL_PAGES)
            action SetLocalVariable("curr_page", min(GAL_PAGES, curr_page + 1))
        
        if pad_config.is_using_controller():
            icon_button caption _("Next Page") kind icn.page_right:
                action SetLocalVariable("curr_page", min(GAL_PAGES, curr_page + 1))
                sensitive (curr_page < GAL_PAGES)
                keymap_only True


############################################################
### GALLERY STYLES ###
############################################################

style galpages_button:
    xysize (112, 112)
    yalign 0.5
    background "gui/nav/nav_[prefix_]btn.png"

style galpages_text:
    color BROWN
    hover_color BTN_HOVER_COLOR
    selected_color BTN_SELECTED_COLOR
    insensitive_color BTN_INSENSITIVE_COLOR
