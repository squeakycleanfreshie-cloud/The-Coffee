# vn character definitions
define p = Character("[name]")
define n = Character("Nick")
define j = Character("Jake")
define l = Character("Lara")
define s = Character("Sienna")
define la = Character("Laila")
define m = Character("Maverick")
define a = Character("Ashley")
define b = Character("Bear")
define c = Character("Clancy")
define d = Character("Derick")
define e = Character("Edna")
define f = Character("Freya")
define g = Character("Garland")
define ast = Character("Astrid")
define ati = Character("Atticus")
define so = Character("Sol")
define w = Character("[worker]")

# scenes
image cafe_outside_bg = "images/Cafe_Street.jpg"
image cafe_bg = "images/Cafe_Interior.jpg"
image cafe_afternoon = "images/Cafe_Interior_Evening.jpg"
image cafe_night = "images/Cafe_Interior_Night.jpg"

# player sprites
image player_angry = "images/sk_bc_angry.png"
image player_blush_smile = "images/sk_bc_blushsmile.png"
image player_confused = "images/sk_bc_confusedsmile.png"
image player_laugh = "images/sk_bc_happylaugh.png"
image player_happy = "images/sk_bc_happysmile.png"
image player_sad = "images/sk_bc_sad.png"
image player_worried = "images/sk_bc_worried.png"

# boy n1 sprites
image boy_n1_angry = "images/aravind_modnhoodieblond_angry.png"
image boy_n1_happy = "images/aravind_modnhoodieblond_happysmile.png"
image boy_n1_sad = "images/aravind_modnhoodieblond_sad.png"

# boy n2 sprites
image boy_n2_angry = "images/aravind_modnhoodiecocoa_angry.png"
image boy_n2_happy = "images/aravind_modnhoodiecocoa_happysmile.png"
image boy_n2_sad = "images/aravind_modnhoodiecocoa_sad.png"

# boy n3 sprites
image boy_n3_angry = "images/aravind_modnhoodietan_angry.png"
image boy_n3_happy = "images/aravind_modnhoodietan_happysmile.png"
image boy_n3_sad = "images/aravind_modnhoodietan_sad.png"

# boy n4 sprites
image boy_n4_angry = "images/modnh_bgd_angry.png"
image boy_n4_happy = "images/modnh_bgd_happysmile.png"
image boy_n4_sad = "images/modnh_bgd_sad.png"

# Old man Sprites
image old_man_happy_laugh = "images/mmk_mdnylw_happylaugh.png"
image old_man_angry = "images/mmk_mdnylw_angry.png"
image old_man_embarrassed = "images/mmk_mdnylw_embarrassed.png"
image old_man_happy_smile = "images/mmk_mdnylw_happysmile.png"

# girl sprites
image girl_n1_angry = "images/lilia_modnbag_angry.png"
image girl_n1_happy = "images/lilia_modnbag_happysmile.png"
image girl_n1_sad = "images/lilia_modnbag_sad.png"

# drinks
image b_matcha = "images/ban_matcha.png"
image iced_tea = "images/iced tea.png"
image cin_latte = "images/cin_latte.png"

# typewriter animation
define config.default_textshader = "typewriter"
default preferences.text_cps = 40

# charcater transform
transform bigger:
    zoom 1.3

# drink shake animation
transform shake:
    xalign 0.5
    yalign 0.88
    zoom 0.6
    subpixel True
    block:
        ease 0.1 yoffset -20 rotate -6
        ease 0.1 yoffset 20 rotate 6
        repeat 4
    ease 0.15 yoffset 0 rotate 0

# variables
default sunset_picnic = False


