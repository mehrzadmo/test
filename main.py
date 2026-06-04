#   1000i Game Card
# by Mehrzad Moghaddas
#----------------------

import random

# ── Shared Constants ─────────────────────────────────────────
# Suit indices (match Card.suits list positions)
SUIT_CLUB    = 1
SUIT_DIAMOND = 2
SUIT_HEART   = 3
SUIT_SPADES  = 4
SUIT_JOKER   = 5

# Special rank indices (match Card.ranks list positions)
RANK_BLACK_JOKER = 14
RANK_RED_JOKER   = 15


# ── Shared Utilities ─────────────────────────────────────────
def compare_ranks(rank_a, rank_b):
    """Return 1 if rank_a > rank_b, -1 if less, 0 if equal."""
    if rank_a > rank_b:
        return 1
    elif rank_a < rank_b:
        return -1
    return 0


class Card:
    suits = ['Junk', 'Club', 'Diamond', 'Heart', 'Speads', 'Joker']
    ranks = ['Junk', '2', '3', '4', '5', '6', '7', '8', '9', '10',
             'Jack', 'Queen', 'King', 'Ace', 'Black', 'Red']

    def __init__(self, suit=0, rank=0):
        self.suit = suit
        self.rank = rank

    def __str__(self):
        return self.ranks[self.rank] + ' of ' + self.suits[self.suit]

    # ── Card query helpers (replace repeated magic-number checks) ──
    def is_joker(self):
        return self.suit == SUIT_JOKER

    def is_spades(self):
        return self.suit == SUIT_SPADES

    def is_black_joker(self):
        return self.suit == SUIT_JOKER and self.rank == RANK_BLACK_JOKER

    def is_red_joker(self):
        return self.suit == SUIT_JOKER and self.rank == RANK_RED_JOKER

    def same_suit(self, other):
        return self.suit == other.suit

    def __cmp__(self, other, blackjoker=0):
        # Joker compare
        if self.is_joker():
            if self.is_black_joker():
                return 1
            elif self.is_red_joker() and blackjoker == 1:
                return 1
            elif self.is_red_joker() and blackjoker == 0:
                return -1

        # Same suit – compare by rank
        if self.same_suit(other):
            return compare_ranks(self.rank, other.rank)

        # Different suit – spades trumps everything
        if self.is_spades():
            return 1
        elif other.is_spades():
            return -1
        else:
            return 1


class Deck():
    def __str__(self):
        for card in self.cards:
            print card

    def __init__(self):
        self.cards = []
        for suit in range(SUIT_CLUB, SUIT_SPADES + 1):
            for rank in range(1, 14):
                self.cards.append(Card(suit, rank))
        # Replace two cards with jokers
        self.cards[0]  = Card(SUIT_JOKER, RANK_BLACK_JOKER)
        self.cards[13] = Card(SUIT_JOKER, RANK_RED_JOKER)

    def shuffle(self):
        n_cards = len(self.cards)
        for i in range(n_cards):
            j = random.randrange(i, n_cards)
            self.cards[i], self.cards[j] = self.cards[j], self.cards[i]


class Player:
    def __init__(self, name="", team=""):
        self.name = name
        self.team = team


class Team:
    pass


class Gmae:
    TEAM_A = 'A'
    TEAM_B = 'B'

    def __init__(self, MAX_SCORE=1000):
        self.MAX_SCORE = MAX_SCORE
        self.scores = {self.TEAM_A: 0, self.TEAM_B: 0}

    def __str__(self):
        return ("Team A Score= " + str(self.scores[self.TEAM_A]) +
                " Team B score= " + str(self.scores[self.TEAM_B]))

    def _any_team_reached_max(self):
        return any(s >= self.MAX_SCORE for s in self.scores.values())

    def GAME_OVER(self):
        if self._any_team_reached_max():
            return 1
        else:
            return 0

    def add_Score(self, TA_Score, TB_Score):
        self.scores[self.TEAM_A] += TA_Score
        self.scores[self.TEAM_B] += TB_Score


deck = Deck()

print deck
