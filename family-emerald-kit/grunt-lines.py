# Team Magma / Team Aqua GRUNTS after the parent reveals, plus the admins' history (Heston 2026-12-02).
# - Mt. Chimney grunts come BEFORE Quoc's reveal at the summit, so they only hint (dramatic irony).
# - Every grunt after that knows you're the BOSS's kid, and shows a side of your parents you never see.
#   Magma grunts: QUOC ("he"), gruff, secretly proud, keeps a photo of you on his desk.
#   Aqua grunts: SHANA ("she"), quiet and reserved, made every grunt promise not to go too hard on you.
# - TOMAS: Quoc's old business partner, with him long before Team Magma. Hadn't seen you since you were small.
# - TRACEY: Shana's long-time friend, the loud, eccentric one (Shana is the quiet one). Knew you as a baby.
# Defeat lines stay short (they show in the battle text box).
# Run from the pokeemerald-expansion folder AFTER evil-team-lines.py (this overrides some of its lines)
# and BEFORE balance-fixes.py:  python3 /path/to/grunt-lines.py
import re

W = 34  # max characters per text line

def width(t):
    return len(re.sub(r"\{PLAYER\}", "XXXXXXX", re.sub(r"\{(?!PLAYER)[A-Z_]+\}", "", t)))

def wrap(boxes):
    out = []
    for bi, box in enumerate(boxes):
        lines, cur = [], ""
        for word in box.split(" "):
            if cur and width(cur + " " + word) > W:
                lines.append(cur); cur = word
            else:
                cur = (cur + " " + word) if cur else word
        lines.append(cur)
        for li, l in enumerate(lines):
            if li < len(lines) - 1:
                out.append(l + ("\\n" if li == 0 else "\\l"))
            else:
                out.append(l + ("$" if bi == len(boxes) - 1 else "\\p"))
    return out

def swap(path, label, boxes):
    s = open(path, encoding="utf-8").read()
    pat = re.compile(r"^" + label + r":\n(?:\t\.string .*\n)+", re.M)
    assert len(pat.findall(s)) == 1, label + " not found exactly once"
    body = wrap(boxes)
    s = pat.sub(lambda m: label + ":\n" + "".join('\t.string "%s"\n' % l for l in body), s)
    open(path, "w", encoding="utf-8").write(s)

def grunt(mapname, n, intro=None, defeat=None, post=None):
    f = "data/maps/%s/scripts.inc" % mapname
    p = "%s_Text_Grunt%s" % (mapname, n)
    if intro: swap(f, p + "Intro", intro)
    if defeat: swap(f, p + "Defeat", defeat)
    if post: swap(f, p + "PostBattle", post)

# ---------------- Mt. Chimney (Magma, BEFORE the reveal: hints only) ----------------
grunt("MtChimney", "2",
    ["We of TEAM MAGMA are working hard for everyone's sake.",
     "Our BOSS says more land means more room for families to grow.",
     "He's a family man, you know. Always going on about his kids…"],
    None,
    ["Funny… You've got the same stubborn look the BOSS gets.",
     "…Nah. Couldn't be."])
grunt("MtChimney", "1",
    ["If there were more land, I'd be able to get a big house of my own!",
     "The BOSS promised me a lot on hardened lava!"],
    None,
    ["The BOSS has a house, you know. He never goes home, though.",
     "Says the work's too important. …Sounds lonely, if you ask me."])

# ---------------- Jagged Pass (Magma, right after the reveal) ----------------
grunt("JaggedPass", "",
    ["Wah! It's YOU!",
     "The whole TEAM's talking about it! The BOSS's own kid, beating MR. TOMAS!",
     "…Uh, the BOSS said not to let you through. Sorry, kid!"],
    ["Urrrgh… I should've ducked into our HIDEOUT right away…"])

# ---------------- Weather Institute (Aqua, after Shana's reveal) ----------------
grunt("Route119_WeatherInstitute_1F", "1",
    ["You're the BOSS's kid, right? She showed us a picture once.",
     "She sent us here for the weather research. You quit meddling!"],
    None,
    ["Our BOSS doesn't say much. She never has to.",
     "When she goes quiet, everyone listens. …You'd know that better than me."])
grunt("Route119_WeatherInstitute_1F", "4",
    ["Huh? What's a kid doing… Wait. Oh no. It's HER kid."],
    None,
    ["If MS. TRACEY finds out I lost to you, she'll never let me hear the end of it…",
     "That woman is LOUD."])