# game start
label start:
    scene cafe_outside_bg
    $ renpy.notify("You have started the game!")
    show player_happy at center, bigger
    "After months of preperation, your cafe is finally ready to open."
    "You have built this place from scratch"
    scene cafe_bg with fade
    show player_happy at center, bigger
    "Painted all the walls, designed all of the interior, and created all the drinks."
    "You write your name on a name tag"
    $ name = renpy.input("What is your name?")
    "[name]. What a good sounding name."
    "You then clean up the cafe, making sure everything is in its place. Their are five minutes until opening."
    "You quickly realise you have made a big mistake."
    "You haven't chosen the special yet!"
    "What drink do you put on the specials"
    menu:
        "Cinnamon Bun Cold Foam Iced Latte":
            $ drink = "Cinnamon Bun Cold Foam Iced Latte"
            show cin_latte at shake
            "Delicous. You write it down on the blackboard."
            hide cin_latte

        "Banana Pudding Iced Matcha":
            $ drink = "Banana Pudding Iced Matcha"
            show b_matcha at shake
            "Delicous. You write it down on the blackboard."
            hide b_matcha

        "Mango & Coconut Cloud Iced Tea":
            $ drink = "Mango & Coconut Cloud Iced Tea"
            show iced_tea at shake
            "Delicous. You write it down on the blackboard."
            hide iced_tea

    "Everything in the store is ready to open"
    "You are so exited to see all your hardwork pay off."
    "And you can't wait for people to try your delicoius drinks"
    "You open the door, and flip the open sign"
    $ renpy.notify("The store is open!")
    "And then you wait for your first customer."
    $ renpy.pause(2.5, hard=True)
    "An old man walks through the door."
    show old_man_happy_smile at left, bigger
    n "Could I please have a double espresso?"
    p "take away, or have here?"
    n "have here."
    p "At your service!"
    n "is this place new? I havn't noticed it before."
    p "yes! Your my first customer!"
    n "that is nice."
    n "how much will it be?"
    p "All customers today get free drinks. So yours is on the house!"
    hide old_man_happy_smile
    show old_man_happy_laugh at left, bigger
    n "that is very nice of you."
    n "I will be coming here in the future if the coffee is nice!"
    "you walk over to the coffee machine, and make his espresso with extra care."
    # TODO: add coffee making game here if you have time, maybe like a QTE click style?
    "you put his coffee on a plate with a small biscut, and walk over to his table to serve it to him."
    p "here you go!"
    n "thankyou so much!"
    "You walk away, and wait for him to finish his espresso while he reads the morning newspaper he brought."
    n "that espresso was the best espresso in town. Thankyou so much!"
    p "Thankyou! Have a good day!"
    n "No thank you, what is your name again?"
    p "[name]."
    n "well thank you, [name]"
    "he walks out the door, and you wait for your next customer."
    hide old_man_happy_laugh
    show boy_n2_happy at left, bigger
    j "hello!"
    p "Hey!"
    j "Could I please get.."
    $ preferences.text_cps = 10
    j "aaaaaaaa [drink], please?"
    $ preferences.text_cps = 40
    p "the weekly special! A good choice."
    j "How much will it be?"
    p "on the house, your my second customer!"
    j "Wow! Thanks."
    p "No worries."
    j "What inpired you to start your own cafe?"
    menu:
        "I always loved making my own drinks":
            p "I always loved making my own drinks"
            j "Thats cool. How did you first get into it?"
            p "I got gifted a matcha set for my birthday, and that got me to fall in love with matcha"
            p "From then, I learned how to use a coffee machine, and my love for cafe drinks grew stronger and stronger."
            j "You have just made me really exited for my drink!"
            p "Let me make it."
            "You brew the drink with care, taking lots of effort to make sure it tastes good."
            p "here you go."
            j "Thankyou."
            "They drink their [drink] in peace, and they look like they enjoy it."
            j "Thankyou so much. I always need some time to myself, and I feel like a cafe is the perfect place to get it."
            p "No worries."
        "I have always wanted to start my own buisness":
            p "I have always wanted to start my own buisness"
            j "Wow, well you did a really good job desigining this cafe"
            j "It looks really pretty"
            p "Thankyou"
            p "Let me get you your drink!"
            "You brew the drink with care, taking lots of effort to make sure it tastes good."
            p "here you go."
            j "Thankyou."
            "They drink their [drink] in peace, and they look like they enjoy it."
            j "Thankyou so much. I always need some time to myself, and I feel like a cafe is the perfect place to get it."
            p "No worries."
        "My sister always wanted a cafe, so I did it for her":
            p "My sister always wanted a cafe, so I did it for her"
            j "Well I bet she will love this whenever she visits if she hasn't already"
            hide player_happy
            show player_worried at center, bigger
            "A sour taste fills your mouth."
            p "Yeah."
            j "is something wrong?"
            p "no, your fine. Let me get you your drink."
            hide player_worried
            show plauer_happy
            "You brew the drink with care, taking lots of effort to make sure it tastes good."
            p "here you go."
            j "Thankyou."
            "They drink their [drink] in peace, and they look like they enjoy it."
            j "Thankyou so much. I always need some time to myself, and I feel like a cafe is the perfect place to get it."
            p "No worries."
    hide boy_n2_happy
    hide player_worried
    scene cafe_afternoon
    show player_happy at center, bigger
    "The rest of the day passes fast, talking to customers, giving out drinks and pouring coffee."
    "You know you will enjoy the peace, and cozyness of your new life"
    "For the first time in your life, you feel a weight lifted off your sholders"
    "A weight of pressure, grive and sadness."
    "And you can't wait to enjoy it."
    "You spend the rest of the evening cleaning everything up, and making sure everything is in its place. You count ingredient stock, and caculate the budget"
    "Customers: 50."
    "Profits: -$345"
    "Drinks Poured: 55"
    "Most Popular Item: [drink]"
    "Happiness: High"
    p "I guess I gotta start charging if I want to keep this place alive"
    scene cafe_night 
    show player_happy at center, bigger
    "You walk home, and hop straght into bed, tired from the big day you had today."
    # end of day ayyy
    scene cafe_bg with fade
    # start of next day ayyy!
    $ renpy.notify("Day 2")
    show player_happy at center, bigger
    "A new day, a new morning, new opportunities"
    "You wake up feeling refreshed, and ready to try your best."
    "You walk to your cafe, and set everything up."
    "Now that you are charging for drinks, how much should a drink be?"
    $ price_str = ""
    while price_str.strip() == "":
        $ price_str = renpy.input("How much should an average drink be? $", allow="0123456789.", length=5)
    $ drink_price = float(price_str)
    if drink_price < 5:
        p "A bit cheap, don't you think?"
    elif drink_price <= 14:
        p "I think that is the perfect price."
    else:
        p "A bit expensive, don't you think?"
    "You put up the price list, and put it up."
    "Then you open the cafe. You hope you get lots of customers!"
    $ renpy.notify("The store is open!")
    show girl_n1_happy at left
    # TODO: change to girl n2
    show girl_n1_sad at right
    "A group of teen girls walk up, videoing the cafe and taking pictures."
    menu:
        "Ask them if they need help":
            p "Do you need any help?"
            hide girl_n1_happy
            show girl_n1_angry at left
            l "We are fine, thankyou"
            "She says this with a rude tone"
        "Wait for them to come to you":
            "You wait for the girls to come to you when they finish reccording the cafe."
    "The girls finish reccording, and walk over to the counter to order"
    l "what is {i}your{/i} favourite drink?"
    p "Uhh. That would be:"
    menu:
        "[drink]":
            p "Probably the [drink]"
            l "Sounds ok i mean."
            l "I guess we will get four"
        "The coffee":
            p "Probably a nice simple coffee"
            l "Ew. Coffee is gross. We will just get four matchas please"
        "The Iced Matcha":
            p "A simple iced matcha, maybe with like some sort of fruit flavour"
            p "Like mango or strawberry."
            l "Sure, we will each get one."
            p "One of what, sorry?"
            l "The mango matcha, duh."
            p "Oh, I'm so sorry, let me get that sorted"
            jump teen_girl_encounter

        "The specialty drinks":
            l "What does that even mean?"
            p "Like we have a ceremonial grade matcha"
            p "And like some iced teas"
            p "and some teas"
            p "but whatever you get I promise it will be good."
            l "Oh."
            l "Okay, we will get one of each of your best four drinks please."
            p "Sounds good! Any bakery goods, from our partner, butternut bakery."
            l "ew. no thanks."
            jump teen_girl_encounter

