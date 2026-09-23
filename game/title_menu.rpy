## Main menu in warm brown, champagne gold, and cream over gui.main_menu_background.
## Sizes use the game's 1448 x 1086 virtual coordinates, scaled by Ren'Py.

transform title_menu_enter(delay=0.0):
    alpha 0.0
    xoffset -12
    pause delay
    easeout 0.55 alpha 1.0 xoffset 0

transform title_menu_focus:
    on idle:
        easeout 0.16 xoffset 0
    on hover:
        easeout 0.16 xoffset 5


screen title_menu_item(caption, subtitle, target, primary=False):

    button:
        style ("title_primary_button" if primary else "title_option_button")
        action target
        at title_menu_focus
        # Read the caption once; omit the decorative subtitle from self-voicing.
        alt caption

        fixed:
            xfill True
            yfill True

            vbox:
                yalign 0.5
                spacing 3

                text caption:
                    style ("title_primary_text" if primary else "title_option_text")

                text subtitle:
                    style ("title_primary_caption" if primary else "title_option_caption")

            text "›":
                style ("title_primary_arrow" if primary else "title_option_arrow")


screen title_menu():

    # A separate overlay fades to the right to keep the menu text readable.
    add "gui/title_menu/shade.svg"

    vbox:
        xpos 54
        ypos 218
        xsize 326
        at title_menu_enter()

        text "LOVE ICE  /  02" style "title_eyebrow"

        null height 17

        if gui.show_name:
            text "[config.name!t]" style "title_logo"

        null height 24

        hbox:
            spacing 12
            add Solid("#dbc09a") xsize 44 ysize 2 yalign 0.5
            text "Your story begins with a spark." style "title_tagline"

        null height 54

        use title_menu_item(_("Start Game"), "NEW STORY", Start(), primary=True)

        null height 14

        use title_menu_item(_("Load Game"), "LOAD GAME", ShowMenu("load"))

        null height 14

        use title_menu_item(_("Preferences"), "PREFERENCES", ShowMenu("preferences"))

        null height 30

        add Solid("#e5c6a13a") xsize 326 ysize 1

        null height 12

        hbox:
            spacing 8

            textbutton _("About"):
                style "title_utility_button"
                action ShowMenu("about")

            if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):
                textbutton _("Help"):
                    style "title_utility_button"
                    action ShowMenu("help")

            if renpy.variant("pc"):
                textbutton _("Quit"):
                    style "title_utility_button"
                    action Quit(confirm=True)

    hbox:
        xpos 54
        ypos 990
        spacing 12
        at title_menu_enter(0.15)

        text "LOVE ICE" style "title_footer"
        text "/" style "title_footer"
        text "VER. [config.version]" style "title_footer"


style title_eyebrow is empty:
    font "DejaVuSans.ttf"
    size 16
    kerning 3.0
    color "#e5c6a1"

style title_logo is empty:
    font gui.interface_text_font
    size 46
    color "#fff3e3"
    outlines [(1, "#33231c30", 0, 2)]

style title_tagline is empty:
    font gui.interface_text_font
    size 19
    color "#e5d3bd"

style title_option_button is button:
    xsize 326
    ysize 86
    padding (24, 12)
    background "gui/title_menu/option_idle.svg"
    hover_background "gui/title_menu/option_hover.svg"
    selected_background "gui/title_menu/option_idle.svg"
    selected_hover_background "gui/title_menu/option_hover.svg"

style title_primary_button is title_option_button:
    ysize 98
    background "gui/title_menu/primary_idle.svg"
    hover_background "gui/title_menu/primary_hover.svg"
    selected_background "gui/title_menu/primary_idle.svg"
    selected_hover_background "gui/title_menu/primary_hover.svg"

style title_option_text is empty:
    font gui.interface_text_font
    size 26
    color "#f3e7d8"
    hover_color "#ffffff"
    kerning 0.0

style title_primary_text is title_option_text:
    color "#503629"
    hover_color "#332016"

style title_option_caption is empty:
    font "DejaVuSans.ttf"
    size 11
    kerning 2.2
    color "#c7ad94"
    hover_color "#f1d8b7"

style title_primary_caption is title_option_caption:
    color "#866246"
    hover_color "#63432e"

style title_option_arrow is empty:
    font "DejaVuSans.ttf"
    size 34
    xalign 1.0
    yalign 0.5
    color "#c7ad94"
    hover_color "#fff3e3"

style title_primary_arrow is title_option_arrow:
    color "#866246"
    hover_color "#503629"

style title_utility_button is button:
    xsize 103
    ysize 56
    padding (0, 0)
    background None
    hover_background Solid("#e5c6a11a")

style title_utility_button_text is empty:
    font gui.interface_text_font
    size 22
    color "#d7c3ac"
    hover_color "#fff3e3"
    xalign 0.5
    yalign 0.5

style title_footer is empty:
    font "DejaVuSans.ttf"
    size 12
    kerning 1.6
    color "#c5ad94"

## Enlarge utility hit areas on touch devices while keeping the main buttons large.
style title_utility_button:
    variant "touch"
    ysize 72

style title_utility_button_text:
    variant "touch"
    size 26
