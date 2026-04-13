label town_left:

        hide screen navTown
        $repeat = 1
        $limit = 4

        "You walk to the left and reach an abandoned park. It looks like there are people there—though they don't seem"
        "Particularly friendly. You ignore their presence, but they don't ignore you."
        "Although they don't seem to want to hurt you—rather, they decide to give you `something`"
        "You recognize it easily; it is what caused all of this—the very reason you are on this hellish journey home."
        "They are giving it to you—for free, with nothing in return. You... what do you do?"

        scene l

        menu:
                "Thanks, but no.":
                        "¿No?"
                        "You decide to say, `No, thanks,` and run quickly away from the place—despite everything, despite your delusions."
                        "And knowing that you have no idea where you’re going—knowing that this `something` will only bring more problems"
                        "Fortunately for you, the people in the park don't seem bothered by your decision."
                        "In fact, you don't even catch a glimpse of them anywhere—it's almost as if they had vanished from the place."
                        scene apartaments
                        "In any case, you keep moving forward until you reach your apartment."
                        "You have just one step left to take, and that is..."
                        "Climbing the stairs, taking out your keys, and opening your apartment door—simple."
                        "So... what are you doing?"



                "...What would be the worst thing that could happen if I take it...?":
                        "Despite everything, you decide to accept that `something` with your hands."
                        "Thinking: `What would be the worst thing that could happen? I don't think a little bit more would hurt me... right?`"
                        "So you have one, then you have"
                        while repeat < limit:
                                "Another, then"
                                $repeat+=1
                        "Another"
                        "Then another, then another... and before you know it, you’re part of that very same group of people."
                        "—Who offered you that `something` in the first place—waiting patiently to incorporate one more member into their ranks in that small, abandoned park."
                        "END"
                        return

label Final_Act:

        define e = Character("???")

        $choice_1_select = False
        $choice_2_select = False
        $choice_true = False

        while not choice_true:

                menu:
                        "Buy a soft drink from a vending machine." if choice_1_select == False:
                                $ choice_1_select = True
                                "You decide that, to celebrate the fact that you finally managed to make it home, you will buy a soda from a vending machine."
                                "Something refreshing and natural. You pull out the cash you had tucked away in your pocket—money that could have possibly paid for a taxi to get you home sooner. Oops."
                                "In any case, you enjoy your drink while gazing at the night sky—it is strangely beautiful and colorful."
                                "Although it strains the eyes far too quickly—not to mention that, under normal circumstances, I shouldn't be seeing it this way."
                                "In any case, you finish your drink and move on—but then comes the question... what do you do?"

                        "You go up the stairs quickly." if choice_2_select == False:
                                $ choice_2_select = True
                                "You try to rush up the stairs, but—between moving too fast and your legs and reflexes not cooperating the way you’d like—you end up falling to the ground."
                                "Perhaps, if you had proceeded with a little more calm—and haste—this wouldn't have happened. In any case, you pick yourself up once more and keep moving forward."

                        "You walk up them calmly.":
                                "You walk step by step, little by little, without haste, with all the tranquility and calm in the world; and once you reach the top, you arrive at your apartment."
                                "Finally, you did it—at last. You... you have your keys on you... right? Uhh... don't tell me..."
                                "-Sound of a door opening-"

                                e "Ugh, I knew you shouldn't have gone to that stupid party... Come in, I'll take you to bed."

                                "A figure speaks to you; it is clear and concise."
                                "You cannot easily make it out, but of one thing you are certain: it is there to watch over you, and it is happy to see you."
                                
                                "From this point on, you don't remember much else"
                                "The only things you recall are the warmth of your bed and the darkness and tranquility created by your closed eyes."

                                "The next day."

                                "—Uh... Juan... that definitely wasn't sugar..."

                                "END"

                                $ choice_true = True

        return