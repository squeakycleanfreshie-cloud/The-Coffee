### Preferences screen ############################################################
##
## The preferences screen allows the player to configure the game to better suit
## themselves.
##
## https://www.renpy.org/doc/html/screen_special.html#preferences


############################################################
### PREFERENCE SCREEN ###
############################################################
screen preferences():
    style_prefix "pref"
    tag menu

    use game_menu()

    default page = 1

    if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):
        textbutton _("controls >"):
            style "gm_button"
            pos (1504, 925)
            action ShowMenu("help")

            tooltip "Show controls screen."

    if page == 2:
        textbutton _("< more\noptions"):
            style "gm_button"
            pos (265, 650)
            action SetScreenVariable("page", 1)

            tooltip "Go to first page of options."
    else:
        textbutton _("< more\noptions"):
            style "gm_button"
            pos (265, 650)
            action SetScreenVariable("page", 2)

            tooltip "Go to second page of options."


    if page == 2:
        use preferences_page2()
    else:
        use preferences_page1()


    ### TOOLTIP ###
    frame:
        style "tt_frame"
        xsize 1200
        ypos 920

        $ tt = GetTooltip()
        if tt:
            text "[tt]" size 25 color BROWN yalign 0.5





screen preferences_page1():
    style_prefix "pref"
    ### PAGE 1 - GENERAL ###
    fixed:
        xysize (560, 500)
        pos (150, 135)

        ## CONTENTS ##
        frame:
            xysize (700, 480)
            

            vbox:
                textbutton _("Fullscreen"):
                    action Preference("display", "toggle")
                    tooltip "Toggle between fullscreen and window mode."

                textbutton _("Skip Unread Text"):
                    action Preference("skip", "toggle")
                    tooltip "Toggle between skipping all text or only read text."

                textbutton _("Skip After Choices"):
                    action Preference("after choices", "toggle")
                    tooltip "Toggle betweeen stopping skip at choices or continue skipping."

                textbutton _("Enable Transitions"):
                    action Preference("transitions", "toggle")
                    tooltip "Toggle between enabling/disabling all transitions."
                    
                

        ## HEADER ##
        frame:
            xalign 0.5
            style_prefix "pref_header"
            text "general"


    ### PAGE 1 - VOLUME ###
    fixed:
        xysize (1080, 750)
        pos (800, 100)

        ## CONTENTS ##
        frame:
            style "frame2"
            yalign 1.0
            xysize (1080, 720)
            has vbox
            null height 20

            hbox:
                text "BGM" yalign 0.5

                null width 0

                hbox:
                    style "pref_slider_hbox"

                    text "min" size 25
                    controller_bar value MixerValue("music", step=None, force_step=True) style "pref_slider" tooltip "Adjust music volume."
                    text "max" size 25


                
                textbutton _("MUTE BGM"):
                    action Preference("music mute", "toggle")
                    style "pref_check"

                    tooltip "Mute music."
                


            hbox:
                text "SFX" yalign 0.5

                null width 0

                hbox:
                    style "pref_slider_hbox"

                    text "min" size 25
                    controller_bar value MixerValue("sfx", step=None, force_step=True) style "pref_slider" tooltip "Adjust sound effect volume."
                    text "max" size 25

                    
                textbutton _("MUTE SFX"):
                    action Preference("sound mute", "toggle")
                    style "pref_check" 

                    tooltip "Mute sound effects."

            
            hbox:
                text "Voice" yalign 0.5
                hbox:
                    style "pref_slider_hbox"

                    text "min" size 25
                    controller_bar value MixerValue("voice", step=None, force_step=True) style "pref_slider" tooltip "Adjust voice volume."
                    text "max" size 25

                    
                textbutton _("MUTE VOICE"):
                    style "pref_check" 
                    action Preference("voice mute", "toggle")

                    tooltip "Mute voice."



            null height 80

            textbutton _("Self-Voicing") action Preference("self voicing", "toggle") yalign 1.0 left_padding 0 xsize 300 tooltip "Toggle self-voicing ON/OFF."

        ## HEADER ##
        frame:
            xalign 0.5 xoffset 10
            style_prefix "pref_header"
            text "volume" xsize 615
            
            

