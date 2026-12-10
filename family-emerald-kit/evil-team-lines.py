# Team Magma / Team Aqua scenes, rewritten around the family story.
# SHANA (Aqua, mom): worried and protective at first, then proud, a little sad as her plans fall apart.
# QUOC (Magma, dad): annoyed that his kid is meddling and wants to show who runs the house. It builds
#   until his last defeat at the Space Center, where he laughs, admits he was a fool, and his pride shows.
# Admins: TOMAS (Magma) and TRACEY (Aqua, the only Aqua admin; she takes Matt's Aqua Hideout fight too)
# know you're the boss's kid.
# Also fixes Aqua grunts who still call SHANA "he".
# Run from the pokeemerald-expansion folder, after rename-cast.sh and update-teams-caps-reveal.py:
#   python3 /path/to/evil-team-lines.py
import re

W = 34  # max characters per text line

def width(t):
    return len(re.sub(r"\{PLAYER\}", "XXXXXXX", re.sub(r"\{(?!PLAYER)[A-Z_]+\}", "", t)))

def wrap(boxes):
    """boxes: list of strings, one per text box. Wraps words into GBA lines."""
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
            last_line = li == len(lines) - 1
            if not last_line:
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

def m(name):
    return "data/maps/%s/scripts.inc" % name

# ---------------- 2. Meteor Falls (Shana: worried) ----------------
F = m("MeteorFalls_1F_1R"); P = "MeteorFalls_1F_1R_Text_"
swap(F, P + "ArchieYesNoTellingWhatMagmaWillDo", [
    "SHANA: Yes… We have to hurry.",
    "There's no telling what TEAM MAGMA will do at MT. CHIMNEY…",
    "…or who's leading them."])
swap(F, P + "ArchieFarewell", [
    "SHANA: {PLAYER}… Please, go home.",
    "TEAM MAGMA is dangerous. I don't want you mixed up in this.",
    "…Be careful, sweetie."])

# ---------------- 3. Mt. Chimney (Quoc: annoyed) ----------------
F = m("MtChimney"); P = "MtChimney_Text_"
swap(F, P + "TabithaIntro", [
    "Hehehe! A kid, all the way up here?",
    "You're too late! I already delivered the METEORITE to the BOSS!"])
swap(F, P + "TabithaDefeat", [
    "Hehehe… Even though I've lost…",
    "If the BOSS awakens that thing…"])
swap(F, P + "MaxieDefeat", [
    "What?!",
    "Beaten… by my own kid?!",
    "Who taught you that?! …Don't answer that."])
swap(F, P + "MaxieYouHaventSeenLastOfMagma", [
    "QUOC: …Enough. I'll back off. This time.",
    "But understand this, {PLAYER}. I'm still the head of this family.",
    "You don't get to tell your old man how to run his business.",
    "Even without the METEORITE, once we have that ORB…",
    "Now go home. And eat something. You look skinny."])

# ---------------- 4. Weather Institute (Tracey) ----------------
F = m("Route119_WeatherInstitute_2F"); P = "Route119_WeatherInstitute_2F_Text_"
swap(F, P + "ShellyIntro", [
    "Ahahahaha! So YOU'RE the eldest the BOSS keeps worrying about!",
    "She told us to send you home if we ever saw you.",
    "…I think I'll send you home crying instead, kiddy!"])
swap(F, P + "ShellyDefeat", [
    "Ahahahaha! You're disgustingly strong! Just like your mother!"])
swap(F, P + "ShellyPostBattle", [
    "It's bad enough having TEAM MAGMA blunder about, but now there's you!",
    "Go home, kiddy. Your mother has enough to worry about."])

# ---------------- 5. Mt. Pyre summit ----------------
F = m("MtPyre_Summit"); P = "MtPyre_Summit_Text_"
swap(F, P + "ArchieWeGotTheOrbLetsGo", [
    "SHANA: {PLAYER}… You're still following us.",
    "Your father got ahead of us, but we got what we came for.",
    "The RED ORB… It's mine now.",
    "I'm doing this for a better world, {PLAYER}. For you.",
    "…Okay, TEAM! We're pulling out!"])
