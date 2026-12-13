# Emotion quotes woven into everyday NPCs (Heston 2026-12-02).
# After each rival fight, 6-8 NPCs who had untouched vanilla text keep their original line and weave in a
# quote about the emotion the rival just showed. The quote's source is in the comment; in game it's
# just "an old saying" or the NPC's own words, since those people don't exist in HOENN.
# Windows (from one rival fight to the next): 1 Adventure Rt 103 -> 2 Gluttony Rt 104/Rustboro ->
# 3 Sadness Rt 110 -> 4 Envy Mauville -> 5 Anger Rt 119 -> 6 Isolation Lilycove -> 7 Ambition Victory Road.
# Only plain talk-to NPCs (no items, no questions, no {STR_VAR}); Victory Road uses trainers' after-battle lines.
# Run from the pokeemerald-expansion folder, after world-npc-lines.py and before balance-fixes.py:
#   python3 /path/to/emotion-quotes.py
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

def say(mapname, short, boxes):
    path = "data/maps/%s/scripts.inc" % mapname
    label = "%s_Text_%s" % (mapname, short)
    s = open(path, encoding="utf-8").read()
    pat = re.compile(r"^" + label + r":\n(?:\t\.string .*\n)+", re.M)
    assert len(pat.findall(s)) == 1, label + " not found exactly once"
    body = wrap(boxes)
    s = pat.sub(lambda m: label + ":\n" + "".join('\t.string "%s"\n' % l for l in body), s)
    open(path, "w", encoding="utf-8").write(s)

# =============== 1. ADVENTURE (after Rt 103): Oldale, Rt 102, Petalburg, Rt 104 south, Petalburg Woods ===============
say("OldaleTown_PokemonCenter_1F", "PokemonCentersAreGreat", [   # Lao Tzu
    "POKéMON CENTERS are great!",
    "You can use their services as much as you like, and it's all for free. You never have to worry!",
    "A journey of a thousand miles begins with a single step. And a free heal!"])
say("OldaleTown_Mart", "RestoreHPWithPotion", [   # Tolkien
    "If a POKéMON gets hurt and loses its HP and faints, it won't be able to battle.",
    "To prevent your POKéMON from fainting, restore its HP with a POTION.",
    "My grandpa used to say, “It's a dangerous business, going out your door.”",
    "That's why I never leave without POTIONS!"])
say("Route102", "CatchWholeBunchOfPokemon", [   # Helen Keller
    "I'm going to catch a whole bunch of POKéMON!",
    "Life is either a daring adventure or nothing at all! I read that somewhere!"])
say("PetalburgCity_House1", "GoOnAdventure", [   # attributed to Mark Twain
    "Sigh…",
    "I wish I could go on an adventure with some POKéMON…",
    "Crawl through some damp grass… Climb rocky, rugged mountains…",
    "Cross the raging seas… Wander about in dark caves…",
    "And, sometimes, even get a little homesick…",
    "They say in twenty years, you'll regret the things you didn't do more than the things you did.",
    "It must be fabulous to travel!"])
say("PetalburgCity_Mart", "WeakWillGrowStronger", [   # Tolkien
    "Even if a POKéMON is weak now, it will grow stronger.",
    "The most important thing is love! Love for your POKéMON!",
    "Not all those who wander are lost. Some of them are just getting stronger!"])
say("Route104", "BrineyLivesInSeasideCottage", [   # attributed to Augustine
    "That seaside cottage is where MR. BRINEY lives.",
    "He was once a mighty sailor who never feared the sea, however stormy.",
    "He always says, “The world is a book, and those who don't travel read only one page.”"])
say("PetalburgWoods", "HiddenItemsExplanation", [   # Amelia Earhart
    "Sometimes, there are things on the ground even if you can't see them.",
    "That's why I always check where I'm walking.",
    "Adventure is worthwhile in itself. But so is not tripping over things."])
say("Route102", "ImNotVeryTall", [   # Robert Frost
    "I'm…not very tall, so I sink right into tall grass.",
    "The grass goes up my nose and… Fwafwafwafwafwa…",
    "Fwatchoo!",
    "Two roads diverged in a wood, and I… took the one with the tallest grass."])

# =============== 2. GLUTTONY (after Rt 104 / Rustboro): Rustboro, Dewford, Rt 109, Slateport ===============
say("RustboroCity_Flat1_2F", "ComingUpWithMealsIsHard", [   # attributed to Socrates
    "Oh, it's so hard every day…",
    "What's hard? You need to ask?",
    "It's trying to figure out what to make for meals every day.",
    "It really isn't easy coming up with meals every day.",
    "My mother always said, “Eat to live. Don't live to eat.” Easy for her to say!"])