screen preferences_page2():
    style_prefix "pref"
    ### PAGE 2 - CDD ###
    frame:
        anchor (0, 0)
        xysize (700, 500)
        pos (80, 150)

        add text_preview yoffset -10

    ### PAGE 2 - TEXT CONT. ###

    fixed:
        xysize (1080, 500)
        pos (800, 100)

        ## CONTENTS ##
        frame:
            style "frame2"
            yalign 1.0
            xysize (1080, 480)
            has vbox:
                spacing 25

            null height 20


            hbox:
                text "Textbox Opacity" yalign 0.5 
                hbox:
                    xsize 535
                    xfill True
                    yalign 0.5
                    xalign 1.0

                    text "min" size 25
                    controller_bar value FieldValue(persistent, "dialogue_window_alpha", range=1.0, step=0.1, force_step=True):
                        style "pref_slider"
                        tooltip "Adjust the textbox opacity."

                    text "max" size 25


            hbox:
                text "Text Size" yalign 0.5
                hbox:
                    xsize 535
                    xfill True
                    yalign 0.5
                    xalign 1.0

                    text "min" size 25
                    controller_bar value FieldValue(persistent, "dialogue_text_size", step=2, min=25, max=45, force_step=True):
                        style "pref_slider"
                        released Function(text_preview.update_text)
                        tooltip "Adjust the text size."

                    text "max" size 25


            hbox:
                text "Text Speed" yalign 0.5
                hbox:
                    xsize 560 xoffset 27
                    xfill True
                    yalign 0.5
                    xalign 1.0

                    text "min" size 25
                    controller_bar value FieldValue(preferences, "text_cps", range=30.0, step=3, force_step=True, max_is_zero=True):
                        style "pref_slider"

                        released Function(text_preview.update_text)
                        tooltip "Adjust how fast text appears."

                    text "instant" size 25


            hbox:
                text "Auto-Wait Time" yalign 0.5
                hbox:
                    xsize 535
                    xfill True
                    yalign 0.5
                    xalign 1.0

                    text "min" size 25
                    controller_bar value FieldValue(preferences, "afm_time", range=200, step=20, force_step=True):
                        style "pref_slider"

                        tooltip "Adjust how long it takes till the next dialogue appears in auto mode."

                    text "max" size 25




        ## HEADER ##
        frame:
            xalign 0.5 xoffset 10
            style_prefix "pref_header"
            text "text cont."


    ### PAGE 2 - TYPEFACE ###
    
    fixed:
        xysize (1055, 390)
        pos (825, 575)


        ## CONTENTS ##
        frame:
            yalign 1.0
            xysize (1055, 370)
            grid 2 2:
                align (0.5, 0.5)
                xspacing 80
                yspacing 10

                style_prefix "pref_radio"

                textbutton _("Default"):
                    action SetField(persistent, "dialogue_typeface", HAPPYMONKEY), Function(text_preview.update_text)
                    tooltip "Change typeface to Default."

                textbutton _("{font=DejaVuSans.ttf}DejaVuSans{/font}"):
                    action SetField(persistent, "dialogue_typeface", DEJAVU), Function(text_preview.update_text)
                    tooltip "Change typeface to DejaVuSans."


                textbutton _("{font=_OpenDyslexic3-Regular.ttf}Open Dyslexic{/font}"):
                    action SetField(persistent, "dialogue_typeface", OPENDYS), Function(text_preview.update_text)
                    tooltip "Change typeface to OpenDyslexic."

                textbutton _("{font=fonts/Atkinson-Hyperlegible-Regular-102.otf}Atkinson Hyperlegible{/font}"):
                    action SetField(persistent, "dialogue_typeface", ATKINSON), Function(text_preview.update_text)
                    tooltip "Change typeface to Atkinson Hyperlegible."


        ## HEADER ##
        frame:
            xalign 0.5 
            style_prefix "pref_header"
            text "typeface"





############################################################
### PREF STYLES ###
############################################################
style pref_header_frame:
    padding (41, 30, 158, 25)
    ysize 130
    xminimum 477
    background Frame("gui/settings/settings_header.png", 44, 0, 151, 0)


style pref_header_text:
    font YELLOWTAIL
    color CREAM
    size 50
    align (0.5, 0.5)

style pref_vbox:
    spacing 15

style pref_hbox:
    xsize 830
    spacing 10
    


style pref_frame:
    align (0.5, 1.0)
    top_padding 100
    left_padding 100

style pref_button:
    xsize 450
    yalign 0.5
    padding (20, 10, 20, 10)
    foreground Transform("gui/settings/check_[prefix_]foreground.png", xalign=1.0)

style pref_button_text:
    size 33
    color BROWN


style pref_text:
    color BROWN
    size 33
    font HAPPYMONKEY


style pref_slider:
    xsize 388
    ysize 40
    yalign 0.5
    base_bar "gui/settings/slider_background.png"
    thumb "gui/settings/slider_idle_thumb.png"
    hover_thumb "gui/settings/slider_hover_thumb.png"
    thumb_offset -5


style pref_slider_hbox:
    xsize 535
    yalign 0.5
    xalign 1.0
    
    
style pref_check:
    xsize 125
    yalign 0.5
    xalign 1.0

    padding (60, 10, 20, 10)
    foreground "gui/settings/check_[prefix_]foreground.png"

style pref_check_text:
    text_align 0.5
    size 25
    color BROWN
    hover_color RED
    font HAPPYMONKEY


style pref_radio_button:
    xsize 300
    yalign 0.5
    xalign 1.0

    padding (20, 10, 60, 10)
    foreground Transform("gui/settings/radio_[prefix_]foreground.png", xalign=1.0, yalign=0.5)

style pref_radio_button_text:
    is pref_check_text
    size 33
    align (0.5, 0.5)
    





