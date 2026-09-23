# Game script.

# Declare the characters used in this game. The who_color parameter
# sets the color of each character name.

default iname = "Fei"
default r_num = 0
default love1 = 0
default love2 = 0
default love3 = 0
default love4 = 0
default love5 = 0
default love6 = 0
default love7 = 0
default love8 = 0
default love9 = 0
default love10 = 0
default love11 = 0
default love12 = 0

define s1 = Character("Sophia", who_color="#FF69B4")

image Sophia1 = "01_Sophia_01.png"
image Sophia2 = "01_Sophia_02.png"
image Sophia3 = "01_Sophia_03.png"

define i2 = Character("Isabella", who_color="#FF69B4")

image Isabella1 = "02_Isabella_01.png"
image Isabella2 = "02_Isabella_02.png"
image Isabella3 = "02_Isabella_03.png"

define v3 = Character("Victoria", who_color="#FF69B4")

image Victoria1 = "03_Victoria_01.png"
image Victoria2 = "03_Victoria_02.png"
image Victoria3 = "03_Victoria_03.png"

define o4 = Character("Olivia", who_color="#FF69B4")

image Olivia1 = "04_Olivia_01.png"
image Olivia2 = "04_Olivia_02.png"
image Olivia3 = "04_Olivia_03.png"

define a5 = Character("Amelia", who_color="#FF69B4")

image Amelia1 = "05_Amelia_01.png"
image Amelia2 = "05_Amelia_02.png"
image Amelia3 = "05_Amelia_03.png"

define c6 = Character("Charlotte", who_color="#FF69B4")

image Charlotte1 = "06_Charlotte_01.png"
image Charlotte2 = "06_Charlotte_02.png"
image Charlotte3 = "06_Charlotte_03.png"

define g7 = Character("Gabriella", who_color="#FF69B4")

image Gabriella1 = "07_Gabriella_01.png"
image Gabriella2 = "07_Gabriella_02.png"
image Gabriella3 = "07_Gabriella_03.png"

define j8 = Character("Juliette", who_color="#FF69B4")

image Juliette1 = "08_Juliette_01.png"
image Juliette2 = "08_Juliette_02.png"
image Juliette3 = "08_Juliette_03.png"

define a9 = Character("Arabella", who_color="#FF69B4")

image Arabella1 = "09_Arabella_01.png"
image Arabella2 = "09_Arabella_02.png"
image Arabella3 = "09_Arabella_03.png"

define r10 = Character("Rosalie", who_color="#FF69B4")

image Rosalie1 = "10_Rosalie_01.png"
image Rosalie2 = "10_Rosalie_02.png"
image Rosalie3 = "10_Rosalie_03.png"

define a11 = Character("Anastasia", who_color="#FF69B4")

image Anastasia1 = "11_Anastasia_01.png"
image Anastasia2 = "11_Anastasia_02.png"
image Anastasia3 = "11_Anastasia_03.png"

define s12 = Character("Seraphina", who_color="#FF69B4")

image Seraphina1 = "12_Seraphina_01.png"
image Seraphina2 = "12_Seraphina_02.png"
image Seraphina3 = "12_Seraphina_03.png"

transform fullscreen:
    xysize (config.screen_width, config.screen_height)
    fit "cover"

transform fit_screen:
    xysize (config.screen_width, config.screen_height)
    fit "contain"

# MAP FIX V3: opaque imagemap with explicit pixel hotspots.
# Composite restores the original bright thumbnails on hover.
image school_map_hover = Composite(
    (640, 480),
    (0, 0), "images/maps/school_02.png",
    (211, 134), "images/maps/school_03.png",
    (288, 23), "images/maps/school_04.png",
    (273, 246), "images/maps/school_05.png",
    (499, 174), "images/maps/school_06.png",
    (38, 206), "images/maps/school_07.png",
    (438, 286), "images/maps/school_09.png",
    (141, 352), "images/maps/school_10.png",
    (450, 49), "images/maps/school_11.png",
    )

screen school_map():
    modal True
    zorder 100

    imagemap:
        ground Transform("images/maps/school_02.png", xysize=(config.screen_width, config.screen_height))
        idle Transform("images/maps/school_02.png", xysize=(config.screen_width, config.screen_height))
        hover Transform("school_map_hover", xysize=(config.screen_width, config.screen_height))
        alpha False
        cache False
        # school_03.png
        hotspot (int(211 * config.screen_width / 640), int(134 * config.screen_height / 480), int(122 * config.screen_width / 640), int(92 * config.screen_height / 480)) action Return("school_03")
        # school_04.png
        hotspot (int(288 * config.screen_width / 640), int(23 * config.screen_height / 480), int(122 * config.screen_width / 640), int(92 * config.screen_height / 480)) action Return("school_04")
        # school_05.png
        hotspot (int(273 * config.screen_width / 640), int(246 * config.screen_height / 480), int(122 * config.screen_width / 640), int(92 * config.screen_height / 480)) action Return("school_05")
        # school_06.png
        hotspot (int(499 * config.screen_width / 640), int(174 * config.screen_height / 480), int(122 * config.screen_width / 640), int(92 * config.screen_height / 480)) action Return("school_06")
        # school_07.png
        hotspot (int(38 * config.screen_width / 640), int(206 * config.screen_height / 480), int(122 * config.screen_width / 640), int(92 * config.screen_height / 480)) action Return("school_07")
        # school_09.png
        hotspot (int(438 * config.screen_width / 640), int(286 * config.screen_height / 480), int(122 * config.screen_width / 640), int(92 * config.screen_height / 480)) action Return("school_09")
        # school_10.png
        hotspot (int(141 * config.screen_width / 640), int(352 * config.screen_height / 480), int(122 * config.screen_width / 640), int(92 * config.screen_height / 480)) action Return("school_10")
        # school_11.png
        hotspot (int(450 * config.screen_width / 640), int(49 * config.screen_height / 480), int(122 * config.screen_width / 640), int(92 * config.screen_height / 480)) action Return("school_11")

