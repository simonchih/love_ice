## 主選單：暖棕、香檳金與奶油白。背景原圖維持 gui.main_menu_background。
## 所有尺寸使用遊戲的 1448 × 1086 虛擬座標，由 Ren'Py 等比縮放。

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
        # 朗讀只使用中文選項，裝飾性英文不重複朗讀。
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

    # 向右漸透明的獨立覆蓋層，確保文字可讀且不改動背景圖。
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
            text "心動，從這一刻開始。" style "title_tagline"

        null height 54

        use title_menu_item(_("開始遊戲"), "NEW STORY", Start(), primary=True)

        null height 14

        use title_menu_item(_("讀取存檔"), "LOAD GAME", ShowMenu("load"))

        null height 14

        use title_menu_item(_("遊戲設定"), "PREFERENCES", ShowMenu("preferences"))

        null height 30

        add Solid("#e5c6a13a") xsize 326 ysize 1

        null height 12

        hbox:
            spacing 8

            textbutton _("關於"):
                style "title_utility_button"
                action ShowMenu("about")

            if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):
                textbutton _("說明"):
                    style "title_utility_button"
                    action ShowMenu("help")

            if renpy.variant("pc"):
                textbutton _("離開"):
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
    size 28
    color "#f3e7d8"
    hover_color "#ffffff"
    kerning 2.0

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

## 觸控裝置保留較大的主要按鈕，並放大輔助選項的點擊區域。
style title_utility_button:
    variant "touch"
    ysize 72

style title_utility_button_text:
    variant "touch"
    size 26
