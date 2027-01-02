import random
import time

swearboard0 = [
    ("Jävla", 5),
    ("Helvetes", 7),
    ("Dumma", 8),
    ("Korkade", 10),
    ("Satans", 6),
    ("Fans", 3),
    ("Din jävla", 6),
    ("Korkade jävla", 12),
    ("Helvetes jävla", 12),
    ("Fucking", 5),
    ("Tröga", 5),
    ("Tröga jävla", 7),
    ("Fittiga", 8),
    ("Fittiga jävla", 12)
]
swearboard1 = [
    ("fitt", 4),
    ("skit", 2),
    ("jävel", 3),
    ("satans", 3),
    ("hor", 5),
    ("CP-", 6),
    ("kuk", 4),
    ("röv", 3),
    ("idiot", 6),
    ("helvetes", 4),
    ("arsel", 4),
    ("gubb", 1),
    ("äckel", 2),
    ("mongo", 3),
    ("troglodyt", 4),
    ("gammel", 2),
    ("ärke", 3),
    ("ung", 1),
    ("snusk", 2),
    ("knull", 4),
    ("snor", 2),
    ("pung", 2)
]
swearboard2 = [
    ("jävel", 3),
    ("satan", 3),
    ("hora", 5),
    ("kuk", 4),
    ("fitta", 4),
    ("hål", 1),
    ("unge", 1),
    ("kärring", 4),
    ("idiot", 6),
    ("stövel", 1),
    ("tratt", 1),
    ("gubbe", 2),
    ("röv", 3),
    ("mongo", 3),
    ("skägg", 1),
    ("pajas", 2),
    ("gamling", 2),
    ("sugare", 2),
    ("hummer", 2),
    ("knullare", 5),
    ("moggis", 4),
    ("balle", 3),
    ("penis", 3),
    ("skalle", 2),
    ("knarkare", 4)
]

nameboard0 = (
    "Insult ",
    "Cock ",
    "Ass ",
    "Super ",
    "Mother ",
    "Reluctant ",
    "Stupid ",
    "Dildo ",
    "Mega"
)
nameboard1 = (
    "Master",
    "Sucker",
    "Eater",
    "Swearer",
    "Fucker",
    "Anarchist",
    "Retard"
)
nameboard0_swe = (
    "Kapten ",
    "Super",
    "Dildo",
    "Mega"
)
nameboard1_swe = (
    "Kuk",
    "Knullaren",
    "Knarkare",
    "Sväraren",
    "Runkaren"
)

colors = {
    "red": "\033[91m",
    "green": "\033[92m",
    "yellow": "\033[93m",
    "blue": "\033[94m",
    "purple": "\033[95m",
    "cyan": "\033[96m",
    "white": "\033[97m",
    "orange": "\033[38;5;208m",
    "pink": "\033[38;5;213m",
    "hotpink": "\033[38;5;198m",
    "magenta": "\033[38;5;201m",
    "lime": "\033[38;5;118m",
    "darkgreen": "\033[38;5;22m",
    "teal": "\033[38;5;37m",
    "turquoise": "\033[38;5;45m",
    "skyblue": "\033[38;5;117m",
    "navy": "\033[38;5;17m",
    "gold": "\033[38;5;220m",
    "coral": "\033[38;5;203m",
    "salmon": "\033[38;5;210m",
    "violet": "\033[38;5;135m",
    "indigo": "\033[38;5;54m",
    "lavender": "\033[38;5;183m",
    "brown": "\033[38;5;94m",
    "grey": "\033[38;5;245m",
    "silver": "\033[38;5;250m",
    "black": "\033[30m",
    "default": "\033[0m"
}

color = colors["red"]
random_color_mode = False
speed = 1
gen_counter = 0
export_counter = 0
swear_counter = 0
export_count = 10
player0_wins = 0
player1_wins = 0
health = 100

print("\n\033[94m========================================")
print("\033[91m                S\033[38;5;208mw\033[93me\033[92mS\033[96mw\033[94me\033[95ma\033[38;5;210mr")
print("\033[93m========================================")


def splash():
    try:
        with open("splashes.txt", "r", encoding="utf-8") as file:
            lines = [line.strip() for line in file if line.strip()]

        if lines:
            print(f"\033[38;5;245m{random.choice(lines).rstrip()}")

        else:
            print("\033[91msplashes.txt is empty!")

    except FileNotFoundError:
        print("\033[91msplashes.txt not found!")