# The game starts here.
label start:

label room_scene:

    hide screen school_map
    scene expression "images/boys_room3_2.png" at fullscreen
    stop sound
    play music "audio/BGM/room.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/indoors/clock1.ogg"

    show Sophia3 at fullscreen

    "In my dream, an unfamiliar girl leans over me."
    s1 "Time to wake up."
    
    hide Sophia3

    "When I open my eyes, I'm alone in my room. But her voice still lingers in my ears."
    "...I... My name is..."
    
    $ iname = renpy.input("What is your name?") or "Fei"
    
    iname "Time to get up and face another cruel yet beautiful day."
    
    stop music fadeout 2.0
    
    play sound "audio/SE/indoors/door5.ogg"
    
    pause 1.0

label end_turn:
    scene expression "images/maps/school_02.png" at fullscreen
    stop sound
    play music "audio/BGM/spring.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/misc/click.ogg"
    
    window hide
    call screen school_map
    jump expression _return

label go_home:

    hide screen school_map
    scene expression "images/boys_room3_2.png" at fullscreen
    stop sound
    play music "audio/BGM/room.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/indoors/door5.ogg"


    menu:
        "Visit Sophia":
            call girl_room from _call_girl_room
            jump go_home

        "Go to sleep":
            "Sleep...Zzz...Zzz..."
            
            play sound "audio/SE/indoors/clock1.ogg"
            
            pause 3.0
            
            iname "Time to wake up. Today is a fresh start."
            
            stop music fadeout 2.0
            
            play sound "audio/SE/indoors/door5.ogg"
            
            pause 1.0
            
            jump end_turn
    
    return

label girl_room:
    scene expression "images/girl_room.png" at fullscreen
    stop sound
    play music "audio/BGM/gentle2.ogg" fadeout 1.0 fadein 1.0

    if 0 == love1:
        "Ever since moving in, I haven't had a chance to say hello to Sophia next door. Today, I finally work up the courage to knock."
        iname "Excuse me, I'm [iname], from next door. Is this a good time?"
        s1 "Come in! It's unlocked!"
        play sound "audio/SE/indoors/door5.ogg"
        show Sophia1 at fit_screen

        s1 "Hi, I'm Sophia. Don't mind the mess on my desk."
        play sound "audio/SE/moods/thinking.ogg"
        iname "Your voice... I feel like I've heard it somewhere before."
        s1 "Isn't this the first time we've met?"
        iname "Yeah, I must still be half asleep. Need a hand tidying up?"
        s1 "Could you put these books on the shelf for me?"
        "As we tidy up, we chat about life here. Little by little, the awkwardness fades."
        s1 "Thanks. Come over again sometime and I'll make you some tea."
        iname "Sure. It's a promise."

        $ love1 = 1

    elif 1 == love1:
        "A reply comes from inside almost as soon as I knock."
        s1 "[iname]? Come on in!"
        play sound "audio/SE/indoors/door5.ogg"
        show Sophia2 at fit_screen

        s1 "I haven't forgotten that tea I promised you."
        iname "I brought some cookies to go with it."
        s1 "How did you know I like these?"
        iname "I didn't. I just picked the ones I like best."
        play sound "audio/SE/effects/cheerful2.ogg"
        s1 "Then it looks like we have a lot in common."
        "She slides another cup toward me and makes room for me at the table."
        iname "Can I come chat with you again when I'm free?"
        s1 "Of course. Just remember to knock. And... cookies are always welcome."

        $ love1 = 2

    elif 2 <= love1:
        "I knock and wait for Sophia's reply before stepping inside."
        play sound "audio/SE/indoors/door5.ogg"
        $ r_num = renpy.random.randint(1, 3)

        if 1 == r_num:
            show Sophia1 at fit_screen

            s1 "[iname], help me pick a book to read tonight."
            iname "How about this collection of travel essays?"
            s1 "Sounds good. I'll bookmark any places I'd like to visit."
            iname "Then we can plan a route together next time."
            s1 "It's a deal. But you can't leave all the planning to me!"

        elif 2 == r_num:
            show Sophia2 at fit_screen

            s1 "I made the tea a little weaker this time. Try it."
            iname "It's just right. You remembered what I said last time?"
            s1 "Of course. I can't have my guest secretly adding water every time."
            iname "So you noticed."
            s1 "Just tell me next time. I want to know what you like."

        elif 3 == r_num:
            show Sophia3 at fit_screen

            s1 "Perfect timing. I found some photos from my old trips."
            iname "This sunset is beautiful. Where was it taken?"
            s1 "At the beach. I waited ages for the clouds to clear that day."
            iname "No wonder you look so happy."
            s1 "Let's go together next time. Then I won't be the only one in the photos."

    hide Sophia1
    hide Sophia2
    hide Sophia3
    "After saying goodbye to Sophia, I return to my room."
    return