say("RustboroCity_Mart", "ShouldBuySuperPotionsInstead", [   # Epictetus
    "My POKéMON evolved. It has a lot of HP now.",
    "I should buy SUPER POTIONS for it instead of ordinary POTIONS.",
    "…Just enough of them, though. Wealth isn't having a lot. It's needing a little."])
say("RustboroCity_PokemonSchool", "AlwaysWantedSeedot", [   # Socrates (attributed)
    "I always wanted a SEEDOT, and I'm finally getting one!",
    "TEACHER says if you're never happy with what you have, you won't be happy with what you get.",
    "But I'll be happy! It's a SEEDOT!"])
say("DewfordTown_House1", "LotToBeSaidForLivingOnIsland", [   # Pirkei Avot
    "There's a lot to be said for living on a small island like this in harmony with POKéMON and the family.",
    "Who is rich? The one who is happy with what they have."])
say("Route109", "ZigzagoonPicksUpLitter", [   # attributed to Gandhi
    "The water around these parts is clean.",
    "But I get my ZIGZAGOON to pick up litter from the shoreline at times.",
    "Dirty water becomes rain and joins our rivers, which we drink from…",
    "If we pollute the sea, it all comes back to haunt us eventually.",
    "The world has enough for everyone's need. Just not for everyone's greed."])
say("SlateportCity", "BuyTooMuch", [   # proverb, Thomas Malory
    "Whenever I visit here, I get carried away and buy too much.",
    "Enough is as good as a feast, they say. I've never once had enough."])
say("SlateportCity_Mart", "SomeItemsOnlyAtMart", [   # Okinawan saying, hara hachi bu
    "The MARKET does have some interesting merchandise.",
    "But there are some items you can only get at a POKéMON MART.",
    "My grandma's rule for shopping and dinner: stop when you're eight-tenths full."])
say("SlateportCity_BattleTentLobby", "NiceIfMoreSelection", [   # proverb
    "Wouldn't it be nice if they had more of a selection?",
    "…Then again, the more you have, the more you want. Maybe this is plenty."])

# =============== 3. SADNESS (after Rt 110): Rt 110 and the east side of Rt 103 ===============
say("Route110", "RideBikeAtFullSpeed", [   # proverb
    "Wouldn't it be great to ride a BIKE at full speed on CYCLING ROAD?",
    "When I'm down, I ride. It doesn't fix anything. But this too shall pass."])
say("Route110", "HairStreamsBehindMe", [   # Longfellow
    "How do you like the way my raven-colored hair streams behind me?",
    "I grew my hair out just for that.",
    "Into each life some rain must fall. At least my hair looks good in the wind."])
say("Route110", "TwoRoads", [   # Thomas Fuller
    "The two roads, one above, one below…",
    "A road each for people and POKéMON. Perhaps that is right and fair.",
    "The low road is darker. But the darkest hour is just before the dawn."])
say("Route110", "WhichShouldIChoose", [   # Victor Hugo
    "Which should I choose?",
    "Make a beeline for MAUVILLE on CYCLING ROAD, or take the low road and look for POKéMON?",
    "Even the darkest night will end, and the sun will rise. I'll go whichever way gets me there."])
say("Route110", "BikeTechniques", [   # Queen Elizabeth II
    "Learning techniques will make BIKE riding even more fun.",
    "There are some places that you can reach only by using a BIKE technique.",
    "My old riding partner taught me those. I miss him.",
    "Grief is the price we pay for love. I'd pay it again."])
say("Route103", "ShouldHaveBroughtPotion", [   # Helen Keller
    "My POKéMON is staggeringly tired… I should have brought a POTION…",
    "…What we've loved deeply, we never really lose. It becomes part of us.",
    "Sorry. That's what my mom said when my first POKéMON left. I think about it a lot."])
say("Route103", "ShortcutToOldale", [   # attributed to Voltaire
    "If you cross the sea from here, it'll be a shortcut to OLDALE TOWN.",
    "Fufufu, that's useful, isn't it?",
    "They say tears are the silent language of grief. The sea must have a lot to say."])

# =============== 4. ENVY (after Mauville): Mauville, Verdanturf, Fallarbor, Lavaridge ===============
say("MauvilleCity_GameCorner", "RouletteOnlyLuck", [   # Harold Coffin
    "This ROULETTE thing… It's rather demanding.",
    "Win or lose, it's only by luck.",
    "Envy is counting the other fellow's blessings instead of your own. Same with his COINS."])
say("MauvilleCity_Mart", "DecisionsDetermineBattle", [   # attributed to Theodore Roosevelt
    "Use a certain move, or use an item instead…",
    "The TRAINER's decisions determine how battles turn out, I think.",
    "Not the other TRAINER's team. Comparison is the thief of joy."])