grunt("Route119_WeatherInstitute_2F", "2",
    ["The INSTITUTE made a POKéMON that can change the weather. The BOSS wants it!",
     "Not even her kid is going to stop us!"],
    None,
    ["The BOSS told us your name before this mission.",
     "She said, “If you see {PLAYER}, be gentle.” …Guess you didn't need it."])
grunt("Route119_WeatherInstitute_2F", "3",
    ["We're TEAM AQUA! We go wherever the BOSS needs us!"],
    None,
    ["You've got her eyes, you know. That same calm, stubborn look."])
grunt("Route119_WeatherInstitute_2F", "5",
    ["Don't tell me you're here for the weather POKéMON, too?",
     "Go home, kid! Your mom's worried sick!"],
    None,
    ["What we really want isn't here, anyway… Ihihihi…",
     "…She really does worry about you, though."])

# ---------------- Mt. Pyre summit (Aqua) ----------------
grunt("MtPyre_Summit", "1",
    ["No! TEAM MAGMA got here ahead of us! Your dad's lot is FAST!"],
    ["I thought you were a MAGMA coming back!"],
    ["Strong AND stubborn. You really are both of theirs."])
grunt("MtPyre_Summit", "2",
    ["The BOSS made every one of us promise:",
     "if her kid shows up, nobody goes too hard.",
     "…I'm going a LITTLE hard!"],
    ["I went a little hard… and still lost."],
    ["Don't tell the BOSS I went hard on you. Please."])
grunt("MtPyre_Summit", "3",
    ["We saw you at MT. CHIMNEY. You're QUOC's kid… AND the BOSS's?",
     "Man, what's dinner like at your house?"],
    ["Keep TEAM MAGMA busy instead!"],
    ["Heh, doesn't matter! We bought her some time!",
     "The BOSS should have the ORB by now."])
grunt("MtPyre_Summit", "4",
    ["Want to join TEAM AQUA? The BOSS would never allow it.",
     "She wants you as far from all this as possible."],
    ["You don't need to join. You're basically family."],
    ["We've got a great crew. The BOSS is quiet, MS. TRACEY is loud.",
     "Somehow it works."])

# ---------------- Magma Hideout (Magma) ----------------
grunt("MagmaHideout_1F", "1",
    ["I'm always late to roll call, so I always get this corner.",
     "…Hey! You're the BOSS's kid! He's going to be SO mad you got in!"],
    None,
    ["The BOSS is tough on everyone. Says it's because he cares.",
     "Probably tougher on you, huh?"])
grunt("MagmaHideout_1F", "2",
    ["Our leader told us to dig into MT. CHIMNEY, and we found something huge!",
     "I'll tell you if you beat me! …Wait, the BOSS said not to tell YOU anything."],
    None,
    ["I'm not telling. You'll find out when you get there.",
     "Your dad likes his surprises. Must run in the family."])
grunt("MagmaHideout_2F_1R", "14",
    ["You're not in uniform… Wait. That face. You're the BOSS's kid!",
     "He said if you showed up, we'd better not lose. Battle me!"],
    ["Aiyiyi… He's going to hear about this…"],
    ["Between you and me… he keeps a photo of you on his desk.",
     "Don't you dare tell him I said that."])
grunt("MagmaHideout_2F_1R", "3",
    ["Hold it! You think I'll just let the BOSS's kid waltz by?"],
    None,
    ["Maybe I should've just let you go. You were going to anyway."])
grunt("MagmaHideout_2F_1R", "4",
    ["Ahah! An intruder! …An intruder who looks just like the BOSS."],
    None,
    ["Same eyebrows. Same scowl. It's kind of creepy."])
grunt("MagmaHideout_2F_1R", "5",
    ["Oh, oh! It's the kid everyone's talking about!"],
    None,
    ["MR. TOMAS says he's known the BOSS for twenty years.",
     "Says he used to see you running around the old office."])
grunt("MagmaHideout_2F_2R", "15",
    ["I don't have a bone to pick with you. I'm just following your dad's orders!"],
    None,
    ["We dug up something beyond belief! And we got the BLUE ORB!",
     "All that's left is for your dad to… Fwahahaha!"])
grunt("MagmaHideout_2F_2R", "6",
    ["I can't stand heat. Maybe I should've joined your mom's team instead…"],
    None,
    ["Don't you get lonely for the sea, down here?",
     "…Don't you get lonely for your folks? They're never home, are they?"])