label classroom:
    scene expression "images/classroom_0.png" at fullscreen
    stop sound
    play music "audio/BGM/school2.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/school/class_bell3.ogg"

    if 0 == love11:
        "A teacher is sorting handouts in the classroom."
        show Anastasia2 at fit_screen

        a11 "Hello, I'm Ms. Anastasia. Looking for a seat?"
        iname "Hello, I'm [iname]. I just wanted to get familiar with the classroom."
        a11 "Welcome. Here's a course overview. Ask me if you have any questions."
        iname "Thank you. I'll read it carefully."
        a11 "Take your time. Start with whatever interests you."

        $ love11 = 1

    elif 1 == love11:
        show Anastasia1 at fit_screen

        a11 "[iname], have you read the course overview I gave you?"
        iname "I have, but there's a sample problem I don't quite understand."
        a11 "Let's look at it together. First, circle the information we're given."
        play sound "audio/SE/misc/ding.ogg"
        iname "Oh, so that's where to start!"
        a11 "Exactly. Being willing to ask is the first step toward improving."

        $ love11 = 2

    elif 2 == love11:
        $ r_num = renpy.random.randint(1, 3)

        if 1 == r_num:
            show Anastasia1 at fit_screen

            a11 "Which practice problem would you like to try first today?"
            iname "The last one. It looks like a challenge."
            a11 "Good. Give it a try. I'll be right here."

        elif 2 == r_num:
            show Anastasia2 at fit_screen

            iname "I finally solved it on my own!"
            a11 "Well done. Can you explain your approach?"
            iname "Sure. This time, I'll do the explaining."
            a11 "All right. I'm all ears."

        elif 3 == r_num:
            show Anastasia3 at fit_screen

            a11 "Tired of studying? Look out the window and rest your eyes for a moment."
            iname "You should take a break too."
            a11 "All right. We'll get back to it together after a little rest."

    return

label girl_toilet:
    scene expression "images/girls_restroom_2.png" at fullscreen
    stop sound
    play music "audio/BGM/peaceful.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/indoors/door5.ogg"

    if 0 == love8:
        "I hear someone calling for help by the door and peek inside to check."
        show Juliette2 at fit_screen

        play sound "audio/SE/nature/water_drop1.ogg"
        j8 "Excuse me, could you get the janitor? This faucet won't turn off properly."
        iname "Sure, I'll go right now."
        j8 "Thanks! I'm Juliette."
        iname "I'm [iname]. Stay away from the puddle for now."
        j8 "Okay. Be careful not to slip either."

        $ love8 = 1

    elif 1 == love8:
        show Juliette1 at fit_screen

        j8 "[iname], perfect timing! I never got to thank you properly."
        iname "Did the faucet get fixed?"
        j8 "Yes, thanks to you finding someone to help."
        iname "It was nothing. I'll wait for you outside."
        j8 "Okay! I'll buy you some juice in a minute!"

        $ love8 = 2

    elif 2 == love8:
        $ r_num = renpy.random.randint(1, 3)

        if 1 == r_num:
            show Juliette1 at fit_screen

            j8 "[iname], want to get juice together again today?"
            iname "Sure. My treat this time."
            j8 "Then I'll take my time choosing."

        elif 2 == r_num:
            show Juliette2 at fit_screen

            j8 "Don't worry, the faucet is behaving today."
            iname "So your temporary errand runner gets a break?"
            j8 "Yep. Just keep me company."

        elif 3 == r_num:
            show Juliette3 at fit_screen

            j8 "I was just about to leave. Are you heading back too?"
            iname "Yeah. Want to walk to the school gate together?"
            j8 "Sure. Give me a second, I'll be right there."

    return