say("VerdanturfTown_House", "TrainersGatherAtPokemonLeague", [   # Jon Acuff
    "Far away, deep in EVER GRANDE CITY, is the POKéMON LEAGUE.",
    "The TRAINERS who gather there are all frighteningly well skilled.",
    "Don't compare your beginning to someone else's middle, though. They started somewhere, too."])
say("VerdanturfTown_WandasHouse", "CanSeeGirlfriendEveryDay", [   # Romans 12:15
    "Thanks to you, I can see my girlfriend every day. Happy? You bet I am!",
    "Rejoice with those who rejoice, they say. Thanks for being happy for me!"])
say("FallarborTown_Mart", "DecidingSkittyEvolve", [   # attributed to Oscar Wilde
    "I'm having a hard time deciding if I should make my SKITTY evolve or not.",
    "I only have to use this MOON STONE, but it's so hard to decide…",
    "If I make it evolve, it will become much stronger.",
    "But it will look so different, too.",
    "My friend's DELCATTY is gorgeous… But be yourself. Everyone else is already taken."])
say("FallarborTown_BattleTentLobby", "MakeThinkImJustKid", [   # Emerson
    "Fufufufufu.",
    "I'm going to make everyone think I'm just a kid and let them play down.",
    "Then, I'll shock them and grab the title!",
    "Envy is ignorance. Imitation is suicide. I'm doing it MY way!"])
say("LavaridgeTown", "HotSpringsClaims", [   # proverb
    "They're claiming that these hot springs are good for calming nervous tension,",
    "relieving aching muscles, solving romantic problems, and attracting money…",
    "The grass is always greener on the other side. The water's just as warm on this side, though."])
say("LavaridgeTown_PokemonCenter_1F", "TrainersPokemonSpendTimeTogether", [   # attributed to Theodore Roosevelt
    "I think POKéMON get closer to their TRAINERS if they spend time together.",
    "The longer the better. That's what I think.",
    "Don't look at other people's POKéMON and wish. Comparison is the thief of joy."])

# =============== 5. ANGER (after Rt 119): Rt 119, Fortree, Rt 121 ===============
say("Route119", "ThoughtFlyByCatchingBirdMons", [   # Thomas Jefferson
    "I thought you FLY by catching a whole flock of BIRD POKéMON, and then hanging on to them somehow.",
    "But it turns out there's an HM move called FLY!",
    "I wish I'd known about that a long time ago…",
    "I was so mad when I found out. Count to ten when you're angry. If very angry, a hundred."])
say("FortreeCity", "TreesGrowByDrinkingRainwater", [   # Proverbs 15:1
    "The ground absorbs rainwater, and trees grow by drinking that water…",
    "Our FORTREE CITY exists because there's both water and soil.",
    "Soft rain grows trees. A soft answer turns away anger. It's the same idea."])
say("FortreeCity", "BugPokemonComeThroughWindow", [   # attributed to Ralph Waldo Emerson
    "Living on top of trees is okay.",
    "But sometimes BUG POKéMON come in through windows. It can be really startling.",
    "I used to get furious. But every minute you're angry, you lose sixty seconds of happiness."])
say("FortreeCity_House1", "TradingMemoriesWithOthers", [   # attributed to Buddha
    "Trading POKéMON with others…",
    "It's as if you're trading your own memories with other people.",
    "Holding on to anger is like holding a hot coal to throw at someone. You're the one who gets burned."])
say("FortreeCity_House5", "AdaptedToNature", [   # Elizabeth Kenny
    "POKéMON and people have adapted to nature for survival.",
    "There's no need to make nature conform to the way we want to live.",
    "Same with people. Whoever makes you angry, conquers you."])
say("FortreeCity_Mart", "StockUpOnItems", [   # Ambrose Bierce
    "I always stock up on more items than I'm sure I'll need.",
    "You never know what might happen. Better to be safe than sorry!",
    "Same goes for words. Speak when you're angry, and you'll make the best speech you'll ever regret."])
say("FortreeCity_DecorationShop", "BuyingDeskForDolls", [   # attributed to Mark Twain
    "I'm buying a pretty desk and I'm putting my cute DOLLS on it.",
    "If I don't, when I decorate my SECRET BASE, my DOLLS will get dirty or poked with splinters.",
    "My brother broke one once. I stayed mad for a month.",
    "Anger is an acid. It hurts the jar it's kept in more than anything it's poured on."])
say("Route121", "AheadLoomsMtPyre", [   # proverb
    "Ahead looms MT. PYRE…",
    "It is a natural monument to the spirits of departed POKéMON…",
    "Many who climb it carry words they never said. Never go to bed angry."])

# =============== 6. ISOLATION (after Lilycove): Lilycove, Mt. Pyre, Mossdeep, Sootopolis, Pacifidlog ===============
say("LilycoveCity_CoveLilyMotel_2F", "SeaBreezeTicklesHeart", [   # John Donne
    "The sea breeze tickles my heart. It feels wonderful here!",
    "Out here you remember: no one is an island. Even the islands have each other."])
