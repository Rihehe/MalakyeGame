print("You are a being made by the eldritch god Malakye. His friends sealed him away. He broke free little by little, but he was weak, so he made you to be his guardian.")
name=input("Choose your name (press Enter for Guardian): ")
if name=="":
    name="Guardian"
print("SCENE 1: You wake in a dark room. A light shows a door. Behind it a dog barks, chained to the wall.")
print("1. Undo the chain and scratch his ears\n2. Undo the chain and walk away")
c=input("> ")
kind=True
if c=="2":
    print("The dog follows you anyway.")
    print("1. Stop and scratch his ears\n2. Keep walking")
    c=input("> ")
    if c=="2":
        kind=False
dog=input("Name the dog (press Enter for Fido): ")
if dog=="":
    dog="Fido"
if name=="Guardian":
    dog="Victim"
    print("The name that comes out is Victim. The dog tilts his head like he knew.")
print(dog,"is with you now.")
print("SCENE 2: The maze of illumination. Puzzles and illusions everywhere.")
print("Puzzle 1: One rune is dark, shaped like your door.")
print("1. Press the door tile\n2. Press the eye tile")
c=input("> ")
while c!="1":
    c=input("The walls shift. Try again: ")
print("Puzzle 2: A huge cube looks tiny when held far away.")
print("1. Push it through the small hole\n2. Hold it far away and drop it through")
c=input("> ")
while c!="2":
    c=input("It will not fit. Try again: ")
print("A lamb cries from the dark. It does not sound quite right. Creatures with glowing eyes wait.")
print("1. Follow the sound\n2. Ignore it and keep walking")
c=input("> ")
how="ignore"
if c=="1":
    how="lamb"
    print("Eyes open all around you and claws catch your side. You are wounded.")
elif kind==True:
    how="led"
    print(dog,"leads you through a gap in the dark. The creatures never touch you.")
else:
    print("You walk on and the sounds fade.")
print("SCENE 3: The forest of blood. The trees leak blood and the sky is blocked out. The trail splits.")
print("1. Take the path to an old cabin\n2. Keep going on the trail")
c=input("> ")
cabin="none"
if c=="1":
    print("A rotting corpse sits in a chair. Warped voices say: Death has no place here.")
    print("1. Search the corpse\n2. Leave it in peace")
    c=input("> ")
    if c=="1":
        cabin="note"
        print("You find a bone knife and a note: It cannot be killed here. It can only be refused.")
    else:
        cabin="respect"
        print("You bow your head and the voices go quiet.")
else:
    print("The trail goes on forever until you hear a creature moan.")
print("You run until the footsteps are too close.",dog,"gets pounced on.")
print("1. Flee\n2. Fight")
c=input("> ")
if c=="1":
    if how=="led" or cabin=="respect":
        print("ENDING: Unmade Reluctantly. The Victim kills the creatures, looks at you sadly, and unmakes you.")
    else:
        print("ENDING: Unmade. The Victim is furious and unmakes you.")
    exit()
print("1. Use your left arm\n2. Use your right arm")
c=input("> ")
if cabin=="note":
    print("You stab the creature from inside its mouth with the bone knife, but it rips off your arm.")
else:
    print("You bash its skull in with a rock, but it rips off your arm.")
if how=="lamb":
    print("ENDING: Bled Out. With the claw wound and your arm, you do not wake up.")
    exit()
print("SCENE 4: You wake up in a village. Olivia found you and",dog,"is gone. The witches here hide from the Witches Union, who think pure witches are better than everyone.")
print("Olivia says the forest is where the god Malakye was sealed. You realize the Victim is Malakye.")
print("1. Offer to help the village against the Union\n2. Say nothing")
c=input("> ")
helped=False
if c=="1":
    helped=True
    print("Olivia smiles. The village takes you in.")
print(dog,"returns and sheds his disguise. He asks: consume or die.")
print("1. Be consumed\n2. Refuse")
if how=="led":
    print("3. Call him",dog+", your friend")
if cabin=="note":
    print("Say what the note said (type note)")
c=input("> ")
if c=="1":
    print("ENDING: The Vessel. Malakye consumes you and the village is next.")
elif c=="2" and helped==True:
    print("ENDING: Standing Together. The witches hold him back and you escape.")
elif c=="3" and how=="led":
    print("ENDING: The Good Dog. He kneels and becomes a dog again. He asks to be walked.")
elif c=="note" and cabin=="note":
    print("ENDING: Refusal. You refuse him and his hold breaks. You are both free.")
else:
    print("ENDING: Death of a Guardian. You were made to protect him and he will not allow otherwise.")
