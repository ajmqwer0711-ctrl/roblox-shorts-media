"""Timeline of story 020 (Mom counts to three).  python3 plan.py"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__)) + "/"; sys.path.insert(0, D + "../..")
from planner import make
GAP = {0: .1, 1: 3.98, 2: 3.35, 3: 2.75, 4: .62, 5: 1.05, 6: .75, 7: .82, 8: .85}
CUTS = [None, (0, 0, 1.1),                                          # 0 One. 1 two chips fall
        (0, 0, 1.95), (0, 0, 3.15),                                 # 2 vacuum on the ceiling, 3 the closet
        (1, 0, -.12),                                               # 4 Two.
        (1, 0, .95), (1, 0, 2.4),                                   # 5 the whole street, 6 breaking news
        (2, 0, -.15), (2, 0, 1.22), (2, 0, 2.75),                   # 7 and a half, 8 the last sock, 9 it lands
        (3, 0, -.18), (4, 0, -.35),                                 # 10 good boy, 11 what happens at three
        (5, 0, -.85), (6, 0, -.32), (7, 0, -.3), (8, 0, -.42)]      # 12 I have no idea, 13 her mother, 14 and hers, 15 and hers
if __name__ == "__main__": make(D, GAP, CUTS, .72)