label teen_girl_encounter:
    "You put 4 drinks into the till, and they demand you to split the bill between them."
    "Even though they are rude, you still give them nice customer service."
    "Once they finish paying, you rush to make their drinks."
    "You hand their drinks to them, and they look unimpressed"
    "As soon as they take a sip, their mood goes from annoyed, to happy."
    "They whisper in their group"
    l "Theese drinks are not that bad"
    s "Yeah, they are actually really good."
    "They keep chatting, enjoying their drinks"
    "this is the real reason you started a cafe."
    "to make people happy and bring people together."
    "The girls finsh their drinks, and walk over to you to give back their glasses"
    l "sorry for being a bit rude."
    l "the drinks were really good."
    hide player_happy 
    show player_blush_smile at center
    l "and we will post about it on out flip-flop."
    l "and hopefully this place is full!"
    p "thanks!"
    "they walk out the store happier and nicer than they came in."
    scene cafe_afternoon
    show player_happy at center
    "You wait for more customers to come, but the rest of the day is quiet."
    "An occaisional customer walks in the doors here and there, and you make them there drinks"
    "One customer comes in and orders one coffee, and then works for four hours in the cafe."
    menu:
        "Ask them to buy something if they want to keep working":
            p "Hello, I was wondering weather you could buy something to keep working"
            la "Oh, sure! I'm sorry, I got so locked in on work, I forgot how much time passed."
            la "Do you know how long it has been?"
            p "Four hours."
            la "I am so sorry. I thought it had only been 30 mins!"
            la "Can I buy a toastie and an iced tea, and a flat white?"
            p "Sure! Thankyou so much for being kind"
            p "other customers would have been a bit more rude about it!"
            "You make their order, giving it lots of care."
            # maybe add cafe game here?
            p "Here is your order!"
            la "Thanks!"
            "She keeps working, for another hour until the cafe closes."
        "Ask them to leave":
            p "Exuse me, you have been here for four hours, working, on only one drink"
            p "Could you please leave."
            la "I'm so sorry! Can I order some drinks now?"
            p "It is too late. Please come back tommowrow"
            # mood angry
            la "I won't be. Your service is so rude!"
            "They pack up and walk out of the resturant, unimpressed"
        "Leave them alone":
            "You let them keep working, and eventually they call you over."
            la "I just realised I have been here for 4 hours! The time went so quick"
            la "Can I leave you a tip to make up for it?"
            p "Sure!"
            la "They put a $50 note inside the tip jar."
            p "Thankyou so much!"
            la "No worries. I will be coming here in the future"
            p "Let me get you a drink, on the house."
            la "Can I just get a cappuchino?"
            p "Coming right up!"
            "You make her the drink, and give it to her."
            "She keeps working, for another hour until the cafe closes."
    scene cafe_night
    show player_happy at center
    "Second day on the cafe, you pack everything up, and count profits"
    if drink_price < 5:
        "Customers: 70."
        "Drinks Poured: 85"
        "Profits: $200"
        "Most Popular Item: Iced Matcha"
        "Happiness: High"
        p "Really Busy. Maybe I might have to hire some staff?"
    elif drink_price <= 14:
        "Customers: 45."
        "Drinks Poured: 52"
        "Profits: $400"
        "Most Popular Item: Iced Matcha"
        "Happiness: High"
        p "A good day at the cafe!"
    else:
        "Customers: 15."
        "Drinks Poured: 18"
        "Profits: $95"
        "Most Popular Item: Espresso"
        "Happiness: Medium"
        p "Quiet day. Maybe I priced it too high."
    "You finish closing up the store, and go home."
    scene cafe_bg
    "You wake up, feeling good about the day ahead."
    "You go to the store, only to find a massive queue, down the street of people."
    "You go unlock the store, and ask the person at the front some questions."
    p "Why are so many people?"
    m "This place went viral on flip flop! The drinks look so good!"
    p "Thanks! How long have you been waiting here?"
    m "Since 3AM! We really want to try your drinks."
    "You quickly setup the cafe, so the people outside don't have to wait any longer."
    m "Could I please get an [drink]?"
    p "Coming right up!"
    "The croud is too much to handle. you can't take all the orders and make all the drinks at the same time"
    menu:
        "Call up one of your freinds":
            "You call off maverick, your unemployed freind."
            "He is always available"
            p "Hey maverick, can you help me with my cafe? It is really busy"
            m "I don't know?"
            p "I'll pay you."
            m "I'm in!"
            m "I'm 10 minutes away, driving now."
            "You keep taking orders, and wait for him to arrive."
            "He arrives after 11 minutes"
            m "I'm here!"
            p "Thank god your here!"
            p "Can you just take orders, you know how to use the machine right?"
            m "On it, [name]!"
            "he takes the orders, and you make them"
            "The cafe gets really busy, and you are barley keeping on top of the orders."
            "But you just float by, making drinks, toasties and heating up the cookies."
            "In the afternoon Maverick has to go, and you give him his pay."
            jump cafe_close_day_3
        "Try to manage everything by yourself":
            "You try to get everybody to calm down. You take 10 orders, and then make thoose 10 orders."
            "People get angry."
            a "Why is this so slow?"
            b "I want my matcha!"
            p "I'm sorry guys! Its just me. I will try get your orders as soon as possible."
            "You keep making drinks, and the avarage wait for customers is 30mins"
            "But you still keep up the drink quality, and everyone really enjoys their drinks"
            "Your happy that you got everything done."
            jump cafe_close_day_3

        "Close the store":
            "You close the store and go home. Everyone in the queue is angry."
            p "I am sorry! I can't manage this on my own. Please come back another day."
            "You walk home and sleep, sad with the decision you made."
            "Customers: 0."
            "Drinks Poured: 0"
            "Profits: $0"
            "Most Popular Item: Air"
            "Happiness: Very Low"
            jump end_of_day_3