grunt("MagmaHideout_2F_2R", "7",
    ["You can hear tremors here sometimes. Could it be GROU… Whoops! Never mind!"],
    ["You're a fiery battler. Just like your dad!"],
    ["You won this time, but your dad's goal is about to be reached!"])
grunt("MagmaHideout_2F_2R", "8",
    ["One of our guys lost his MAGMA EMBLEM… Was it you who found it?",
     "Of course it was. The BOSS said you'd find a way in."],
    None,
    ["He said it like he was mad. But he was kind of smiling."])
grunt("MagmaHideout_3F_1R", "9",
    ["What did I do to deserve this guard post? My left ear is burning up!"],
    None,
    ["The BOSS has worked out here with MR. TOMAS since before TEAM MAGMA existed.",
     "Back then it was just a business. Now look at it."])
grunt("MagmaHideout_3F_1R", "16",
    ["We joined to help our leader achieve his vision.",
     "I don't care if you're his kid. No one interferes with us!"],
    ["You're not to be trusted at all!"],
    ["Listen. TEAM MAGMA is right!",
     "Don't listen to your mom's team. Don't believe their lies!"])
grunt("MagmaHideout_3F_2R", "10",
    ["I understand everything our leader says. But you know what?",
     "Digging up an ancient POKéMON, stealing a METEORITE…",
     "and now fighting his own kid? I think we've gone too far."],
    None,
    ["Losing to you cleared my mind.",
     "Next time I see the BOSS, I'm going to ask him what we're really doing.",
     "…Maybe you should ask him, too."])
grunt("MagmaHideout_4F", "11",
    ["I want to see GROUDON, but they won't even let me see its tail!",
     "Oh, no! I blabbed about GROUDON! To the BOSS's kid, no less!"],
    None,
    ["I wonder if GROUDON even has a tail?"])
grunt("MagmaHideout_4F", "12",
    ["Fuhahaha! Soon! Very soon! Our grand objective will be achieved!"],
    None,
    ["BOSS! Your kid is headed your way!"])
grunt("MagmaHideout_4F", "13",
    ["You're not finished yet! Not even family gets by me easily!"],
    None,
    ["C-come on, one more match…"])

# ---------------- Aqua Hideout (Aqua) ----------------
grunt("AquaHideout_1F", "1",
    ["Ayiyiyi! Suspicious character spotted! …Wait, is that the BOSS's kid?!"],
    None,
    ["I took the loss for the TEAM. The BOSS will understand.",
     "She always understands. It's honestly a little scary."])
grunt("AquaHideout_B1F", "2",
    ["If you want our HIDEOUT's secret, you have to beat me!"],
    None,
    ["Our secret? There's a submarine at the far end!",
     "But by now, she's already gone… Kekekeke…"])
grunt("AquaHideout_B1F", "3",
    ["Fuel loaded A-OK! Snacks loaded A-OK!",
     "Nothing left to do but stall the BOSS's kid!"],
    None,
    ["My mission was just to hold you up.",
     "The BOSS said, “Slow {PLAYER} down. Don't hurt {PLAYER}.”"])
grunt("AquaHideout_B1F", "5",
    ["Yawn… Guard duty bores me. I'll take you on."],
    None,
    ["MS. TRACEY and the BOSS have been friends since forever.",
     "TRACEY does all the yelling. The BOSS does all the thinking."])
grunt("AquaHideout_B1F", "7",
    ["Hey! Which is cooler? TEAM AQUA's uniform, or your dad's?"],
    None,
    ["Did your parents really meet at work? That's what MS. TRACEY says.",
     "And now look at them. Two TEAMS, one family."])
grunt("AquaHideout_B2F", "4",
    ["Wahahah, I got tired of waiting! You owe me a battle!"],
    None,
    ["BOSS… Is this good enough? …No. She'd say I tried my best."])
grunt("AquaHideout_B2F", "6",
    ["Warp panels, the HIDEOUT's pride and joy!",
     "Fluster the enemy, then lower the boom! That's the plan!"],
    ["You're not tired at all?! Just like her!"],
    ["I can't remember where I put the MASTER BALL…",
     "MS. TRACEY's going to shout at me. Loudly."])
grunt("AquaHideout_B2F", "8",
    ["When I joined TEAM AQUA, the first thing I learned was the warp panels.",
     "The second thing: never talk about the BOSS's kid in front of her."],
    None,
    ["She gets this look. Like she misses something."])