label police_office:
    scene expression "images/police.png" at fullscreen
    stop sound
    play music "audio/BGM/calm.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/indoors/door5.ogg"

    if 0 == love12:
        "I bring the wallet I found at the bus stop to the police station. An officer looks up from behind the counter."
        show Seraphina1 at fit_screen

        s12 "Hello. How can I help you?"
        iname "I found this wallet and wanted to hand it in."
        s12 "Thank you for bringing it in. I'm Seraphina. May I have your name?"
        iname "I'm [iname]. I found it by a bus stop nearby."
        s12 "[iname]... All right, I've written that down. Can you tell me roughly what time it was?"
        "I think back over what happened as she patiently checks each detail."
        iname "I hope the owner gets it back soon."
        s12 "We'll take care of it. They'll be relieved to find everything still inside."
        s12 "Take care on your way home, and thank you for helping."

        $ love12 = 1

    elif 1 == love12:
        show Seraphina2 at fit_screen

        s12 "[iname], good to see you again. Here about the wallet?"
        iname "Yeah. I was passing by and wondered if you'd found the owner."
        s12 "They've already picked it up. They specifically asked us to thank you."
        iname "That's great. I was worried there might be something they needed urgently in there."
        s12 "You seem more worried than the owner."
        iname "If I lost my wallet, I probably wouldn't even have money for lunch."
        play sound "audio/SE/effects/cheerful2.ogg"
        "Her serious expression softens, and she gives a quiet laugh."
        s12 "Then keep yours safe. I hope our next meeting is just another friendly chat too."
        iname "Sure. And don't get so busy you forget lunch."

        $ love12 = 2

    elif 2 <= love12:
        $ r_num = renpy.random.randint(1, 3)

        if 1 == r_num:
            show Seraphina1 at fit_screen

            s12 "[iname], you've been looking at that noticeboard for a while."
            iname "This anti-scam poster is really fun. Did you make it?"
            s12 "Yes. I hoped it would get people to stop and read. Is it too flashy?"
            iname "No. It even got me to read all the advice."
            s12 "Then it was worth it. Thanks for the feedback."

        elif 2 == r_num:
            show Seraphina2 at fit_screen

            s12 "You're quiet today. Something on your mind?"
            iname "You looked busy. I didn't want to interrupt."
            s12 "I've just finished up. I have a few minutes if you want to talk."
            iname "Then let me tell you something funny that happened today."
            s12 "I'd like that. A cheerful story is always welcome during a shift."

        elif 3 == r_num:
            show Seraphina3 at fit_screen

            s12 "Good timing. I'm just about to finish my shift."
            iname "Long day? Did you get a proper meal today?"
            s12 "I did. I remembered your reminder. Still haven't decided on dinner, though."
            iname "There's a noodle shop nearby. Want to go together?"
            s12 "Sure, once I finish handing over. Today, you can show me one of your favorite places."

    hide Seraphina1
    hide Seraphina2
    hide Seraphina3
    return

label beach_scene:
    scene expression "images/sea.png" at fullscreen
    stop sound
    play music "audio/BGM/summer.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/human/footsteps.ogg"

    iname "The sea today... It's even prettier than I imagined."

    iname "The breeze is cool, and the sound of the waves is so relaxing."

    iname "I've come all the way to the beach. It feels like a waste to just stand here looking."

    iname "Hmm... I think I'll go for a swim."

    iname "The waves don't look that big, anyway."

    # Switch to a swimming or open-water background here if one is available.
    # scene beach_sea
    # with dissolve

    iname "Whew... The water's colder than I expected."

    iname "But once I get moving, it feels pretty good."

    iname "Just a little farther..."

    pause 1.0

    iname "...Huh?"

    play music "audio/BGM/horror.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/human/heartbeat.ogg" loop
    iname "Wait, did I swim too far out?"

    iname "The shore... Why does it suddenly look so far away?"

    iname "Never mind. I'll swim back first."

    pause 1.0

    iname "Huff... Huff..."

    iname "What's happening?"

    iname "I keep swimming toward the shore... Why doesn't it seem any closer?"

    iname "No... My arms are getting weak."

    iname "Stay calm... Don't panic."

    iname "Just swim slowly... Nice and slow..."

    pause 1.5

    iname "Hah... Hah..."

    iname "Oh no..."

    iname "My leg... It's cramping..."

    iname "Wait..."

    iname "Is anyone there...?"

    iname "Help..."

    pause 1.0

    iname "I can't... I can't get my voice out..."

    iname "So tired..."

    iname "I can barely... keep my eyes open..."

    iname "I shouldn't have... swum out this far..."

    iname "……"

    iname "The sound of the waves..."

    iname "Why does it suddenly... sound so far away...?"

    stop sound fadeout 2.0
    stop music fadeout 2.0

    pause 2.0

    jump bad_end

label bad_end:
    scene black
    stop sound fadeout 1.0
    play music "audio/BGM/horror.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/emotions/short_tone03.ogg"

    centered "{size=60}THE END{/size}"

    pause 2.0

    centered "{size=38}A Summer Lost Beneath the Waves{/size}"

    pause 3.0

    return

label end_run_menu:
    stop sound fadeout 0.5
    
    menu:
        "Go home":
            jump go_home
        "Keep exploring":
            jump end_turn

