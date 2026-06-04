#   1000i Game Card
# by Mehrzad Moghaddas
#----------------------

import random
from functools import total_ordering


@total_ordering
class Card:
    suits = ['Junk', 'Club', 'Diamond', 'Heart', 'Speads', 'Joker']
    ranks = ['Junk', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'Jack', 'Queen', 'King', 'Ace', 'Black', 'Red']

    def __init__(self, suit=0, rank=0):
        if not isinstance(suit, int) or not isinstance(rank, int):
            raise TypeError(
                "suit and rank must be integers, got suit={!r}, rank={!r}".format(
                    type(suit).__name__, type(rank).__name__
                )
            )
        if suit < 0 or suit >= len(self.suits):
            raise ValueError(
                "suit must be between 0 and {}, got {}".format(len(self.suits) - 1, suit)
            )
        if rank < 0 or rank >= len(self.ranks):
            raise ValueError(
                "rank must be between 0 and {}, got {}".format(len(self.ranks) - 1, rank)
            )
        self.suit = suit
        self.rank = rank

    def __str__(self):
        return self.ranks[self.rank] + ' of ' + self.suits[self.suit]

    def __eq__(self, other):
        if not isinstance(other, Card):
            return NotImplemented
        return self.suit == other.suit and self.rank == other.rank

    def __lt__(self, other):
        if not isinstance(other, Card):
            return NotImplemented
        return self._comparison_key() < other._comparison_key()

    def _comparison_key(self):
        suit_priority = 1 if self.suit == 4 else 0  # Spades trump
        return (suit_priority, self.rank)

    def beats(self, other, blackjoker=0):
        if not isinstance(other, Card):
            raise TypeError(
                "Cannot compare Card with {!r}".format(type(other).__name__)
            )
        # Joker compare
        if self.suit == 5:
            if self.rank == 14:  # black joker
                return True
            elif self.rank == 15 and blackjoker == 1:  # red joker
                return True
            elif self.rank == 15 and blackjoker == 0:  # black joker not played
                return False

        # compare same suit
        if self.suit == other.suit:
            return self.rank > other.rank

        # compare different suit
        if self.suit != other.suit and self.suit == 4:  # first card is spades
            return True
        elif self.suit != other.suit and other.suit == 4:  # second card is spades
            return False
        elif self.suit != 4 and other.suit != 4:
            return True

        return False


class Deck:
    def __str__(self):
        if not self.cards:
            return "(empty deck)"
        return '\n'.join(str(card) for card in self.cards)

    def __init__(self):
        self.cards = []
        for suit in range(1, 5):
            for rank in range(1, 14):
                self.cards.append(Card(suit, rank))
        # Add Joker to Cards !
        self.cards[0] = Card(5, 14)   # remove 2 of clubs and add Black Joker
        self.cards[13] = Card(5, 15)  # remove 2 of diamonds and add Red Joker

    def shuffle(self):
        nCards = len(self.cards)
        for i in range(nCards):
            j = random.randrange(i, nCards)
            self.cards[i], self.cards[j] = self.cards[j], self.cards[i]


class Player:
    def __init__(self, name="", team=""):
        if not isinstance(name, str) or not isinstance(team, str):
            raise TypeError(
                "name and team must be strings, got name={!r}, team={!r}".format(
                    type(name).__name__, type(team).__name__
                )
            )
        self.name = name
        self.team = team


class Team:
    pass


class Game:
    def __init__(self, MAX_SCORE=1000):
        if not isinstance(MAX_SCORE, int) or MAX_SCORE <= 0:
            raise ValueError(
                "MAX_SCORE must be a positive integer, got {!r}".format(MAX_SCORE)
            )
        self.MAX_SCORE = MAX_SCORE
        self.ScoreA = 0
        self.ScoreB = 0

    def __str__(self):
        return "Team A Score= " + str(self.ScoreA) + " Team B score= " + str(self.ScoreB)

    def GAME_OVER(self):
        if self.ScoreA >= self.MAX_SCORE or self.ScoreB >= self.MAX_SCORE:
            return 1
        else:
            return 0

    def add_Score(self, TA_Score, TB_Score):
        if not isinstance(TA_Score, (int, float)):
            raise TypeError(
                "TA_Score must be a number, got {!r}".format(type(TA_Score).__name__)
            )
        if not isinstance(TB_Score, (int, float)):
            raise TypeError(
                "TB_Score must be a number, got {!r}".format(type(TB_Score).__name__)
            )
        self.ScoreA += TA_Score
        self.ScoreB += TB_Score


if __name__ == "__main__":
    deck = Deck()
    print(deck)