splash()

def generate():
    global color
    global swear_counter
    while True:
        prefix, damage0 = random.choice(swearboard0)
        swear1, damage1 = random.choice(swearboard1)
        swear2, damage2 = random.choice(swearboard2)

        words = [prefix.lower(), swear1.lower(), swear2.lower()]

        if any(
            words[i] in words[j] or words[j] in words[i]
            for i in range(3)
            for j in range(i + 1, 3)
        ):
            continue

        if random_color_mode:
            color = random.choice(list(colors.values()))

        damage = damage0 + damage1 + damage2

        swear_counter += 1
        return(prefix + " " + swear1 + swear2 + "!", damage)

def swear():
    global gen_counter
    combo, _ = generate()
    print(f"{color}{combo}\033[0m")
    gen_counter += 1

file_name = "file"
def export():
    global export_counter
    try:
        with open(f"{file_name}.txt", "x", encoding="utf-8") as f:
            f.writelines("SweSwear" + "\n\n")
            for _ in range(int(export_count)):
                combo, _ = generate()
                f.writelines(combo + "\n")
                export_counter += 1

            print(f"\033[93mCreated file '{file_name}.txt' with, {export_count}, combos!")

    except FileExistsError:
        print("\033[91mFile already exists!")

def generate_names():
    language = random.choice(["swedish", "english"])
    if language == "english":
        return(random.choice(nameboard0) + random.choice(nameboard1))
    else:
        return(random.choice(nameboard0_swe) + random.choice(nameboard1_swe))

player0_name = generate_names()
player1_name = generate_names()
while player1_name == player0_name:
    player1_name = generate_names()

def names():
    global player0_name
    global player1_name
    player0_name = generate_names()
    player1_name = generate_names()
    while player1_name == player0_name:
        player1_name = generate_names()

def brawl():
    global player0_wins
    global player1_wins
    global health
    global player0_name
    global player1_name
    player0_hp = health
    player1_hp = health
    attacker = random.choice([0, 1])
        
    print("\033[91m===== SweSwear Brawl =====\033[0m\n")
    time.sleep(1.5)
    print(f"Player 1, \033[92m{player0_name}\033[0m!\n")
    time.sleep(1)
    print("\033[93mVS\033[0m\n")
    time.sleep(1)
    print(f"Player 2, \033[94m{player1_name}\033[0m!\n")
    time.sleep(1)

    try:
        while player0_hp > 0 and player1_hp > 0:
            for player in [attacker, 1 - attacker]:
                if player == 0:
                    combo0, damage0 = generate()
                    player1_hp = max(0, player1_hp - damage0)
                    print(f"\033[92m{player0_name} \033[0m({str(player0_hp)}): {color}{combo0}\033[0m")
                    print(f"\033[93m{player1_name} took {str(damage0)} damage!\033[0m\n")
                    time.sleep(speed)
                    if player1_hp <= 0:
                        break

                else:
                    combo1, damage1 = generate()
                    player0_hp = max(0, player0_hp - damage1)
                    print(f"\033[94m{player1_name} \033[0m({str(player1_hp)}): {color}{combo1}\033[0m")
                    print(f"\033[93m{player0_name} took {str(damage1)} damage!\033[0m\n")
                    time.sleep(speed)
                    if player0_hp <= 0:
                        break

        if player0_hp <= 0:
            print(f"\033[94m{player1_name} wins!")
            player1_wins += 1
        else:
            print(f"\033[92m{player0_name} wins!")
            player0_wins += 1

    except KeyboardInterrupt:
        print("\033[93m\nBrawl stopped!")
        

def rickroll():
    time.sleep(1)
    print("\033[91mNever gonna give you up")
    time.sleep(2.1)
    print("\033[38;5;208mNever gonna let you down")
    time.sleep(2.3)
    print("\033[93mNever gonna run around and")
    time.sleep(2.3)
    print("\033[92mDesert you")
    time.sleep(1.8)
    print("\033[96mNever gonna make you cry")
    time.sleep(2.1)
    print("\033[94mNever gonna say goodbye")
    time.sleep(2.4)
    print("\033[95mNever gonna tell a lie")
    time.sleep(2.4)
    print("\033[38;5;210mAnd hurt you")
    time.sleep(1)