label school_03:
    scene expression "images/school_building2_0.png" at fullscreen
    stop sound
    play music "audio/BGM/heroine.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/human/footsteps.ogg"
    
    if 0 == love3:
        "Afternoon sunlight filters through the leaves beside the school building. A breeze carries the faint scent of grass."

        "I'm walking along the path beside the school, about to head back to class, when I notice a girl up ahead."
        
        show Victoria2 at fit_screen
        
        iname "……"

        iname "She's so pretty..."
    
        "I accidentally say what I'm thinking out loud."
    
        v3 "Hmm?"
    
        "The girl looks up, and our eyes meet."
    
        iname "Ah! N-nothing!"
    
        v3 "Really?"
    
        "She tilts her head slightly, a hint of a smile on her lips."
    
        v3 "Because I thought I heard someone say I was pretty."
    
        iname "You must have misheard."
    
        v3 "But we're the only two people here."
    
        iname "……"
    
        v3 "Hehe."
    
        "She can't help laughing."
    
        v3 "You're pretty funny."
    
        iname "Teasing someone you just met isn't exactly polite either."
    
        v3 "Have we only just met?"
    
        iname "Huh?"
    
        v3 "You really don't remember me at all?"
        
        hide Victoria2
    
        "She takes two steps closer and looks up at me carefully."
        
        show Victoria2 at fullscreen
    
        play sound "audio/SE/human/heartbeat.ogg"
        "The sudden closeness makes me instinctively take a small step back."

        $ love3 = 1
    
    elif 1 == love3:
    
        show Victoria1 at fit_screen
    
        iname "Wait... Have we met before?"

        v3 "Well, not properly."
    
        v3 "Remember helping pick up those handouts scattered in the hallway after school?"
    
        iname "That time..."
    
        play sound "audio/SE/moods/thinking.ogg"
        "I think for a moment and vaguely remember something like that happening."
    
        iname "Oh, you were there too?"
    
        v3 "Yeah."
    
        v3 "I wanted to thank you, but you left as soon as you finished picking them up."
    
        iname "I was just lending a hand. You don't have to thank me."
    
        v3 "But it really helped me a lot."
    
        "She gives me a gentle smile."
    
        v3 "So... thank you."
    
        iname "Um... You're welcome."
    
        "That's strange."
    
        "It was just a simple thank-you, but suddenly I don't know where to look."
    
        v3 "Are you blushing?"
    
        iname "No, I'm not."
    
        v3 "Yes, you are."
    
        iname "It's the sun."
    
        v3 "We're standing in the shade."
    
        iname "……"
    
        v3 "Pfft... Hahaha."
    
        iname "You really like teasing people, don't you?"
    
        v3 "Maybe just the ones with funny reactions."
    
        iname "So I'm your new toy?"
    
        v3 "I'm still deciding."
    
        iname "Please don't spend your time deciding things like that."
    
        $ love3 = 2
    
    elif 2 == love3:
        $ r_num = renpy.random.randint(1, 3)
        
        if 1 == r_num:
            show Victoria1 at fullscreen
        elif 2 == r_num:
            show Victoria2 at fullscreen
        elif 3 == r_num:
            show Victoria3 at fit_screen
            
        v3 "Where are you heading now?"

        iname "I was going to wander around. You?"

        v3 "Me too."

        v3 "But..."

        iname "But?"

        v3 "I only transferred here recently. I'm still not familiar with this building."

        iname "Are you lost?"

        v3 "N-no, I'm not lost."

        iname "Then what are you doing here?"

        v3 "...Checking my bearings."

        iname "So you're lost."

        v3 "That's different."

        iname "How is it different?"

        v3 "If a girl says it's different, it's different."

        iname "What kind of rule is that...?"
    
        v3 "So, would you show me around?"
        
        iname "Of course."
        
        v3 "Really?"
        
        iname "I was going for a walk anyway."
        
        v3 "Then I'll leave it to you."
        
        "She comes to stand beside me."
        "The breeze carries a faint fragrance from her hair."
        
        v3 "Let's go."
        
        iname "Yeah."
        
        "We walk side by side along the path beside the school."
    
    jump end_run_menu
    
label school_04:
    scene expression "images/bus_terminal_0.png" at fullscreen
    stop sound
    play music "audio/BGM/calm.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/human/footsteps.ogg"

    menu:
        "Visit the police station":
            call police_office from _call_police_office

        "Take a walk by the sea":
            jump beach_scene

        "Wait for the bus":
            if 0 == love5:
                "A girl wearing glasses is reading a book beside the bus stop."
                show Amelia2 at fit_screen

                iname "Excuse me, is this where I catch the bus to the library?"
                a5 "Yes. The next one is in five minutes. Do you like reading too?"
                iname "Sometimes. Is that book good?"
                a5 "It's great... It nearly made me miss my bus. I'm Amelia."
                iname "I'm [iname]. I'll let you know when the bus gets here."
                a5 "Thanks. Now I can finish this page without worrying."

                $ love5 = 1

            elif 1 == love5:
                show Amelia1 at fit_screen

                a5 "[iname], we meet again. Heading to the library today too?"
                iname "Yeah. I want to find that book you were reading last time."
                play sound "audio/SE/misc/ding.ogg"
                a5 "I've finished it. You can borrow mine."
                iname "Really? I'll take good care of it."
                a5 "Tell me your favorite part when you're done."
                iname "Sure. We can talk about it here next time."

                $ love5 = 2

            elif 2 == love5:
                $ r_num = renpy.random.randint(1, 3)

                if 1 == r_num:
                    show Amelia1 at fit_screen

                    iname "Those pink glasses really suit you."
                    a5 "You even noticed that?"
                    iname "Well, I was looking for you."
                    a5 "Then... I'll keep an eye out for you next time too."

                elif 2 == r_num:
                    show Amelia2 at fit_screen

                    a5 "In the mood for a mystery or some travel essays today?"
                    iname "I'll read whichever you recommend."
                    a5 "You trust me that much? I'd better choose carefully."
                    iname "Take your time. The bus isn't here yet."

                elif 3 == r_num:
                    show Amelia3 at fit_screen

                    iname "You look ready for a day out. Going somewhere?"
                    a5 "I thought I'd browse the bookstore. Are you free?"
                    iname "I am. Let's go together."
                    a5 "Great. I won't have to pick out books on my own this time."

    jump end_run_menu
    
