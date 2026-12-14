#JR semester final project

import time
import random

def campaign_one():
    while True:
        print("Campaign one")
        print("Classified information: Our specialists discovered a group of online criminals that operate on the online video game: Doblox. They are known as the Bloxers. On the surface, it looks like any other video game enthusiast group, but in their online chatrooms they talk about the most despicable of crimes, although they are only words, they can be used against them. Your job is to sneak onto their online chatrooms as an anonymous user, and get information from their leader, who is known as ChumChappie45, and then hack ChumChappie45’s IP address to find where he is located in real life, or find another way of finding his location. I’m counting on you")
        time.sleep(20)
        print("Logging in...")
        time.sleep(1)
        print("...")
        time.sleep(1)
        print("Breach succesful")
        time.sleep(3)
        print("Lizard23: So there I was, looking at the police officer, knowing full well about what I had in the car. Not a single drop of sweat")
        time.sleep(5)
        print("Bombowampa9: dang bro, i bet that was insane")
        time.sleep(3)
        print("Lizard23: Ik bro")
        time.sleep(3)
        print("Bombowampa9: hey wait theres a newbie in here")
        time.sleep(4)
        print("Lizard23: Hey newbie what are you doing in here?")
        interrogated = input("Option 1: oh i just stumbled upon dis gc Option 2: i heard about yall on doblox ")
        if interrogated == "1":
            time.sleep(2)
            print("Lizard23: Oh dang, well welcome to the Bloxers. Read our terms and conditions in the server description, and you'll get started!")
            time.sleep(3)
            print("TERMS AND CONDITIONS: Whatever you do, if ChumChappie 45 tells you to do anything, you must do it, and nothing that happens that is affiliated with this server can be heard of outside of here.")
            time.sleep(10)
            print("Logging back into server")
            print("Lizard23: So, you're all caught up!")
            time.sleep(3)
            print("Bombowampa9: you better follow it! or else!")
            time.sleep(3)
            print("Lizard23: Dude chill out, we're not gonna do anything to them.")
            time.sleep(3)
            print("Bombowampa9: if they mess up, they'll be speaking with the boss!")
            time.sleep(3)
            print("ChumChappie45 is logging into the server.")
            time.sleep(2)
            print("Lizard23: Lock in, the boss is logging on!")
            time.sleep(3)
            print("ChumChappie45: Sup losers! What's this guy doing here?")
            time.sleep(3)
            print("Bombowampa9: hes a newbie")
            time.sleep(4)
            print("ChumChappie45: Well, whatever, I don’t care, anyway, we have to talk guys, not you newbie, you stay here.")
            time.sleep(2)
            print("Quick! Hack into their private chat")
            time.sleep(2)
            print("Logging in")
            time.sleep(2)
            print("ChumChappie45: We gotta cover this up from the feds, we’ll get locked up for life if they find out what we’re planning to do.")
            time.sleep(5)
            print("Lizard23: Got it boss")
            time.sleep(2)
            print("Bombowampa9: and what about the newbie?")
            time.sleep(3)
            print("ChumChappie45: Don’t let em’ know what we’re up to, stall, I have suspicions of them. Bring weapons to the rendezvous just in case.")
            time.sleep(5)
            print("Hack his IP adress!")
            time.sleep(2)
            print("Welp, we got em’. The leaders’ IP address directed you to Downtown Kansas City, however, they did bring weapons, and because they were suspicious, they managed to shoot down two of your men and leave them seriously wounded before they were arrested.")
            break
        elif interrogated == "2":
            time.sleep(4)
            print("Lizard23: Alright, stay here for a while, I'm gonna private chat with bombo")
            print("Quick, hack into their private chatroom!")
            print("Private chatroom accesed")
            print("Logging in")
            time.sleep(2)
            print("Lizard23: We gotta be careful about what we do, he's not trustworthy if he found out that way")
            time.sleep(3)
            print("Bombowampa9: ik, we gotta be carefull abt this, we cant let him know what were hiding")
            time.sleep(3)
            print("Lizard23: Should I call the boss?")
            time.sleep(3)
            print("Bombowampa9: you know he wont like that")
            time.sleep(4)
            print("Lizard23: Whatever, let's go back to the main chatroom")
            print("Take a screenshot!")
            print("*snap*")
            print("Logging into chatroom")
            time.sleep(3)
            print("Lizard23: Are you still there? Yeah, there you are")
            print("Bombowampa9: ok so basically your part of the group now, you have to agree to everything we say ok?")
            time.sleep(2)

        else:
            print("Invalid, try again.")

            print("You stall for a couple of months, until one day ChumChappie45 calls you for an interview")
            time.sleep(3)
            print("ChumChappie45: So, you're the new guy?")
            question_two = input("Option 1: yup, that's me Option 2: i've actualyl been here for five months now ")
            if question_two == "1":
                print("ChumChappie45: Ah, so nice to finally meet you. Anyway, I have a mission for you. Go to 400th street in Downtown Kansas City in 2 weeks, that’s the main base, you are gonna distribute some chedda cheese! Good luck, and I’ll see you there")
                time.sleep(15)
                print("Logging off")
                print('Boom, busted. 2 weeks later, the gang is unsuspecting of a SWAT attack, no one in your team gets injured, the mission is successful. The identities are revealed as follows: Lizard23: Harrison Hanks, Bombowampa9: Hugo Gudmunson, and ChumChappie45: Buster O’Malley. Gudmunson expressed feelings of “knowing that that fat chud was a fed”.')
                break

            elif question_two == "2":
                print("ChumChappie45: Uh-huh, well, you need to meet us at 400th street in Downtown Kansas City in 2 weeks, that’s the main base, you’ve gotta do something that may or may not get you in trouble with the feds, see ya there.")
                time.sleep(15)
                print("Got em’. However, they grow suspicious of you, and they bring weapons just in case. One of the officers on the job gets injured on the job, and you’ll have to carry on for a while without him.")
                break
            else:
                print("Invalid, try again.")