label cafe_close_day_3:
        scene cafe_afternoon
        "The customers slowly die away, until the line dissapears"
        "the day went really well. You clean up the cafe and calculate profits."
        "Customers: 500"
        "Drinks Poured: 672"
        "Profits: $2000"
        "Most Popular Item: [drink]"
        "Happiness: Extreemly High"
        "The day was very sucessful, and your happy with your achivments."
        scene cafe_night
        "You close up the cafe, and pack up for the night."
        jump end_of_day_3


label end_of_day_3
    scene cafe_outside_bg with fade
    "You wake up, exausted."
    "You didn't get a very good sleep."
    "You check the clock."
    "It is 5AM. Too early to get up. Too late to go back to sleep"
    "You just lie in bed, staring at the celing"
    $ renpy.pause(4, hard=True)
    "Time passes eventually. You make yourself some breakfast."
    menu:
        "Pancakes":
            "You get some of your premade batter out of the fridge"
            "You cook the pancackes, and add some yoghurt and fruit, and devour them"
            "Delicous!"
        "Porridge":
            "You get oats and milk, and boil them on a pan"
            "You cook it perfectly to your liking, and devour it"
            "Yum!"
        "Avocado Toast":
            "You mash some avocadoes with salt and pepper"
            "You smear it on some sourdough, and eat it."
            "Delicous."
    "You check your phone."
    "Todays the day."
    "Your whole family is visiting the cafe."
    "You have to make them as happy as possible"
    "They have always been so hard on you."
    "You rush over to the cafe. Another line is outside, waiting for their drinks."
    "You really need to hire some permanent staff. The cafe opens in 30 mins."
    "You open your phone to print out a staff needed poster. You will interveiw anyone who signs up after work."
    "You put it up on the front door, and get the rest of the cafe open."
    "You think you will get your sister to help you with the cafe today, just until you get some staff"
    "Your family arrives, but look really suprised when they see the quque."
    "They walk to the back of the queue, but you text them"
    p "Come on in guys!"
    ast "Sure!"
    "They come to the front of the queue again"
    ast "Hey [name]!"
    ati "Hey Son!"
    so "Hey Darling"
    p "Hi!"
    ast "I haven't seen you in a while!"
    p "Yeah guys, come on in, i've missed you!"
    p "Also Astrid, when I open the cafe can you help me take orders?"
    ast "What do I do exactly?"
    p "Just tap what people tell you they want."
    p "It is just like ordering at macyonalds."
    p "Your used to that."
    ast "On it!"
    "You have a little chat with your family, catching up with them"
    "Eventually it is time to open the cafe. There is about 30 people in the line today."
    "More and more people grow the line, so it sorta just stays the same length constantly."
    "You open the door, and your sister starts taking orders. You make sure to also sort out some drinks for the family."
    "The day is going really good. You talk to your sister while making drinks, and it is really enjoyable"
    "After an hour, your family finsihed their drinks, and tells you they have to go."
    so "Bye honey"
    ati "Your cafe was incredible"
    ati "We are really proud of you. You have made something incredible."
    so "Also honey, its freyas 1 year anniversery tommorow"
    so "We are all going to go to a drink at sunset on the beach."
    so "I know it is a really hard time for you, so you don't have to come if it is going to make you too sad."
    menu:
        "Go":
            $ sunset_picnic = True
            p "I am strong. I can do this"
            so "I'm happy for you [name]"
            so "I'm happy that you are moving on"
            so "and growing."
            so "See you tommorow darling."
            p "Bye"

        "Don't Go":
            $ sunset_picnic = False
            p "I'm sorry mum, I don't think I can go."
            so "I understand, [name]"
            "Your eyes water up, and you feel sad."
            so "I am sorry for upsetting you darling."
            so "But I'm so proud of you."
            p "It was all she wanted."
            so "what?"
            p "She wanted a cafe."
            p "She wanted to open a cafe."
            p "I did it for her."
            so "Wow. Darling."
            so "That is inspiring."

    "The conversation ends from there, and your family says their final goodbyes and leaves."
    "Your sister stays to help with the overwhelming ammount of people"
    ast "Lets lock in"
    "She takes the orders, and you make all the drinks."
    "You look over and she is dealing with some rude customers."
    f "I asked for 3 matchas, and I got 2!"
    ast "Could you please just give me your reciept?"
    f "I never got one!"
    ast "That can't be true. I gave one to everyone."
    f "Well you didn't give one to me."
    menu:
        "Give her the matcha, even though shes wrong":
            "You tap astrid on the back"
            p "Just give her the drink astrid."
            ast "But she obviously didn't pay for it."
            p "We don't have time to argue."
            ast "Ugh."
            ast "Don't worry Ma'am, I will give you another drink to make up for this"
            f "Thanks."
            "She says this rolling her eyes."
            "You make her matcha and give it to her"
            "She snatches it and humfhs away"
            ast "I hate rude customers."
            p "Same."
            ast "Especially when they are rude, after we help them"
            p "Yeah"

        "Don't give her anything":
            "You jump in to help astrid"
            p "I'm sorry ma'am, If you lost your receipt, we can't get your drink."
            "She walks away, knowing she was in the wrong."
            ast "Thanks."
            p "No worries."

    scene cafe_afternoon
    "You keep taking orders, making drinks, and the rest of the day "
    "The day slowly ends, and the queue dies down."
    "The time reaches 5:00, and you close the store."
    "Astrid leaves, and you check your phone."
    "30 emails!"
    "All enquiring about the job."
    "You were expecting to get like 3 applications!"
    "How do you go through them?"
    menu:
        "Optimal Stopping Point":
            "You go through 61% of the applications. From then, you choose the best few applications after that, and any that were good before."
            "You then email back them for an interveiw!"
            $ interveiw = "osp"
        "Go through all of them":
            "You go through every single application, one at a time"
            "You get a shortlist of people, -3 people. You email them back for an interveiw, tommorow morning at 5AM"
            $ interveiw = "All"
        "Use AI":
            "You import all of the resumes into AI"
            "It comes back with a list of entrys that you email back for an interveiw, tommorow morning at 5"
            $ interveiw = "AI"
    scene cafe_night
    "You close the cafe, and make sure everything is cleaned up."
    "Customers: 600"
    "Drinks Poured: 849"
    "Profits: $2500"
    "Most Popular Item: Sticky Toffee Matcha"
    "Happiness: Medium"
    "You walk home, overwhelmed, but not sad."
    "When you arrive, You want to make yourself some pasta."
    menu:
        "Tomato":
            $ pasta = "Tomato"
        "Alfredo":
            $ pasta = "Alfredo"
        "Carbonara":
            $ pasta = "Carbonara"
        "Bolongaise":
            $ pasta = "Bolognase"
        "Brown butter and Sage":
            $ pasta = "Brown Butter and Sage"
        "Instant Noodles":
            $ pasta = "Instant Noodles"
