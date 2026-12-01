### Music Room ############################################################
##
## A basic setup for a gallery screen, using Ren'Py's built-in Gallery
## system. More information here:
## https://www.renpy.org/doc/html/rooms.html#music-room
##


############################################################
### PYTHON ###
############################################################

init python:

    # Step 1. Create a MusicRoom instance.
    mr = MusicRoom(fadeout=1.0)

    # Step 2. Add music files.
    # track1.mp3 is a placeholder from here (titled, Days): http://www.hmix.net/music_gallery/image/marriage.htm
    # The file extension was changed to ".mp3" to match track1. Change it to ogg later or any other music extension.

    mr.add("audio/track1.mp3", always_unlocked=True)
    mr.add("audio/track2.mp3", always_unlocked=True)
    mr.add("audio/track3.mp3")
    mr.add("audio/track4.mp3")
    mr.add("audio/track5.mp3")
    mr.add("audio/track6.mp3")
    mr.add("audio/track7.mp3")
    mr.add("audio/track8.mp3")
    mr.add("audio/track9.mp3")
    mr.add("audio/track10.mp3")

############################################################
### MUSIC ROOM SCREEN ###
############################################################
# Used to rotate arrow btns
transform rot_imgbtn(rot):
    rotate rot

# Step 3. Create the music room screen.
screen music_room:
    style_prefix "mr"

    default yadj = ui.adjustment(step=50)

    fixed:
        xysize (575, 730)
        pos (1185, 140)

        add "gui/extras/mr_track_img.png"

        if renpy.music.is_playing():
            text "now playing..." xalign 0.5 ypos 350 style "mrnp_text"

        ## MUSIC PLAYER BUTTONS ##
        hbox:
            yalign 1.0
            xalign 0.5
            spacing 15
            
            style_prefix "mrbtn"
            button:
                foreground Transform("gui/extras/mr_icon_skip.png", matrixcolor=TintMatrix(BROWN), xzoom=-1)
                hover_foreground Transform("gui/extras/mr_icon_skip.png", xzoom=-1)
                selected_foreground Transform("gui/extras/mr_icon_skip.png", xzoom=-1)
                action mr.Previous()

            button:
                if renpy.music.is_playing():
                    foreground Transform("gui/extras/mr_icon_pause.png", matrixcolor=TintMatrix(BROWN))
                    hover_foreground "gui/extras/mr_icon_pause.png"
                    selected_foreground "gui/extras/mr_icon_pause.png"
                    action mr.Stop()
                else:
                    foreground Transform("gui/extras/mr_icon_play.png", matrixcolor=TintMatrix(BROWN))
                    hover_foreground "gui/extras/mr_icon_play.png"
                    selected_foreground "gui/extras/mr_icon_play.png"
                    action mr.Play()


            button:
                foreground Transform("gui/extras/mr_icon_skip.png", matrixcolor=TintMatrix(BROWN))
                hover_foreground "gui/extras/mr_icon_skip.png"
                selected_foreground "gui/extras/mr_icon_skip.png"
                action mr.Next()


    vbox:
        pos (130, 150)

        imagebutton auto "gui/nav/nav_arrow_%s_btn.png":
            at rot_imgbtn(-90)
            xalign 0.5
            action Function(yadj.change, max(0, yadj.value - yadj.step))

        controller_viewport:
            xysize (727, 639)
            
            yadjustment yadj

            draggable True mousewheel True pagekeys True arrowkeys True
            scrollbars None which_stick "left" vscroll_style "nudge"
            has vbox

            for track in range(1, 11):
                if mr.is_unlocked("track{}.mp3".format(track)):
                    $ btntext = "No. {} - Track {}".format(track, track)
                else:
                    $ btntext = "No. {} - ???".format(track)

                textbutton btntext:
                    selected (renpy.music.get_playing() == "audio/track{}.mp3".format(track))
                    action mr.Play("audio/track{}.mp3".format(track))

        imagebutton auto "gui/nav/nav_arrow_%s_btn.png":
            at rot_imgbtn(90)
            xalign 0.5
            action Function(yadj.change, yadj.value + yadj.step)

  

    # Start the music playing on entry to the music room.
    # on "replace" action mr.Play()

    # Restore the main menu music upon leaving.
    on "replaced" action Play("music", "audio/track1.mp3")

############################################################
### STYLES ###
############################################################
style mr_button:
    xysize (727, 125)
    padding (50, 15, 20, 15)
    background Frame("gui/nav/choice_[prefix_]btn.png", 108, 20, 66, 20)
    selected_background Frame("gui/nav/choice_hover_btn.png", 108, 20, 66, 20)


style mr_button_text:
    size 35
    align (0.5, 0.5)

style mrbtn_button:
    xysize (112, 112)
    background "gui/nav/nav_[prefix_]btn.png"


style mrnp_text:
    outlines [(15, WHITE)]
    color GREEN
    size 65
    font YELLOWTAIL