swap(F, P + "MaxieSilence", [
    "QUOC: {PLAYER}…",
    "… … … … … …",
    "…Stop following me. You're grounded."])

# ---------------- 6. Magma Hideout (Quoc: more annoyed) ----------------
F = m("MagmaHideout_4F"); P = "MagmaHideout_4F_Text_"
swap(F, P + "TabithaIntro", [
    "Hehehe! So you're the BOSS's kid!",
    "Funny… He never talks about you.",
    "Up ahead, GROUDON is sleeping! The BOSS went to it just seconds ago!",
    "It's going to awaken real soon! Hehe! Hehehe!"])
swap(F, P + "TabithaDefeat", [
    "Taken down again… Hehe… Must run in the family…"])
swap(F, P + "MaxieOhItWasYou", [
    "QUOC: {PLAYER}! Of course it's you.",
    "Poking around where you don't belong… Just like your mother.",
    "You pulled some cheap stunt, didn't you?",
    "Time I reminded you who's in charge of this house!"])
swap(F, P + "MaxieDefeat", [
    "Again?!",
    "Where did you learn to battle like this?! …Did you teach your brothers this too?"])
swap(F, P + "MaxieImGoingAfterGroudon", [
    "QUOC: There must be a reason GROUDON fled…",
    "That's what you're trying to say, isn't it?",
    "… … … … … …",
    "Hmph. You think I didn't know that?",
    "Don't lecture me, {PLAYER}. I changed your diapers.",
    "I'm going after GROUDON. Stay out of my way!"])

# ---------------- 7. Slateport Harbor (Shana) ----------------
swap(m("SlateportCity_Harbor"), "SlateportCity_Harbor_Text_ArchieYouAgainHideoutInLilycove", [
    "SHANA: {PLAYER}?! Not you again…",
    "You tracked us all the way here… You always were stubborn.",
    "But no one can stop us now. Not even you.",
    "Please, sweetie. Go home.",
    "…Or will you follow me back to our HIDEOUT in LILYCOVE, too?"])

# ---------------- 8. Aqua Hideout (Tracey, in Matt's place) ----------------
# Matt is gone. Tracey takes his fight: female sprite, trainer pic and name.
F = m("AquaHideout_B2F"); P = "AquaHideout_B2F_Text_"
j = "data/maps/AquaHideout_B2F/map.json"
t = open(j, encoding="utf-8").read()
o = '"local_id": "LOCALID_AQUA_HIDEOUT_MATT",\n      "graphics_id": "OBJ_EVENT_GFX_AQUA_MEMBER_M"'
assert t.count(o) == 1, "Matt's object not found"
open(j, "w", encoding="utf-8").write(t.replace(o, o.replace("AQUA_MEMBER_M", "AQUA_MEMBER_F")))
tp = "src/data/trainers.party"
t = open(tp, encoding="utf-8").read()
blk = re.search(r"=== TRAINER_MATT ===\n(?:[^\n]+\n)+", t).group(0)
nb = re.sub(r"^Name: .*$", "Name: TRACEY", blk, flags=re.M)
nb = nb.replace("Pic: Aqua Admin M", "Pic: Aqua Admin F").replace("Gender: Male", "Gender: Female")
assert nb != blk
open(tp, "w", encoding="utf-8").write(t.replace(blk, nb))
swap(F, P + "MattIntro", [
    "Ahahahaha! You again, kiddy?",
    "You really are the BOSS's child. Stubborn as anything!",
    "I lost to you at the WEATHER INSTITUTE. It won't happen twice!"])
swap(F, P + "MattDefeat", ["Ahahahaha! …Ugh. It happened twice."])
swap(F, P + "OurBossGotThroughHisPreparations", [
    "Ahahahaha!",
    "While I was toying with you, our BOSS got through her preparations!"])
swap(F, P + "MattPostBattle", [
    "Ahahahaha! Our BOSS has already gone to some cave under the sea!",
    "If you're chasing her, search the big, wide sea beyond LILYCOVE.",
    "…Go easy on her, kiddy. She worries about you more than you know."])