# ---------------- Mossdeep Space Center (Magma, Quoc's last stand) ----------------
grunt("MossdeepCity_SpaceCenter_1F", "3",
    ["As promised, we've come for the rocket fuel!"],
    ["Ran out of fuel…"],
    ["Both of the BOSS's kids here? This is a family feud now!"])
grunt("MossdeepCity_SpaceCenter_1F", "1",
    ["We gave you fair warning! There's nothing sneaky about us!"],
    None,
    ["Your dad doesn't sleep anymore, you know.",
     "Ever since GROUDON got away, he just keeps pushing."])
grunt("MossdeepCity_SpaceCenter_1F", "4",
    ["We're taking every last drop of rocket fuel!"],
    None,
    ["What's it for? Ask your dad! He's upstairs!",
     "…He might actually listen to you. He never listens to us."])
grunt("MossdeepCity_SpaceCenter_1F", "2",
    ["Our leader said no one gets past me! …Not even you!"],
    None,
    ["Tell your dad I never abandoned my post.",
     "And… tell him to come home sometime. You both look tired."])
grunt("MossdeepCity_SpaceCenter_2F", "5",
    ["The BOSS's kid, all the way up here? Okay, I'll go first!"],
    None,
    ["Are we even helping him anymore? Or just helping him dig deeper?"])
grunt("MossdeepCity_SpaceCenter_2F", "6",
    ["It's too soon to relax! I'm up next!"],
    None,
    ["MR. TOMAS says the BOSS used to laugh a lot. Back in the old days."])
grunt("MossdeepCity_SpaceCenter_2F", "7",
    ["Bet you want a break. Not happening!"],
    None,
    ["Three of us, beaten by two kids. The BOSS's kids.",
     "…Honestly? I think he'd be proud."])

# ---------------- Seafloor Cavern (Aqua, Shana's last stand) ----------------
grunt("SeafloorCavern_Room1", "1",
    ["We don't need a kid around here! Go on home already!",
     "…The BOSS told me to say that. Word for word."],
    None,
    ["She really doesn't want you to see this."])
grunt("SeafloorCavern_Room1", "2",
    ["That submarine is tiny inside. I'm sore all over!"],
    None,
    ["The BOSS sat in the corner of the sub the whole ride.",
     "Didn't say a word. Just held that ORB."])
grunt("SeafloorCavern_Room3", "5",
    ["For our dream to come true, we need the power of POKéMON.",
     "But you keep using that power to stop us! Even her own kid!"],
    None,
    ["We never question the BOSS. But you do. Every single time.",
     "Maybe that's what she needed all along."])
grunt("SeafloorCavern_Room4", "3",
    ["Who are you? …Oh. Oh no. The BOSS is going to be upset."],
    None,
    ["I can't find the way out! I'm not afraid. Don't get me wrong!"])
grunt("SeafloorCavern_Room4", "4",
    ["Where do you think you're going? She's not ready to see you!"],
    None,
    ["Go easy on her. Whatever happens in there…",
     "She did all of this thinking of you."])

# ---------------- Admins' history ----------------
def m(name):
    return "data/maps/%s/scripts.inc" % name

# Tracey at the Weather Institute: Shana's long-time friend, loud and eccentric, knew you as a baby.
F = m("Route119_WeatherInstitute_2F"); P = "Route119_WeatherInstitute_2F_Text_"
swap(F, P + "ShellyIntro", [
    "Ahahahaha! Look at you! LOOK AT YOU! Last time I saw you, you were in diapers!",
    "It's your AUNTIE TRACEY! Your mother and I go back forever!",
    "She told us to send you home if we ever saw you…",
    "…but I think I'll send you home crying instead, kiddy!"])
swap(F, P + "ShellyPostBattle", [
    "Your mother never says it out loud, you know. She never did.",
    "That's what she has me for! Ahahaha!",
    "…Go home, kiddy. She has enough to worry about."])

# Tomas in the Magma Hideout: Quoc's business partner for twenty years; finally places the face.
F = m("MagmaHideout_4F"); P = "MagmaHideout_4F_Text_"
swap(F, P + "TabithaIntro", [
    "Hehehe! I should've known it at METEOR FALLS.",
    "Last time I saw you, you were THIS tall, chewing on your dad's business cards.",
    "Twenty years I've worked with that man. He talks about you more than you'd think.",
    "Up ahead, GROUDON is sleeping! The BOSS went to it just seconds ago! Hehehe!"])
print("Rewrote the grunt lines and the admins' history.")
