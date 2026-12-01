### About screen ############################################################
##
## This screen gives credit and copyright information about the game and Ren'Py.
##
## There's nothing special about this screen, and hence it also serves as an
## example of how to make a custom screen.

## Text that is placed on the game's about screen. Place the text between the
## triple-quotes, and leave a blank line between paragraphs.


############################################################
## DEFAULT/DEFINE ###
############################################################

define gui.about = _p("""
EasyRenPyGui is made by {a=https://github.com/shawna-p}Feniks{/a} {a=https://feniksdev.com/}@feniksdev.com{/a}

This GUI pack was made in collaboration between {a=https://otojang.itch.io/}Otoke Neko{/a} and {a=https://solarprotagonist.itch.io/}SolarProtagonist{/a}
""")

############################################################
### ABOUT SCREEN ###
############################################################
## Uses the same styles as confirm screen.

screen about():
    style_prefix "about"

    modal True

    add OVERLAY

    fixed:
        xysize (953, 757)
        xalign 0.5
        ypos 80

        add "gui/popup_background.png"
        vbox:
            pos (180, 150)
            label "LICENSE" style "confirm_notice"
            
            viewport id "abtid":
                xysize (650, 300)
                align (0.5, 0.5) 
                draggable True pagekeys True arrowkeys True mousewheel True
                scrollbars None

                has vbox

                text "[config.name!t]" 
                text _("Version [config.version!t]\n") 

                if gui.about:
                    text "[gui.about!t]\n" 

                text _("Made with {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only].\n\n[renpy.license!t]")

            
            null height 20

            textbutton _("CLOSE") action Hide() style "confirm_button" yalign 1.0

        vbar value YScrollValue("abtid"):
            ysize 300
            xpos 850
            yalign 0.5


############################################################
### ABOUT STYLES ###
############################################################
style about_text:
    is confirm_prompt