label school_05:
    scene expression "images/hallway_0.png" at fullscreen
    stop sound
    play music "audio/BGM/school2.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/human/footsteps.ogg"
    menu:
        "Go to the classroom":
            call classroom from _call_classroom
        
        "Walk around here":
            if 0 == love9:
                "A girl is putting up a poster on the hallway noticeboard."
                show Arabella2 at fit_screen

                iname "Need a hand holding it up?"
                a9 "That would be great! Just hold down the left side."
                iname "Is it straight like this?"
                a9 "Perfect! I'm Arabella. Thank you."
                iname "I'm [iname]. The poster looks great."
                a9 "Hehe, I drew it myself."

                $ love9 = 1

            elif 1 == love9:
                show Arabella1 at fit_screen

                a9 "[iname]! People have already signed up after seeing our poster."
                iname "Looks like your artwork is a hit."
                play sound "audio/SE/effects/cheerful2.ogg"
                a9 "You helped too. Here's a little bookmark for you."
                iname "Did you draw this too? I'll treasure it."
                a9 "I'm glad you like it. I'll show you something else next time."

                $ love9 = 2

            elif 2 == love9:
                $ r_num = renpy.random.randint(1, 3)

                if 1 == r_num:
                    show Arabella1 at fit_screen

                    a9 "Would blue or green look better on the new poster?"
                    iname "Blue, like today's sky."
                    a9 "Okay, blue it is!"

                elif 2 == r_num:
                    show Arabella2 at fit_screen

                    a9 "My poster partner is here."
                    iname "Do we have another mission today?"
                    a9 "It's a day off. Just take a walk with me."

                elif 3 == r_num:
                    show Arabella3 at fit_screen

                    a9 "I want to draw the hallway. Would you model for me?"
                    iname "Sure, but don't make me look too silly."
                    a9 "Don't worry. I'll make you look your best."
            
    jump end_run_menu
    
label school_06:
    scene expression "images/school_interior_0.png" at fullscreen
    stop sound
    play music "audio/BGM/gentle2.ogg" fadeout 1.0 fadein 1.0
    
    menu:
        "Go to the girls' restroom":
            call girl_toilet from _call_girl_toilet
            
        "Stay here":
            if 0 == love10:
                "A girl by the window is gathering scattered notes."
                show Rosalie2 at fit_screen

                iname "Is this page yours too?"
                play sound "audio/SE/moods/oh_dear.ogg"
                r10 "Yes! Thank you. The wind blew them everywhere."
                iname "I'll hold down this side for you."
                r10 "Great. I'm Rosalie. And you?"
                iname "I'm [iname]. Nice to meet you."

                $ love10 = 1

            elif 1 == love10:
                show Rosalie1 at fit_screen

                r10 "[iname], I brought a folder today."
                iname "No more worrying about the wind, then."
                r10 "But I'd still like you to stay with me for a bit."
                iname "Sure. I could use a break too."
                r10 "Then come sit here with me."

                $ love10 = 2

            elif 2 == love10:
                $ r_num = renpy.random.randint(1, 3)

                if 1 == r_num:
                    show Rosalie1 at fit_screen

                    r10 "I saved you a seat again today."
                    iname "How did you know I'd come?"
                    r10 "I didn't. I was just hoping you would."

                elif 2 == r_num:
                    show Rosalie2 at fit_screen

                    r10 "My notes are finally organized!"
                    iname "Nice work. Want to get something to drink?"
                    r10 "Sure. Let's go together."

                elif 3 == r_num:
                    show Rosalie3 at fit_screen

                    iname "In a good mood today?"
                    r10 "Yeah. I finished everything I had to do, and then I ran into you."
                    iname "Then let's talk a little longer."
                    r10 "Sure. I'm in no hurry."
            
    jump end_run_menu
    
