"""Timeline of story 019 (the goose at the door).  python3 plan.py"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__)) + "/"; sys.path.insert(0, D + "../..")
from planner import make
GAP = {0: .1, 1: .14, 2: .3, 3: .32, 4: .3, 5: .4, 6: .35, 7: .6, 8: .35, 9: 1.0, 10: .5, 11: .95, 12: .55, 13: .75, 14: .95, 15: .45, 16: 1.35, 17: .65, 18: .4, 19: 1.0, 20: 2.6, 21: .4, 22: .55, 23: .5, 24: 1.25}
CUTS = [None, (1, 0, -.1),                                                             # 0 goose at the door, 1 the sock
        (2, 0, -.12), (2, 4, -.1),                                                     # 2 the white toe, 3 Walt knits, the red runs out
        (3, 0, -.12), (3, 5, -.1),                                                     # 4 pigeon, 5 cat
        (4, 0, -.15),                                                                  # 6 Walt hops
        (5, 0, -.12), (5, 3, -.08), (5, 6, -.08),                                      # 7 teddy, 8 cone, 9 cart
        (6, 0, -.12), (6, 9, -.12),                                                    # 10 the knot, 11 waiting
        (7, 0, -.15), (7, 4, -.1),                                                     # 12 three o'clock, 13 it moved
        (8, 0, -.12), (8, 7, -.1),                                                     # 14 one red line through the town, 15 the parade
        (9, 0, -.15),                                                                  # 16 caught
        (10, 0, -.12), (10, 5, -.12),                                                  # 17 he pulls it on, 18 a snowman
        (11, 0, -.2), (11, 6, -.12), (11, 12, -.1),                                    # 19 Walt, 20 he straightens the scarf, 21 I'll find you
        (12, 0, -.2), (12, 4, -.1),                                                    # 22 everybody looks at Max, 23 Max
        (13, 0, -.35), (14, 0, -.68),                                                  # 24 Mom's lost, too, 25 Max smells the scarf
        (14, 0, -.1), (14, 8, -.1),                                                    # 26 the sock comes off, 27 and ran
        (15, 0, -.12), (15, 3, -.1),                                                   # 28 out of town, 29 the bridge and the moon
        (16, 0, -.2), (16, 4, -.1),                                                    # 30 the station, 31 a red sock on a hand
        (17, 0, -.3), (17, 11, -.1),                                                   # 32 the scarf, 33 one red dot
        (18, 0, -.1),                                                                  # 34 nothing red
        (19, 0, -.45), (19, 0, .75), (19, 0, 1.6),                                     # 35 Mom?, 36 she wakes, 37 they hold each other
        (20, 0, -.12), (21, 0, -.15), (22, 0, -.2), (23, 0, -.2), (23, 4, -.12),       # 38 again, 39 I always do, 40 you're late, 41 I couldn't find, 42 the bare foot
        (24, 0, -.25), (24, 6, -.08)]                                                  # 43 four bowls, 44 knock knock
if __name__ == "__main__": make(D, GAP, CUTS, 1.35)