# ---------------- 9. Mossdeep Space Center (Quoc's last fight) ----------------
# Kip, your brother, is your partner here, so Quoc is facing both of his kids.
F = m("MossdeepCity_SpaceCenter_2F"); P = "MossdeepCity_SpaceCenter_2F_Text_"
swap(F, P + "MaxieDontInterfere", [
    "QUOC: You again?! Is there anywhere I can go without you?! Out of my way!"])
swap(F, P + "MaxieUseFuelToEruptVolcano", [
    "QUOC: Fine. Since you're so curious, I'll explain.",
    "We're going to jettison this fuel into MT. CHIMNEY!",
    "With GROUDON gone, I have no need for that slag heap of a mountain!",
    "And this time, you'll stay out of it! Your brother too!"])
swap(F, "MossdeepCity_SpaceCenter_Text_TabithaDefeat", [
    "Both of the BOSS's kids?! That's not fair…"])
swap(F, P + "MaxieWeFailedIsAquaAlsoMisguided", [
    "QUOC: … … … … … …",
    "Beaten. Again. By my own kids.",
    "…Heh. Heh heh…",
    "Hahahaha! Look at this little…",
    "All this time, I thought I had to show you who was in charge.",
    "A volcano… GROUDON… The whole world reshaped by my hand…",
    "And I couldn't even see what was right in front of me.",
    "What a fool I've been.",
    "{PLAYER}. You've grown strong. Stronger than your old man.",
    "Hahaha! I knew you were a CHINESE MONKEY!",
    "…I'm proud of you, kid."])
swap(F, P + "MaxieWeWillGiveUp", [
    "QUOC: All right, all right. We'll give up on the fuel.",
    "If I was this wrong… your mother might be, too. Don't tell her I said that.",
    "There are more important things I need to look into…"])

# Kip (your brother) in Steven's slot at the Space Center. Blunt, rough and tumble, calls you CHINESE.
swap(m("MossdeepCity_SpaceCenter_1F"), "MossdeepCity_SpaceCenter_1F_Text_StevenMagmaCantBeAllowedToTakeFuel", [
    "KIP: Yo, CHINESE! You see that notice?",
    "TEAM MAGMA's coming for the rocket fuel. …Yeah. Dad's crew.",
    "I'm not letting that CHINESE blow anything up. I'll stand guard here.",
    "Go check out the town or whatever. I got this."])
swap(F, P + "StevenWhyStealRocketFuel", [
    "KIP: MONKEY, why do you even need rocket fuel?"])
swap(F, P + "StevenAreYouReadyToBattle", [
    "KIP: CHINESE! About time!",
    "You and me. Let's knock some sense into the old man! Ready?"])
swap(F, P + "StevenHurryGetReadyQuickly", [
    "KIP: Then hurry up! I can't hold him off forever!"])
swap(F, P + "StevenThankYouComeSeeMeAtHome", [
    "KIP: Hah! Did you see his face?!",
    "…Hey. Good job, CHINESE. Seriously.",
    "Oh, and TATE's got a hideout right here on the island. He wants you to swing by.",
    "Go on. I'll keep an eye on Dad."])

# ---------------- 10. Seafloor Cavern (Tracey, then Shana: proud) ----------------
F = m("SeafloorCavern_Room3"); P = "SeafloorCavern_Room3_Text_"
swap(F, P + "ShellyIntro", [
    "Ahahahaha! You got here without a submarine? What a child!",
    "The BOSS would be so proud… if she weren't so worried.",
    "And I still owe you for the WEATHER INSTITUTE and our HIDEOUT!",
    "Resign yourself to a little pain!"])
swap(F, P + "ShellyPostBattle", [
    "Ahahahaha! You're so darn strong. Too bad you're not one of us.",
    "Go on. Your mother's waiting… even if she won't say it."])