label school_07:
    scene expression "images/school_field_summer_0.png" at fullscreen
    stop sound
    play music "audio/BGM/summer.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/human/footsteps.ogg"

    if 0 == love2:

        iname "It's such a nice day... A walk around the field every now and then sounds pretty good."

        show Isabella2 at fit_screen
    
        i2 "Hey! Watch out!"
    
        iname "Huh?"
    
        i2 "The ball! It's rolling your way!"
    
        iname "Oh... This one?"
    
        i2 "Yes, yes! Could you kick it back?"
    
        iname "Here it comes."
    
        i2 "Go for it!"
    
        iname "Hey!"
    
        play sound "audio/SE/misc/thud.ogg"
        i2 "Wow! Nice! Right on target!"
    
        iname "I just kicked the ball back. Isn't that a bit much?"
    
        i2 "Haha, you've got to go all out when you compliment someone!"
        
        $ love2 = 1
    
    elif 1 == love2:
    
        show Isabella1 at fit_screen
    
        iname "You really are full of energy."
    
        i2 "With weather this nice, wouldn't it be a waste not to be?"
    
        iname "Fair enough."
    
        i2 "Is this your first time here? I don't think I've seen you before."
    
        iname "No, I come sometimes. I just don't usually stay on the field for long."
    
        i2 "Oh, that explains why I don't remember you."
    
        iname "Do you come every day?"
    
        i2 "Pretty much! I run, enjoy the sunshine, and sometimes play ball with friends."
    
        iname "No wonder you're so lively."
    
        i2 "Oh? Was that a compliment?"
    
        iname "I guess so."
    
        i2 "What do you mean, you guess so?"
    
        iname "Okay, yes. It was a compliment."
    
        i2 "Hehe, then I'll take it."
    
        iname "You're easy to please."
    
        i2 "Being happy doesn't cost anything. Might as well enjoy it as much as you can."
    
        iname "...That actually makes a lot of sense."
    
        i2 "Right?"
    
        i2 "Besides, you were standing here all alone looking like you had the weight of the world on your shoulders."
    
        iname "Was it that obvious?"
    
        i2 "Extremely."
    
        iname "I was just thinking about a few things."
    
        i2 "Then stop thinking for a bit."
        
        $ love2 = 2
    
    elif 2 == love2:
        
        $ r_num = renpy.random.randint(1, 3)
        
        if 1 == r_num:
            show Isabella1 at fullscreen
        elif 2 == r_num:
            show Isabella2 at fullscreen
        elif 3 == r_num:
            show Isabella3 at fit_screen
        
        iname "Huh?"
    
        i2 "Some things won't make sense even if you sit in your room thinking them over a hundred times."
    
        i2 "Why not run a lap first? You can think about them with a clearer head afterward."
    
        iname "Are you asking me to go running?"
    
        i2 "You got it!"
    
        iname "But I wasn't planning to exercise at all today."
    
        i2 "A little spontaneity makes life interesting."
    
        iname "This kind of spontaneity sounds exhausting."
    
        i2 "Don't worry. I'll go slowly."
    
        iname "……"
    
        i2 "What? Afraid of losing to a girl?"
    
        iname "You're being pretty obvious about trying to bait me."
    
        i2 "So, is it working?"
    
        iname "...Just one lap."
    
        i2 "Deal!"
    
        i2 "Start here, run to that goal up ahead, then circle back!"
    
        iname "Wait, didn't you say we'd go slowly?"
    
        i2 "Ready..."
    
        iname "Hey, I'm not ready yet!"
    
        play sound "audio/SE/human/footsteps.ogg"
        i2 "Three, two, one... Go!"
    
        iname "Hey, wait!"
    
        i2 "Hahaha! Come on, come on!"
    
        iname "This girl..."
    
        iname "Still..."
    
        iname "She really does make it hard to stay gloomy."
    
        i2 "What are you muttering back there? Hurry up or I'm going to win!"
    
        iname "Who says I'm going to lose?"
    
        i2 "Then catch me if you can!"

    jump end_run_menu

label school_09:
    scene expression "images/courtyard_autumn_1.png" at fullscreen
    stop sound
    play music "audio/BGM/autumn.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/human/footsteps.ogg"

    if 0 == love7:
        "Beside a courtyard bench, a girl reaches out to catch a falling leaf."
        show Gabriella3 at fit_screen

        iname "Collecting leaves?"
        g7 "Yeah. I want to pick a few pretty ones to make bookmarks."
        iname "How about this one? Its color is nice and even."
        g7 "Perfect! Thank you. I'm Gabriella."
        iname "I'm [iname]. I never thought of using fallen leaves like that."
        g7 "I'll show you when they're ready."

        $ love7 = 1

    elif 1 == love7:
        show Gabriella2 at fit_screen

        play sound "audio/SE/effects/cheerful2.ogg"
        g7 "[iname], the bookmarks are finished. This one's for you."
        iname "It's the leaf I found! Is that your club outfit today?"
        g7 "Yes. I just finished practicing for our tea party, then came here to wait for you."
        iname "Thank you. I'll treasure it."
        g7 "I'm glad you like it. I was worried it was too simple."
        iname "Making it yourself is what makes it special."

        $ love7 = 2

    elif 2 == love7:
        $ r_num = renpy.random.randint(1, 3)

        if 1 == r_num:
            show Gabriella1 at fit_screen

            iname "Wearing the green tea party outfit today?"
            g7 "Yes, and I brought cookies I baked. Want one?"
            iname "They smell amazing! Sit down and have some with me."
            g7 "Sure. I finally get to enjoy my tea at my own pace."

        elif 2 == r_num:
            show Gabriella2 at fit_screen

            g7 "Welcome. What would you like to drink today?"
            iname "A cup of black tea, and a friend to chat with."
            g7 "That second one isn't on the menu."
            iname "Then I'll ask you again when you're done practicing."
            g7 "No need to wait. I'm free now."

        elif 3 == r_num:
            show Gabriella3 at fit_screen

            g7 "No leaf hunting today. Take a walk around the courtyard with me."
            iname "Sure. It's rare to see you empty-handed."
            g7 "Sometimes I just want to enjoy the view without rushing to do anything."
            iname "Then let's take our time."

    jump end_run_menu