say("LilycoveCity_DepartmentStore_2F", "GoodGiftForHusband", [   # Ram Dass
    "My husband is waiting at home. What would make a good gift for him?",
    "He says we're all just walking each other home. Maybe I'll just get him slippers."])
say("LilycoveCity_DepartmentStore_5F", "GettingDollInsteadOfPokemon", [   # Helen Keller
    "I'm not big enough to raise POKéMON, so I'm getting a cute DOLL instead.",
    "Alone we can do so little. Together we can do so much. So I'm getting TWO DOLLS!"])
say("LilycoveCity_LilycoveMuseum_2F", "NewPaintingsSurprisedMe", [   # Paul Tillich
    "I've been away awhile, so the new paintings up here surprised me.",
    "I wish someone would paint my POKéMON this pretty.",
    "Loneliness is the pain of being alone. Solitude is the glory of it. Painters seem to know the difference."])
say("MtPyre_2F", "MemoriesOfSkitty", [   # Mother Teresa
    "Memories of my darling SKITTY… My eyes overflow thinking about it.",
    "Feeling unwanted is the worst kind of poverty. My SKITTY never once let me feel that way."])
say("MossdeepCity_House2", "SisterMailsBoyfriendInFortree", [   # Mark Twain
    "My little sister exchanges MAIL with her boyfriend in FORTREE.",
    "I don't envy her one bit at all.",
    "…Okay, a little. The best way to cheer yourself up is to cheer someone else up. So I write to HER."])
say("SootopolisCity_House5", "BrotherUsedToStudySea", [   # attributed (anonymous)
    "My big brother used to study the sea.",
    "He went quiet for years. I kept writing him anyway.",
    "A friend knows the song in your heart, and sings it back when you forget the words."])
say("PacifidlogTown_PokemonCenter_1F", "AncestorsLivedOnBoats", [   # John Donne
    "The ancestors of the people in PACIFIDLOG were said to have been born on boats, and then lived and died aboard them.",
    "I understand that they lived that way because they were searching for something.",
    "Then they tied their boats together, and it became a town. No one is an island."])

# =============== 7. AMBITION (after the rival at Victory Road): VR trainers' after-battle lines, League gate ===============
say("VictoryRoad_1F", "AlbertPostBattle", [   # Shakespeare, Macbeth
    "I lost here…",
    "That means I lack the qualifications to become the CHAMPION…",
    "Vaulting ambition, which o'erleaps itself… and falls on the other side. That's me."])
say("VictoryRoad_1F", "QuincyPostBattle", [   # attributed to Winston Churchill
    "Getting through here safely--that's the final test for any TRAINER aiming to become the POKéMON CHAMPION.",
    "That's why it's called the VICTORY ROAD.",
    "Success isn't final. Failure isn't fatal. It's the courage to continue that counts."])
say("VictoryRoad_1F", "KatelynnPostBattle", [   # Oscar Wilde
    "Humph, go right on ahead. See if I care.",
    "Ambition is the last refuge of the failure. …I read that. I didn't like it."])
say("VictoryRoad_B1F", "SamuelPostBattle", [   # Edmund Hillary
    "The POKéMON LEAGUE became distant again… What a letdown…",
    "It's not the mountain we conquer, but ourselves. Guess I've got more climbing to do."])
say("VictoryRoad_B1F", "HallePostBattle", [   # proverb
    "Sure, this is VICTORY ROAD.",
    "But it's not all that different from the path you've taken so far.",
    "The journey is the reward. Try to enjoy things the rest of the way!"])
say("VictoryRoad_B2F", "VitoPostBattle", [   # Mark 8:36
    "I was better than everyone in my family. I've never lost before…",
    "I've lost my confidence… Maybe I'll go home…",
    "What good is winning the whole world, if you lose yourself doing it? …I'll go home."])
say("VictoryRoad_B2F", "FelixPostBattle", [   # Nietzsche
    "I can't help getting all tense knowing that I'm nearing the POKéMON LEAGUE.",
    "It's all I can do to feign calm.",
    "The higher we soar, the smaller we look to those who can't fly. …It's lonely up here."])
say("VictoryRoad_B2F", "JuliePostBattle", [   # Delphi inscription
    "Gaze on your collected BADGES and remember the TRAINERS you've faced.",
    "And before the end… know thyself."])
say("EverGrandeCity_PokemonLeague_1F", "GoForth", [   # Delphi inscription
    "TRAINER! Believe in yourself and your POKéMON, and go forth!",
    "Beyond these doors, the hardest opponent is the one you already know."])

print("Wove the emotion quotes into 56 NPCs.")
