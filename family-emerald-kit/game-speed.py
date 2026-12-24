#!/usr/bin/env python3
"""Faster text and movement (v1.1.4 / v2.0.4). Run from the repo root. Works on both branches; safe to re-run.

Frames per tile (60 frames = 1 second):   before -> after
  walking, also underwater                  16   ->  8  (the old running speed)
  running (hold B), surfing                  8   ->  6
  Acro Bike                                  6   ->  4
  Mach Bike, first / second / top speed  16/8/4  ->  8/6/4
Text: SLOW = old MID, MID = old FAST, FAST = two letters per frame (twice the old FAST). New games start on FAST.
Not touched on purpose: scripted walking in scenes, NPCs, ice slides and other forced movement, muddy slopes, rock
stairs, ledge jumps, {PAUSE} beats in dialogue, battle animations.
"""
import sys

def edit(path, pairs):
    s = open(path, encoding="utf-8").read()
    for old, new in pairs:
        if new in s:
            continue
        if s.count(old) != 1:
            sys.exit(f"game-speed.py: {path}: expected 1 match, found {s.count(old)}:\n{old}")
        s = s.replace(old, new)
    open(path, "w", encoding="utf-8").write(s)

# --- Text ---
edit("include/config/text.h", [
    ("#define TEXT_SPEED_FAST_MODIFIER     1 ", "#define TEXT_SPEED_FAST_MODIFIER     2 "),
])
edit("src/text.c", [
    ("    [OPTIONS_TEXT_SPEED_SLOW]    = 8,\n    [OPTIONS_TEXT_SPEED_MID]     = 4,\n",
     "    [OPTIONS_TEXT_SPEED_SLOW]    = 4,\n    [OPTIONS_TEXT_SPEED_MID]     = 1,\n"),
    # keeps the scroll between lines from slowing down with the new FAST modifier
    ("    [OPTIONS_TEXT_SPEED_SLOW]    = 1,\n    [OPTIONS_TEXT_SPEED_MID]     = 2,\n    [OPTIONS_TEXT_SPEED_FAST]    = 4,\n",
     "    [OPTIONS_TEXT_SPEED_SLOW]    = 2,\n    [OPTIONS_TEXT_SPEED_MID]     = 4,\n    [OPTIONS_TEXT_SPEED_FAST]    = 8,\n"),
    # the printer runs twice per frame on FAST, so a dramatic pause has to count twice as long to feel the same
    ("""                textPrinter->delayCounter = *textPrinter->printerTemplate.currentChar;
                textPrinter->printerTemplate.currentChar++;
                textPrinter->state = RENDER_STATE_PAUSE;""",
     """                textPrinter->delayCounter = min(*textPrinter->printerTemplate.currentChar * GetPlayerTextSpeedModifier(), 255);
                textPrinter->printerTemplate.currentChar++;
                textPrinter->state = RENDER_STATE_PAUSE;"""),
])
edit("src/new_game.c", [
    ("optionsTextSpeed = OPTIONS_TEXT_SPEED_MID;", "optionsTextSpeed = OPTIONS_TEXT_SPEED_FAST;"),
])

# --- On foot and surfing ---
edit("src/field_player_avatar.c", [
    ("            // speed 2 is fast, same speed as running\n            PlayerWalkFast(direction);",
     "            // same speed as running\n            PlayerRideWaterCurrent(direction);"),
    ("            PlayerWalkSlowStairs(direction);\n        else\n            PlayerWalkNormal(direction);",
     "            PlayerWalkSlowStairs(direction);\n        else\n            PlayerWalkFast(direction);"),
])
edit("src/event_object_movement.c", [
    ("""    InitNpcForMovement(objectEvent, sprite, direction, MOVE_SPEED_FAST_1);
    SetStepAnimHandleAlternation(objectEvent, sprite, GetRunningDirectionAnimNum""",
     """    InitNpcForMovement(objectEvent, sprite, direction, MOVE_SPEED_FAST_2);
    SetStepAnimHandleAlternation(objectEvent, sprite, GetRunningDirectionAnimNum"""),
    # the Pokemon behind you keeps up at every new speed
    ("""        objectEvent->movementActionId = GetWalkFastMovementAction(direction);
    }
    else
    {
        objectEvent->movementActionId = GetWalkNormalMovementAction(direction);
        if (OW_FOLLOWERS_BOBBING""",
     """        objectEvent->movementActionId = GetWalkFastMovementAction(direction);
    }
    else if (gSprites[gPlayerAvatar.spriteId].data[4] == MOVE_SPEED_FAST_2)
    {
        objectEvent->movementActionId = GetRideWaterCurrentMovementAction(direction);
    }
    else if (gSprites[gPlayerAvatar.spriteId].data[4] == MOVE_SPEED_FASTER)
    {
        objectEvent->movementActionId = GetWalkFasterMovementAction(direction);
    }
    else
    {
        objectEvent->movementActionId = GetWalkNormalMovementAction(direction);
        if (OW_FOLLOWERS_BOBBING"""),
])

edit("src/event_object_movement.c", [
    # it also has to leave its Poke Ball within one step, or it stays a tile behind
    ("""        sprite->sDuration = 8;
        sprite->sSpeedFlip = 0; // fast speed
    }
    else
    {
        StartSpriteAnimInDirection(objectEvent, sprite, direction, GetMoveDirectionFastestAnimNum(direction));
        sprite->sDuration = 16;
        sprite->sSpeedFlip = 1; // normal speed
    }
    // If mon's""",
     """        sprite->sDuration = 6;
        sprite->sSpeedFlip = 0; // fast speed
    }
    else
    {
        StartSpriteAnimInDirection(objectEvent, sprite, direction, GetJumpSpecialDirectionAnimNum(direction));
        sprite->sDuration = 8;
        sprite->sSpeedFlip = 0; // walking is as fast as running used to be
    }
    // If mon's"""),
])

# --- Story partners who walk behind you: match the new running speed ---
edit("src/follower_npc.c", [
    ("""            RETURN_STATE(MOVEMENT_ACTION_PLAYER_RUN_DOWN, direction);

        RETURN_STATE(MOVEMENT_ACTION_WALK_FAST_DOWN, direction);""",
     """            RETURN_STATE(MOVEMENT_ACTION_PLAYER_RUN_DOWN, direction);

        RETURN_STATE(MOVEMENT_ACTION_RIDE_WATER_CURRENT_DOWN, direction);"""),
])

# --- Bikes (walking now counts as FAST so rotating gates swing in time) ---
edit("src/bike.c", [
    ("    PlayerWalkNormal,\n    PlayerWalkFast,\n    PlayerWalkFaster,\n",
     "    PlayerWalkFast,\n    PlayerRideWaterCurrent,\n    PlayerWalkFaster,\n"),
    ("sMachBikeSpeeds[] = {PLAYER_SPEED_NORMAL,", "sMachBikeSpeeds[] = {PLAYER_SPEED_FAST,"),
    ("        return PLAYER_SPEED_FAST;\n    else\n        return PLAYER_SPEED_NORMAL;",
     "        return PLAYER_SPEED_FAST;\n    else\n        return PLAYER_SPEED_FAST; // walking (game-speed.py)"),
])
s = open("src/bike.c", encoding="utf-8").read()
i = s.index("static void AcroBikeTransition_Moving(enum Direction direction)\n{")
j = s.index("\n}\n", i)
s = s[:i] + s[i:j].replace("PlayerRideWaterCurrent(direction);", "PlayerWalkFaster(direction);") + s[j:]
open("src/bike.c", "w", encoding="utf-8").write(s)
print("game-speed.py: text and movement sped up")