F = m("SeafloorCavern_Room9"); P = "SeafloorCavern_Room9_Text_"
swap(F, P + "ArchieHoldItRightThere", ["SHANA: {PLAYER}… Stop right there."])
swap(F, P + "ArchieSoItWasYou", ["SHANA: …Of course it's you. It was always going to be you."])
swap(F, P + "ArchieBeholdKyogre", [
    "SHANA: Look, {PLAYER}. Isn't it beautiful?",
    "The ancient POKéMON KYOGRE…",
    "I've waited so long for this day."])
swap(F, P + "ArchieYouMustDisappear", [
    "SHANA: You came all this way… You're so much stronger than I knew.",
    "But I can't let you stop me now.",
    "I'm sorry, sweetie. I have to do this!"])
swap(F, P + "ArchieDefeat", ["…I lost.", "To my own child…"])
swap(F, P + "ArchieWithThisRedOrb", [
    "SHANA: Look at you…",
    "When did you grow up so much?",
    "I'm proud of you, {PLAYER}. Truly.",
    "But I still have this. With the RED ORB, KYOGRE will…"])
swap(F, P + "MaxieWhatHaveYouWrought", [
    "QUOC: SHANA! What have you done?",
    "You've awoken KYOGRE, haven't you?",
    "If this downpour doesn't stop, the land will drown beneath the sea…"])
swap(F, P + "ArchieDontGetAllHighAndMighty", [
    "SHANA: D-don't you lecture me! Wasn't it YOU who angered GROUDON?",
    "As long as I have the RED ORB, I can control KYOGRE…",
    "I should be able to…"])
swap(F, P + "MaxieWeDontHaveTimeToArgue", [
    "QUOC: We don't have time to argue! Go outside and see for yourself!",
    "Is this the world we wanted for our child?"])
swap(F, P + "MaxieComeOnPlayer", [
    "QUOC: {PLAYER}, come on! You're getting out of here too. Dad's orders!"])

# ---------------- 11. Route 128 (both parents) ----------------
F = m("Route128"); P = "Route128_Text_"
swap(F, P + "ArchieIOnlyWanted", [
    "I… I only wanted a better world for you…",
    "…But you never needed me to make one, did you?"])
swap(F, P + "MaxieDoYouUnderstandNow", [
    "QUOC: See, SHANA? We were both fools. …Me a little more than you.",
    "We have to hurry, before this gets completely out of control!"])
swap(F, P + "MaxieResposibilityFallsToArchieAndMe", [
    "QUOC: {PLAYER}, don't say anything. I know, I know.",
    "This mess is ours. Your mother's and mine.",
    "We can't just stand around and watch.",
    "Cleaning this up falls to us… not to you. …For once."])

# 12. Sootopolis: Birch's line about your parents is in sootopolis-birch-ariz.py.

# ---------------- Aqua grunts: SHANA is "she" ----------------
def pronouns(path, label):
    s = open(path, encoding="utf-8").read()
    pat = re.compile(r"(^" + label + r":\n(?:\t\.string .*\n)+)", re.M)
    blk = pat.search(s).group(1)
    new = blk
    for a, b in [(r"\bHe's\b", "She's"), (r"\bhe\b", "she"), (r"\bHe\b", "She"), (r"\bhis\b", "her"), (r"\bhim\b", "her")]:
        new = re.sub(a, b, new)
    assert new != blk, label + ": nothing to change"
    open(path, "w", encoding="utf-8").write(s.replace(blk, new))

for lab in ["OurBossIsSnatchingSomething", "BossWentToJackASubmarine", "BossIsOnRoute122", "BossIsInSlateportCity"]:
    pronouns(m("AquaHideout_1F"), "AquaHideout_1F_Text_" + lab)
pronouns(m("MtPyre_Summit"), "MtPyre_Summit_Text_Grunt3PostBattle")
pronouns(m("Route119_WeatherInstitute_1F"), "Route119_WeatherInstitute_1F_Text_Grunt1Intro")
pronouns(m("Route119_WeatherInstitute_1F"), "Route119_WeatherInstitute_1F_Text_Grunt1PostBattle")

print("Rewrote the Team Magma and Team Aqua scenes.")