def campaign_two():
    bedroom_checker = 0
    time_taken = 0
    pantry_checker = 0
    diner_checker = 0
    pass_verify = 0
    code_one = random.randint(1000, 9999)
    code_two = random.randint(1000, 9999)
    print("Classified information: Utah congressman Glenn Carney has had several allegations throughtout his career of politics, particularly tax fraud, and the dirt is coming to light. Your job is to send a drone inside his house to look for clues, he will be gone for approximately 30 minutes, and each turn in the house takes 30 seconds, which means you have precisely 60 chances to extract full evidence, I'm counting on you, don't let the SWAT down")
    time.sleep(15)
    print("Dropping into house.")
    time.sleep(3)
    print("...")
    time.sleep(3)
    print("Landed in kitchen")
    while True:
        print("Here is your full movement choice: \nBedroom \nPantry \nDining room \nBathroom \nLiving Room")
        movement = input("Where would you like to move?").strip().title()
        if movement == "Bedroom":
            print("Landed in bedroom")
            print("You search in the bedroom and find a copy of the Declaration of Independence and the Constitution, a degree in political science on his wall, and a couple of bank notes. You extract whatever evidence would be useful. You should probably return later.")
            bedroom_checker += 1
            time_taken += 1
            continue
        elif movement == "Pantry":
            time_taken += 1
            print("Landed in pantry")
            print("You search in the pantry, and actually find a hidden compartment containing letters about a deal in Haiti. You extract these for evidence")
            pantry_checker += 1
            continue
        elif movement == "Dining room":
            time_taken += 1
            print("Landed in Dining room")
            print("The only thing you find in the dining room is fine china and expensive silverware. You wonder how Carney was able to afford that.")
            diner_checker += 1
            continue
        elif movement == "Bathroom":
            print("You search the bathroom, and only find that the toilet was left unflushed. Yuck")
            continue
        elif movement == "Living Room":
            print("You search the living room, and find nothing useful, just pictures of his cat, who is asleep.")
        elif movement == "Bedroom" and bedroom_checker == 1:
            print("You are in the bedroom.")
            bedroom_checker += 1
        elif movement == "Bedroom" and bedroom_checker == 2:
            print(f"Yes, you listened, you find some evidence regarding another deal, this time in Jamaica. You also find a sheet of paper containing 2 codes. The first one says {code_one} and the second one says {code_two}")
            pass_verify += 1
            bedroom_checker += 1
        elif movement == "Pantry" and pantry_checker == 1:
            print("You are in the pantry")
            time_taken += 1
        elif movement == "Dining room" and diner_checker == 1:
            print("You are in the dining room.")
            time_taken += 1
        elif movement == "Bedroom" and bedroom_checker == 3:
            print("You are in the bedroom")
        elif movement == "Living Room" and pass_verify == 1:
            print("You find a secret door that opens into another door that opens with a code. ")
        if time_taken >= 60:
            print("Time is over, Carney returned home an innocent man. By law.")

while True:
        name = input("What is your name?: ").strip().title()
        print(f"Welcome to swat simulator, {name}")
        print(f"{name}, Here are the SWAT experiences you can choose from: \n1:Busting out an online gang \n2:Raiding a corrupt politicians house")
        choice = input(f"{name}, which experience would you like?: ")
        if choice == "1":
            print("Loading your experience in 5 seconds")
            time.sleep(1)
            print("5")
            time.sleep(1)
            print("4")
            time.sleep(1)
            print("3")
            time.sleep(1)
            print("2")
            time.sleep(1)
            print("1")
            time.sleep(1)
            campaign_one()
        elif choice == "2":
            print("Loading your experience in 5 seconds")
            time.sleep(1)
            print("5")
            time.sleep(1)
            print("4")
            time.sleep(1)
            print("3")
            time.sleep(1)
            print("2")
            time.sleep(1)
            print("1")
            time.sleep(1)
            campaign_two()
