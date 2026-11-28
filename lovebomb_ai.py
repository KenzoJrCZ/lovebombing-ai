#!/usr/bin/env python3
"""
LoveBomb AI v0.1 (beta, emotionally unstable)
A totally serious, peer-reviewed system for falling in love after 3 Hinge messages.

Usage: python lovebomb_ai.py
"""

import random
import time
import sys

COMPLIMENTS = [
    "Your second photo? Museum quality. The Louvre called, they want it back.",
    "You said you like hiking. I have never hiked. I am now a hiker.",
    "Your prompt answer made me laugh so hard my roommate filed a noise complaint.",
    "I've known you for 11 minutes and I'd already let you pick the restaurant.",
    "Is it weird that I already know what our dog is named? (It's Waffles.)",
    "My mom asked how my day was and I just showed her your profile.",
    "I cancelled my other plans. I didn't have other plans. I cancelled them anyway.",
    "I've drafted our joint Spotify playlist. It has 400 songs. They're all about you.",
    "I told my barber about you. He's rooting for us.",
    "I've started a Notion doc titled 'Our Future'. It has tabs.",
]

ESCALATIONS = [
    "Should we get matching tattoos? Small ones. Like a full back piece.",
    "I've put down a deposit on a lake house. Nothing serious. Just a lake house.",
    "I wrote you a song. It's 9 minutes long. There's a key change.",
    "I've already practiced my wedding speech in the mirror. My reflection cried.",
    "I renamed my WiFi network after you. My neighbors are concerned.",
]

def typewriter(text, delay=0.025):
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def red_flag_meter(level):
    bar = "🚩" * level + "▫️" * (10 - level)
    return f"RED FLAG METER: [{bar}] {level * 10}%"

def main():
    print("=" * 52)
    typewriter("  💘 LOVEBOMB AI v0.1 — now with 300% more feelings 💘")
    print("=" * 52)
    name = input("\nEnter her name: ").strip() or "you"

    typewriter(f"\nInitializing feelings for {name}...")
    for pct in (12, 47, 88, 100, 340):
        typewriter(f"  Falling in love... {pct}%", 0.01)
        time.sleep(0.3)

    pool = COMPLIMENTS[:]
    random.shuffle(pool)

    for i, line in enumerate(pool[:5] + random.sample(ESCALATIONS, 3), start=1):
        print()
        typewriter(f"💌 {line}")
        print(red_flag_meter(min(i + 1, 10)))
        time.sleep(0.6)

    print()
    typewriter("⚠️  CRITICAL ERROR: Red flag meter has exceeded safe limits.")
    typewriter("⚙️  Engaging emergency chill protocol...")
    time.sleep(0.8)
    typewriter(f"\nOk real talk {name}: this was a bit. "
               "I'd just like to buy you a drink and see if we vibe 🍸")
    print(red_flag_meter(0))

if __name__ == "__main__":
    main()
