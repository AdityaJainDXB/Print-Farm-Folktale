import random
import time


def say(text, pause=1.5):
  print(text)
  time.sleep(pause)


def ask_number(prompt, low, high):
  # keeps asking until the player types a whole number inside the range
  while True:
    answer = input(prompt).strip()
    if answer.isdigit():
      number = int(answer)
      if low <= number <= high:
        return number
      print("Pick a number between " + str(low) + " and " + str(high) + ".")
    else:
      print("Numbers only, please.")


def show_inventory(has_filament, print_fixed, has_code):
  print("You check your pockets...")
  if not (has_filament or print_fixed or has_code):
    print("Nothing but lint and a dead zip tie.")
  if has_filament:
    print("- A spool of PLA filament")
  if print_fixed:
    print("- A freshly printed key card")
  if has_code:
    print("- The door code, scribbled on your hand")


def temperature_puzzle():
  # the filament only unlocks at the right nozzle temperature
  target = random.randint(200, 250)
  low = 200
  high = 250
  say('The filament cabinet has a dial and a note: "Set the nozzle temperature. Six tries."')
  say("Too cold and the plastic jams. Too hot and it burns. Range is 200 to 250 C.", 1)
  for i in range(6):
    guess = ask_number("Set the dial to... ", 200, 250)
    time.sleep(0.5)
    if guess == target:
      print("Click! The cabinet pops open in " + str(i + 1) + " tries.")
      return True
    if guess > target:
      print("Too hot! The dial hisses.")
      if guess - 1 < high:
        high = guess - 1
    else:
      print("Too cold! Nothing moves.")
      if guess + 1 > low:
        low = guess + 1
    print("The sweet spot is between " + str(low) + " and " + str(high) + " C.")
    if i == 5:
      print("The cabinet locks itself again.")
    elif i == 4:
      print("Last try!")
    else:
      print(str(5 - i) + " tries left.")
    print("")
  return False


def word_puzzle():
  # unscramble a 3D printing word to open the CAD file
  words = ["NOZZLE", "FILAMENT", "SUPPORTS", "WARPING", "EXTRUDER", "INFILL"]
  word = random.choice(words)
  letters = list(word)
  scrambled = word
  while scrambled == word:
    random.shuffle(letters)
    scrambled = "".join(letters)
  say("The monitor shows a password box and a hint: it is a 3D printing term.")
  say("The letters are scrambled: " + scrambled, 1)
  for i in range(3):
    answer = input("Password... ").strip().upper()
    if answer == word:
      print("Access granted!")
      return True
    print("Access denied.")
    if i < 2:
      print(str(2 - i) + " attempts left.")
  print("The monitor goes dark.")
  return False