label pasta:
    "You cook up the [pasta], smelling the amazing aromas coming off your dish."
    "It tastes incredible."
    "You finish the pasta, and go to bed."
    scene cafe_bg with fade
    "You wake up, late for the cafe interveiws!"
    "You rush over to the cafe, holding you question notes."
    "You arrive 10mins before the meeting is due to start. Only 2 people sit outside the cafe."
    "You setup two chairs and a table, and get your notes ready."

    python:
        if interveiw == "AI":
            intro_line = "The AI's shortlist said both were 'strong matches'. You never saw the other 28 resumes."
            d_matcha, d_coffee, d_choc = 4, 9, 7
            e_matcha, e_coffee, e_choc = 9, 8, 9
            d_extra = "The AI said he was high potential hire. His matcha is bad thoug"
            e_extra = "The AI said her experience was good"
            pick_d = "The AI ranked Edna higher but you didn't listen"
            pick_e = "The AI ranked Edna higher"
        elif interveiw == "All":
            intro_line = "You read all 30 applications by hand. It took hours, but you chose these two yourself."
            d_matcha, d_coffee, d_choc = 5, 9, 8
            e_matcha, e_coffee, e_choc = 9, 8, 9
            d_extra = "You remember his application. It was the only one that made you smile."
            e_extra = "Her application was neat and detailed"
            pick_d = "You trusted your gut over the paperwork."
            pick_e = "After all that reading, the safe choice felt right."
        elif interveiw == "osp":
            intro_line = "You skipped the first 61 percent as a benchmark, then took the first one that beat it."
            d_matcha, d_coffee, d_choc = 4, 9, 7
            e_matcha, e_coffee, e_choc = 9, 8, 9
            d_extra = "You write his scores down. This is your benchmark now."
            e_extra = "She beat your benchmark in two of three drinks."
            pick_d = "Edna beat the benchmark, but you hired Derick anyway."
            pick_e = "Edna beat the benchmark. The rule says hire her."
        else:
            intro_line = None

    if intro_line is None:
        "There has been a bug. This is the devs fault, not yours"
        return

    "[intro_line]"
    "You invite the first person in."
    p "Hello."
    d "Hi."
    p "Can I ask you your name, and a little bit about you?"
    d "Hello, My name is derick. I'm 22 years old, and I like making drinks from my home. Although I have never worked in a cafe before, I know how to make a decent coffee."
    p "Amazing!"
    p "Now, where do you see yourself in a year?"
    d "I want to get better at making drinks, and challenge myself to experiment with new flavours."
    p "Amazing."
    p "Now we are going to move onto the practical part of the interveiw."
    "You shift them over to the coffee making station, and tell them an order to make."
    p "Please make an iced matcha, a flat white and a hot chocolate."
    d "Coming right up."
    "They make the drinks."
    "You take a sip of each one."
    "Matcha: [d_matcha]/10"
    "Coffee: [d_coffee]/10"
    "Chocolate: [d_choc]/10"
    "[d_extra]"
    p "Do you like making more traditional coffee drinks?"
    d "Yeah. I'm not really a fan of matcha or anything."
    p "At out cafe, we like making specialty drinks. "
    p "For example, this weeks special is [drink]"
    p "Do you think you will be able to make that?"
    d "Yes. I am willing to try my hardest and learn."
    p "Okay amazing. Thats all i need currently. How early can you start?"
    d "Today."
    p "Even more amazing!"
    p "Okay I'm going to give an interveiw to the other person, and I will call you on the result after."
    d "Amazing!"
    "They walk outside and you call the other person in."
    e "Hey!"
    p "Hello, Edna right?"
    e "Yes thats me."
    p "before we start could you please give a little info about you?"
    e "Okay sure! My name is edna, I have worked in cafes for years, and when I cane to your cafe, it felt different"
    e "it was just so cozy! And your menu is incredible."
    p "Thanks"
    p "next, I want to know how you handle rush hours?"
    e "Yeah, so I just stay strong, make sure everybody is happy, and work as a team."
    p "Now we are going to move onto the practical part of the interveiw."
    "You shift them over to the coffee making station, and tell them an order to make."
    p "Please make an iced matcha, a flat white and a hot chocolate."
    e "Amazing!"
    "She makes the drinks."
    "You take a sip of each one."
    "Matcha: [e_matcha]/10"
    "Coffee: [e_coffee]/10"
    "Chocolate: [e_choc]/10"
    "[e_extra]"
    p "Theese are really good."
    p "When is the earliest you can start work?"
    e "Today!"
    p "Also, what cafes have you worked at?"
    e "Addition Coffee, and Calibrate coffee."
    p "Wow, your perfect."
    p "You are free to leave, and I'm going to make a decision, and I will call you if you get it."
    e "Okay great!"
    "who do you hire?"
    menu:
        "Derick":
            $ worker = "derick"
            "[pick_d]"
        "Edna":
            $ worker = "edna"
            "[pick_e]"
    "You call [worker], and get them to come back to the cafe"
    w "Hi!"
    p "Hello, Congratulations."
    w "Thank you so much for this job."
    p "Well you deserved it!"
    "You give [worker] a tour of the cafe. All the machines, POS and everything."
    p "Are you ready to open?"
    w "yes!"
    "You open the cafe, from the queue of people that has been wating, and people come rushing in."
    "You and [name] work really well as a team."
    "The day is going very smoothly"
    "Orders come in, and out."
    "You spot someone similar coming into the cafe."
    "It is one of the cafe owners in the area."
    b "Hello, what is your name again?"
    p "[name]"
    b "well hello, [name]"
    p "Hey"
    b "My name is Bear. I run the cafe next door."
    b "ever since you opened your cafe, mine has been...not very busy"
    p "I'm so sorry about that. Is their anything I can do to help?"
    b "Shut down."
    b "joking."
    b "but seriously, I might need to shut down my cafe because of you. I know it has only been a week, but if buisness keeps being this bad..."
    p "I'm sorry about that. I just don't know what I can do to help"
    b "I don't know either. But my dad is a lawyer."
    p "Cool. Why is this relevant?"
    b "Because! It would be a shame if this cafe got suede for fraud, or something like that, anyway."
    p "What?"
    b "I think you know what I am suggesting."
    p "You do know I have security cameras, recording what your saying."
    b "But I didn't say anything?"
    b "You said stuff, not me."
    "Bear walks away, leaving you more confused than before."
    "Luckily, you caught everything on the security cameras"
    "So he can't even try to cross a line."
    
    return