label school_10:
    scene expression "images/swimming_pool_0.png" at fullscreen
    stop sound
    play music "audio/BGM/spring.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/nature/water_drop1.ogg"

    if 0 == love4:
        "Sunlight glints off the pool as a girl rests beside the water."
        show Olivia3 at fit_screen

        o4 "Here for a swim?"
        iname "Just looking around. Finished practicing?"
        o4 "Yep! I'm Olivia. I come here a lot."
        iname "I'm [iname]. Can I come see you next time?"
        o4 "Of course. Breaks are more fun with someone to talk to."
        iname "It's a deal."

        $ love4 = 1

    elif 1 == love4:
        show Olivia2 at fit_screen

        o4 "[iname], you really came!"
        iname "I said I'd come see you. Not swimming today?"
        o4 "It's my day off. I'm just enjoying the breeze by the pool."
        iname "Want me to sit with you for a while?"
        o4 "Sure. I saved this seat for you."
        "She moves over and smiles, patting the bench beside her."

        $ love4 = 2

    elif 2 == love4:
        $ r_num = renpy.random.randint(1, 3)

        if 1 == r_num:
            show Olivia1 at fit_screen

            iname "Is an angel taking a stroll by the pool today?"
            o4 "It's a costume for an event! I just finished taking photos and stopped by to see you."
            iname "It suits you. Want another photo here?"
            play sound "audio/SE/misc/click.ogg"
            o4 "Sure. Get the light on the water in the shot too."

        elif 2 == r_num:
            show Olivia2 at fit_screen

            o4 "Here to enjoy the breeze with me again?"
            iname "Yeah. Is my usual seat still free?"
            o4 "I've been saving it for you."
            iname "Then I'd better visit more often."

        elif 3 == r_num:
            show Olivia3 at fit_screen

            o4 "Perfect timing. Could you time me?"
            iname "Of course. Trying to beat your record?"
            o4 "Yeah! With you cheering me on, I feel like I can go even faster."
            iname "Leave it to me. Start whenever you're ready!"

    jump end_run_menu

label school_11:
    scene expression "images/school_gate_winter_0.png" at fullscreen
    stop sound
    play music "audio/BGM/winter.ogg" fadeout 1.0 fadein 1.0
    play sound "audio/SE/human/footsteps.ogg"

    if 0 == love6:
        "As I leave the school gate, a flyer blows toward my feet."
        show Charlotte3 at fit_screen

        c6 "Ah, that's mine!"
        iname "Here you go. Is it for a club event?"
        c6 "Yes, thank you! I'm Charlotte. I'm helping spread the word."
        iname "I'm [iname]. What can we do at the event?"
        c6 "There'll be performances, tea, and snacks. Come along and I'll show you around!"
        iname "Sounds good. I'll keep it in mind."

        $ love6 = 1

    elif 1 == love6:
        show Charlotte1 at fit_screen

        iname "Charlotte, wearing a qipao today?"
        c6 "I just tried on my outfit for the event. What do you think of this blue one?"
        iname "It really suits you. You look full of life."
        c6 "That's a relief. I was a little nervous about it."
        iname "Just let me know if you need help next time."
        c6 "It's a promise! I'll feel better with you there."

        $ love6 = 2

    elif 2 == love6:
        $ r_num = renpy.random.randint(1, 3)

        if 1 == r_num:
            show Charlotte1 at fit_screen

            c6 "Could you take a photo of me? I'd like the school gate in it too."
            iname "Sure. The light's better over here."
            c6 "Make sure you get my blue hair ribbon in the shot too."
            play sound "audio/SE/misc/click.ogg"
            iname "I've got it. Smile!"

        elif 2 == r_num:
            show Charlotte2 at fit_screen

            iname "A red qipao today. It really stands out."
            c6 "That way, you'll spot me as soon as you leave the gate."
            iname "So you were waiting for me?"
            c6 "Yeah. I wanted to ask you to get some hot tea with me."

        elif 3 == r_num:
            show Charlotte3 at fit_screen

            c6 "[iname], I'm done for the day. Want to walk together for a bit?"
            iname "Sure. No flyers to hand out today?"
            c6 "Nope. Today I just want a nice, relaxed chat."
            iname "Then let's take our time. I'm listening."

    jump end_run_menu


    return