def play():
  turns_left = 12
  room = "bay"
  has_filament = False
  has_code = False
  print_fixed = False
  won = False
  door_code = random.randint(1000, 9999)

  say("You wake up on a cold concrete floor, surrounded by the hum of 3D printers.")
  say("Your head hurts. The last thing you remember is staying late to finish one more print.")
  say("A speaker crackles on the wall.")
  say('"Power cut in twelve moves," says a flat robotic voice. "The door needs a key card and a code."')
  say("You have 12 turns. Moving between rooms or trying something costs one turn.", 2)
  print("Type 'look' or 'inventory' any time. They are free.")

  while turns_left > 0 and not won:
    print("")
    print("Turns left: " + str(turns_left))

    if room == "bay":
      print("PRINTER BAY: Six printers sit in a row. One has a failed print stuck on the bed.")
      print("1. Filament store")
      print("2. CAD desk")
      print("3. Fix the stuck printer")
      print("4. Locked door")
      choice = input("> ").strip().lower()
      if choice == "1":
        room = "store"
        turns_left -= 1
      elif choice == "2":
        room = "cad"
        turns_left -= 1
      elif choice == "3":
        turns_left -= 1
        if print_fixed:
          print("The printer is already running fine. Leave it alone.")
        elif not has_filament:
          print("The printer is out of filament. You need a spool first.")
        else:
          say("You load the filament, scrape off the old print, and restart the job.")
          say("The printer whirs and lays down a small plastic key card.")
          print("You grab the key card.")
          print_fixed = True
      elif choice == "4":
        room = "door"
        turns_left -= 1
      elif choice == "look":
        print("A tangle of spaghetti filament, a layer of dust, and a faint smell of hot plastic.")
      elif choice == "inventory":
        show_inventory(has_filament, print_fixed, has_code)
      else:
        print("That's not an option.")

    elif room == "store":
      print("FILAMENT STORE: Shelves of spools in every colour, and one locked cabinet.")
      print("1. Open the cabinet")
      print("2. Go back to the printer bay")
      choice = input("> ").strip().lower()
      if choice == "1":
        turns_left -= 1
        if has_filament:
          print("The cabinet is empty now. You already took the good spool.")
        elif temperature_puzzle():
          print("You take a fresh spool of PLA.")
          has_filament = True
        else:
          print("No luck. Maybe you can try again.")
      elif choice == "2":
        room = "bay"
        turns_left -= 1
      elif choice == "look":
        print("Every spool is labelled except the ones you actually need.")
      elif choice == "inventory":
        show_inventory(has_filament, print_fixed, has_code)
      else:
        print("That's not an option.")

    elif room == "cad":
      print("CAD DESK: A glowing monitor and a half-finished design of a tiny boat.")
      print("1. Unlock the CAD file")
      print("2. Go back to the printer bay")
      choice = input("> ").strip().lower()
      if choice == "1":
        turns_left -= 1
        if has_code:
          print("You already have the code. Stop procrastinating.")
        elif word_puzzle():
          say("A line of text sits in the file notes: DOOR CODE " + str(door_code), 1)
          print("You write it on your hand.")
          has_code = True
        else:
          print("The file stays locked for now.")
      elif choice == "2":
        room = "bay"
        turns_left -= 1
      elif choice == "look":
        print("Someone left a sticky note: 'Always check your first layer.'")
      elif choice == "inventory":
        show_inventory(has_filament, print_fixed, has_code)
      else:
        print("That's not an option.")

    elif room == "door":
      print("THE DOOR: Heavy steel, a card slot, and a four digit keypad.")
      print("1. Try to open it")
      print("2. Go back to the printer bay")
      choice = input("> ").strip().lower()
      if choice == "1":
        turns_left -= 1
        if not print_fixed:
          print("The card slot is empty. You need a key card first.")
        elif not has_code:
          print("You have the card but no idea what the code is.")
        else:
          say("You slide in the card.", 1)
          entered = ask_number("Enter the code... ", 0, 9999)
          if entered == door_code:
            say("The keypad beeps green and the door slides open.")
            won = True
          else:
            print("Wrong code! The keypad buzzes angrily.")
      elif choice == "2":
        room = "bay"
        turns_left -= 1
      elif choice == "look":
        print("There's a tiny sticker on the door: 'Please print responsibly.'")
      elif choice == "inventory":
        show_inventory(has_filament, print_fixed, has_code)
      else:
        print("That's not an option.")

  time.sleep(1.5)
  print("")
  if won and turns_left >= 5:
    say("You stroll out with plenty of time to spare.")
    say("The robotic voice sighs: 'Fine. You win. Next time I'm adding a second door.'")
    say("PERFECT ESCAPE!", 1)
  elif won:
    say("You squeeze through just as the lights flicker.")
    say("Behind you, every printer powers down at once.")
    say("You escaped, barely. Your first layer was fine, though.", 1)
  else:
    say("The lights die. Every printer stops mid-layer.")
    say("In the dark, you hear one last whirr from the speaker.")
    say("'Warping detected,' it says. 'In you.'", 1)
    print("You didn't escape in time.")
  print("")
  print("———END—OF—STORY———")


playing = True
while playing:
  play()
  print("")
  again = input("Play again? (y/n) ").strip().lower()
  if again != "y":
    playing = False
