### Styles ############################################################
##
## A list of all default styles including a lisst of predefined colors and GUI images.
##

############################################################
### TABLE OF CONTENTS ###
############################################################
# Python
# Initialization
# Dialogue Options
# Interface Options
# Localization
# Default Styles
# Bar Styles

############################################################
### PYTHON ###
############################################################

init python early:
    ## COLORS
    BLACK = "#000000"
    GRAY = "#999999"
    OFFWHITE = "#E1E1E1"
    WHITE = "#FFFFFF"
    CREAM = "#FFF8EB"

    BROWN = "#4F0B0B"
    PINK = "#FE9695"
    RED = "#C63838"

    GREEN = "#53A33C"


    OVERLAY = "#4F0C0C29"


    # BTN Text state color
    BTN_IDLE_COLOR = BROWN
    BTN_HOVER_COLOR = CREAM
    BTN_SELECTED_COLOR = CREAM
    BTN_INSENSITIVE_COLOR = GRAY


    LABEL_COLOR = CREAM
    HYPERLINK_COLOR = GREEN


    ## FONTS
    DEJAVU = "DejaVuSans.ttf"
    ATKINSON = "fonts/Atkinson-Hyperlegible-Regular-102.otf"
    OPENDYS = "_OpenDyslexic3-Regular.ttf"
    YELLOWTAIL = "fonts/Yellowtail-Regular.ttf"
    HAPPYMONKEY = "fonts/HappyMonkey-Regular.ttf"

    ## FONT DICTS
    # Used for preference screen
    FONT_DICT = {
        "DejaVuSans": DEJAVU,
        "Atkinson-Hyperlegible-Regular": ATKINSON,
    }


############################################################
### INITIALIZATION ###
############################################################

## The init offset statement causes the initialization statements in this file
## to run before init statements in any other file.
init offset = -2

## Calling gui.init resets the styles to sensible default values, and sets the
## width and height of the game.
init python:
    gui.init(1920, 1080)



    ### CUSTOM GAME MENU SCREEN ##
    # Override default 'ESC' so it shows our custom pause menu instead.
    # By default "game_menu" calls ShowMenu() and the default argument to which
    # screen is shown is the _game_menu_screen which opens save screen
    # https://www.renpy.org/doc/html/store_variables.html#var-_game_menu_screen
    _game_menu_screen = "pause_menu"
    

define config.check_conflicting_properties = True



############################################################
### GUI CONFIGURATION VARIABLES ###
############################################################
## Some choice gui values have been left in, to make them
## easier to adjust for accessibility purposes e.g. to allow
## players to change the default text font or size by rebuilding the gui.
## You may add more back if you need to adjust them, or find-and-replace
## any instances where they are used directly with their value.




## MOUSE CURSOR ##
define config.mouse = {
    "default" : [ ( "gui/cursor_default.png", 0, 0) ],
    "button" : [ ( "gui/cursor_hover.png", 0, 0) ],
    "menu" : [ ( "gui/cursor_hover.png", 0, 0) ],
}


############################################################
### DIALOGUE OPTIONS ###
############################################################
# https://www.renpy.org/doc/html/gui_advanced.html#gui.preference

# Textbox Opacity
default persistent.dialogue_window_alpha = 1.0

# The typeface for DIALOGUE and CHOICE MENUS only.
default persistent.dialogue_typeface = HAPPYMONKEY

# Dialogue Text Size
default persistent.dialogue_text_size = 33

# Dialogue Text Color
default persistent.dialogue_color = BROWN


############################################################
### INTERFACE OPTIONS ###
############################################################
# The text font for buttons
define gui.interface_text_font = gui.preference("interface_font", HAPPYMONKEY)

# The default size of in-game text
# This includes the Textbuttons, input prompt, menus, etc
define gui.text_size =  gui.preference("size", 33)



############################################################
### LOCALIZATION ###
############################################################

## This controls where a line break is permitted. The default is suitable
## for most languages. A list of available values can be found at
## https://www.renpy.org/doc/html/style_properties.html#style-property-language

define gui.language = "unicode"


############################################################
### STYLE INITIALIZATION ###
############################################################

init offset = -1

############################################################
### DEFAULT STYLES ###
############################################################
style fixed:
    xysize (1920, 1080)

style default:
    font persistent.dialogue_typeface
    size gui.text_size
    language gui.language

style input:
    adjust_spacing False

style hyperlink_text:
    hover_underline True
    color HYPERLINK_COLOR

style gui_text:
    color WHITE
    size gui.text_size
    font gui.interface_text_font

style button:
    xysize (None, None)
    padding (0, 0)

style button_text:
    is gui_text
    yalign 0.5
    xalign 0.0
    ## The color used for a text button when it is neither selected nor hovered.
    idle_color BTN_IDLE_COLOR
    ## The color that is used for buttons and bars that are hovered.
    hover_color BTN_HOVER_COLOR
    ## The color used for a text button when it is selected but not focused. A
    ## button is selected if it is the current screen or preference value.
    selected_color BTN_SELECTED_COLOR
    ## The color used for a text button when it cannot be selected.
    insensitive_color BTN_INSENSITIVE_COLOR

style label_text:
    is gui_text
    size 36
    color LABEL_COLOR

############################################################
### BAR STYLES ###
############################################################
##
## https://www.renpy.org/doc/html/style_properties.html#bar-style-properties
##
## Some interesting ones include the gutter(bar scroll limits) property.
style bar:
    ysize 38
    left_bar Frame("gui/bar/left.png", 6, 6, 6, 6, tile=False)
    right_bar Frame("gui/bar/right.png", 6, 6, 6, 6, tile=False)

style vbar:
    xsize 38
    top_bar Frame("gui/bar/top.png", 6, 6, 6, 6, tile=False)
    bottom_bar Frame("gui/bar/bottom.png", 6, 6, 6, 6, tile=False)

style scrollbar:
    ysize 25
    base_bar Frame("gui/scrollbar/horizontal_[prefix_]bar.png", 6, 6, 6, 6, tile=False)
    thumb Frame("gui/scrollbar/horizontal_[prefix_]thumb.png", 6, 6, 6, 6, tile=False)
    unscrollable 'hide'
    thumb_offset -10

style vscrollbar:
    xsize 25
    base_bar Frame("gui/scrollbar/vertical_[prefix_]bar.png", 6, 6, 6, 6, tile=False)
    thumb Frame("gui/scrollbar/vertical_[prefix_]thumb.png", 6, 6, 6, 6, tile=False)
    unscrollable 'hide'
    thumb_offset -10

style slider:
    ysize 38
    base_bar Frame("gui/slider/horizontal_[prefix_]bar.png", 6, 6, 6, 6, tile=False)
    thumb "gui/slider/horizontal_[prefix_]thumb.png"


style vslider:
    xsize 38
    base_bar Frame("gui/slider/vertical_[prefix_]bar.png", 6, 6, 6, 6, tile=False)
    thumb "gui/slider/vertical_[prefix_]thumb.png"


style frame:
    padding (80, 80)
    background Frame("gui/settings/settings_frame01.png", 90, 90)

style frame2:
    padding (139, 73, 96, 73)
    background Frame("gui/settings/settings_frame02.png", 153, 103, 104, 103)

style tt_frame:
    ysize 142
    padding (164, 64, 53, 45)
    background Frame("gui/notify.png", 147, 0, 57, 0)
    
    