while True:
    try:
        command = input("\n\033[0mType a command or press ENTER: ")
        if command.lower() == "autoswear":
            print("\033[93mAutoSwear activated!")
            time.sleep(1)
            try:
                while True:
                    swear()
                    time.sleep(speed)
            except KeyboardInterrupt:
                print("\033[93m\nAutoSwear stopped!")
    
        elif command.lower().startswith("swear "):
            swear_count = 1
            try:
                swear_count = int(command[6:])
                if swear_count <= 0:
                    print("\033[91mCan't swear less than once!")
                    swear_count = 1
                else:
                    for i in range(swear_count):
                        swear()

            except ValueError:
                print("\033[91mInvalid swear count!")


        elif command.lower() in ["swear", ""]:
            swear()
    
        elif command.lower() == "brawl":
            brawl()
    
        elif command.lower().startswith("brawl "):
            brawl_count = 1
            try:
                brawl_count = int(command[6:])
                if brawl_count <= 0:
                    print("\033[91mCan't brawl less than once!")
                else:
                    for i in range(brawl_count):
                        brawl()
                        print("")
                        time.sleep(1)

            except ValueError:
                print("\033[91mInvalid brawl count!")
    
        elif command.lower() == "names random":
            names()
            print(f"Player 1: \033[92m{player0_name}\033[0m")
            print(f"Player 2: \033[94m{player1_name}")
    
        elif command.lower().startswith("health "):
            try:
                health = int(command[6:])
    
                if health <= 0:
                    print("\033[91mHealth must be greater than 0!")
                    health = 100

                else:
                    print(f"\033[93mHealth set to{command[6:]}!")
    
            except ValueError:
                print("\033[91mInvalid health!")
    
        elif command.lower() == "health":
            print("\033[91mHealth must be specified!")
    
        elif command.lower() == "stats":
            print(f"\033[93m===== SweSwear stats =====")
            print(f"\033[94mPrinted combos:\033[91m {gen_counter}")
            print(f"\033[94mExported combos:\033[91m {export_counter}")
            print(f"\033[94mGenerated combos:\033[91m {swear_counter}")
            print(f"\033[94m{player0_name} wins:\033[91m {player0_wins}")
            print(f"\033[94m{player1_name} wins:\033[91m {player1_wins}")

        elif command.lower() == "stats reset":
            gen_counter = 0
            export_counter = 0
            swear_counter = 0
            player0_wins = 0
            player1_wins = 0
            print("\033[93mStatistics reset!")
    
        elif command.lower().startswith("color "):
            color_name = command[6:].lower()
    
            if color_name == "random":
                random_color_mode = True
                print("\033[93mRandom color mode activated!")

            elif color_name in colors:
                random_color_mode = False
                color = colors[color_name]
                print(f"\033[93mColor changed to {color}{color_name}\033[93m!")
            else:
                print("\033[91mUnknown color!")
    
        elif command.lower() == "color":
            print("\033[93m" + "Colors:", "\033[91m" + "red,", "\033[92m" + "green,", "\033[93m" + "yellow,", "\033[94m" + "blue,", "\033[95m" + "purple,", "\033[96m" + "cyan,", "\033[97m" + "white,", "\033[38;5;208m" + "orange,", "\033[38;5;213m" + "pink,", "\033[38;5;198m" + "hotpink,", "\033[38;5;201m" + "magenta,", "\033[38;5;118m" + "lime,", "\033[38;5;22m" + "darkgreen,", "\033[38;5;37m" + "teal,", "\033[38;5;45m" + "turquoise,", "\033[38;5;117m" + "skyblue,", "\033[38;5;17m" + "navy,", "\033[38;5;220m" + "gold,", "\033[38;5;203m" + "coral,", "\033[38;5;210m" + "salmon,", "\033[38;5;135m" + "violet,", "\033[38;5;54m" + "indigo,", "\033[38;5;183m" + "lavender,", "\033[38;5;94m" + "brown,", "\033[38;5;245m" + "grey,", "\033[38;5;250m" + "silver,", "\033[30m" + "black,", "\033[0m" + "default,", "\033[91m" + "r" + "\033[38;5;208m" + "a" + "\033[93m" + "n" + "\033[92m" + "d" + "\033[96m" + "\033[94m" "o" + "\033[95m" + "m!")
    
        elif command.lower().startswith("speed "):
            try:
                speed = float(command[6:])
    
                if speed <= 0:
                    print("\033[91mSpeed must be greater than 0!")
                    speed = 1
    
                else:
                    print(f"\033[93mSpeed set to {speed} seconds!")
    
            except ValueError:
                print("\033[91mInvalid speed!")
    
        elif command.lower() == "speed":
            print("\033[91mSpeed must be specified!")

        elif command.lower() == "help":
            print("""Commands:
swear [swear count] - print insults
autoswear - swears automatically
brawl [brawl count] - two bots will insult each other until one wins
health [hp] - changes brawl player health
color [color] - changes color
speed [seconds] - changes AutoSwear and brawl speed
names random - generates random player names
export [file name] [combo count] - creates a file with insults
stats - displays statistics
stats reset - resets statistics
splash [splash count] - displays random splash texts
help - lists all commands
exit, quit - exits SweSwear
""")

        elif command.lower() == "export" or command.lower().startswith("export "):
            parts = command.split()
    
            if len(parts) < 3:
                print("\033[91mInvalid export command!")
    
            else:
                file_name = parts[1] if len(parts) > 1 else None
    
                try:
                    export_count = int(parts[2]) if len(parts) > 2 else 10
    
                    if export_count <= 0:
                        print("\033[91mCan't export less than 1 combo!")
                        export_count = 10
    
                    else:
                        export()

                except ValueError:
                    print("\033[91mInvalid combo count!")
    
        elif command.lower().startswith("splash "):
            splash_count = 1
            try:
                splash_count = int(command[7:])
                if splash_count <= 0:
                    print("\033[91mCan't display less than 1 splash text!")
                    splash_count = 1
                else:
                    for i in range(splash_count):
                        splash()
    
            except ValueError:
                print("\033[91mInvalid splash count!")

        elif command.lower() == "splash":
            splash()
    
        elif command.lower() == "gubbjävel":
            rickroll()
    
        elif command.lower() == "kaffe":
            print(r"""...............:...::.....................
................:.::....:.................
..............:.::...::...................
..............:..::..:.:..................
...............:.:::::..:.................
.........???ΞΞIIIII00000ΨΨ###.............
.........???ΞΞIIIII00000ΨΨ###%%%\.........
.........:???ΞΞIIII0000ΨΨ###:..|%.........
..........:???ΞΞIII000ΨΨ###%%%%%/.........
............:???ΞII00Ψ###:................
////////;;.. '''''''''':://///////////////
////////////;::.....::////////////////////
//////////////////////////////////////////""")

        elif command.lower() == "2027":
            print(r"""      '…'
   '-. : .-'             .         .  .
 .-''* * *''-.        '. : .'       ' *   *
.-''* \|/ *''-.     ' '* * *' '   * -  ' *
 .-* --+-- *-.     . '* \|/ *' .   -  O .  '
' ..* /|\ *.. '     -* --+-- *-   '  *|  *
 '  .* * *.  '     ' .* /|\ *. '    ' !'  '
   ' ' ! ' '   *    . .* * *. .       :
       :     *-+-*    .' ! '.         .
       .       *         :      Î     .
       .       |         :      |      
               !         .      |
               :  !=======!     !
 !======!      .  | :: :::|     : !======|
 |: :: :|      !==|:  :: :|     : |: :: :|
 |  :: :|======|::|: :: ::|     . |:: :: | !===!
 |: :  :|: :: :|: | ::: : |====!. |: ::::| |: :|
 |: :: :|:: : :|::|: :: ::|: ::|  |:: : :| |:: |
 |:  : :|: : ::| :|:: :: :|:: :|  |::: ::| | ::|
////////////////////////////////////////////////""")

        elif command.lower() == "i use arch btw":
            print("""                    -`
                   .o+`
                  `ooo/
                 `+oooo:
                `+oooooo:
                -+oooooo+:
              `/:-:++oooo+:
             `/++++/+++++++:
            `/++++++++++++++:
           `/+++ooooooooooooo/`
          ./ooosssso++osssssso+`
         .oossssso-````/ossssss+`
        -osssssso.      :ssssssso.
       :osssssss/        osssso+++.
      /ossssssss/        +ssssooo/-
    `/ossssso+/:-        -:/+osssso+-
   `+sso+:-`                 `.-/+oso:
  `++:.                           `-/+/
  .`                                 `/""")

        elif command.lower() in ["exit", "quit"]:
            print("\033[91mSweSwear exited!")
            break
            
        else:
            print(f"\033[91mUnknown command: {command}!")
    except KeyboardInterrupt:
        print("\033[91m\nSweSwear exited!")
        break
