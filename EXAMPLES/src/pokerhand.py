"""
Module documentation...
"""
from enum import Enum, auto
from collections import Counter

from carddeck import CardDeck, CardList
from card import Card

#TODO: allow for wild cards??  (maybe?)
    
class Rank(Enum):
    high_card = auto()
    one_pair = auto()
    two_pair = auto()
    three_of_a_kind = auto()
    straight = auto()
    flush = auto()
    full_house = auto()
    four_of_a_kind = auto()
    straight_flush = auto()


class Pokerhand:
    """
    Class documentation...
    """
    def __init__(self, cards: CardList):
        self._cards: CardList = cards
        self._kickers: CardList = []
        self._card_values: list[int]|None = None
        self._rank: Rank
        self._over: Card|None = None  # value of the over cards in a full house or two pair
        self._under: Card|None = None  # value of the under cards in a full house or two pair
        self._get_card_values()
        self._get_rank()

    @property
    def cards(self):
        return self._cards
    
    @property
    def rank(self):
        return self._rank
    
    def _get_card_values(self):
        self._card_values = sorted(
            [self._get_card_value(c.rank) for c in self.cards], 
            reverse=True
        )
        
    def _get_rank(self) -> None:
        if self._is_straight_flush():
            self._rank =  Rank.straight_flush
        elif self._is_four_of_a_kind():
            self._rank =  Rank.four_of_a_kind
        elif self._is_full_house():
            self._rank = Rank.full_house
        elif self._is_flush():
            self._rank =  Rank.flush
        elif self._is_straight():
            self._rank =  Rank.straight
        elif self._is_three_of_a_kind():
            self._rank =  Rank.three_of_a_kind
        elif self._is_two_pair():
            self._rank =  Rank.two_pair
        elif self._is_one_pair():
            self._rank =  Rank.one_pair
        else:
            self._rank =  Rank.high_card

    @staticmethod
    def _get_card_value(rank):
        if rank == "A":
            return 13
        elif rank == "K":
            return 12
        elif rank == "Q":
            return 11
        elif rank == "J":
            return 10
        else:
            return int(rank)

    def _is_straight_flush(self):
        return self._is_flush() and self._is_straight()

    def _is_four_of_a_kind(self):
        return self._is_n_of_a_kind(4)

    def _is_full_house(self):
        return self._is_two_sets(3, 2)    

    def _is_flush(self):
        for suit in CardDeck.SUITS:
            if all(card.suit == suit for card in self._cards):
                return True
        return False

    def _is_straight(self):
        sorted_cards = sorted(self._cards, key=lambda c: CardDeck.RANKS.index(c.rank))
        rank_position = CardDeck.RANKS.index(sorted_cards[0].rank)
        for i, card in enumerate(sorted_cards, rank_position):
            if card.rank != CardDeck.RANKS[i]:
                return False
        else:
            return True

    def _is_three_of_a_kind(self):
        return self._is_n_of_a_kind(3)

    def _is_two_pair(self):
        return self._is_two_sets(2, 2)    

    def _is_one_pair(self):
        return self._is_n_of_a_kind(2)

    def _is_high_card(self):
        return False    

    def _is_n_of_a_kind(self, n):
        rank_counts = Counter(card.rank for card in self._cards)
        if any(rank_count >= n for rank_count in rank_counts.values()):
            return True 
        return False

    def _is_two_sets(self, n1, n2):
        rank_counts = Counter(card.rank for card in self._cards)
        for n1_rank, n1_count in rank_counts.items():
            if n1_count == n1:
                for n2_rank, n2_count in rank_counts.items():
                    if (n2_count == n2) and (n2_rank != n1_rank):
                        self._over = n1_rank
                        self._under = n2_rank
                        return True
        return False

    def __gt__(self, other):  # > operator
        """
        Determine if a hand is greater than ("beats") the other.
        """
        self_rank = self.rank.value
        other_rank = other.rank.value
        if self_rank > other_rank:
            return True
        elif self_rank < other_rank:
            return False
        else:  # ranks are equal -- use tiebreakers
            # straight flush, flush, straight, high card -- compare highest card values
            if self.rank in (Rank.straight_flush, Rank.flush, Rank.straight, Rank.high_card):
                return self._card_values > other._card_values

            # full house -- compare over rank, then under rank eg "aces over eights" beats "aces over "
            elif self.rank is Rank.full_house:
                return self._over > other._over

            elif self.rank is Rank.two_pair:
                if self._over > other._over:
                    return True
                if self._over < other._over:
                    return False
                # over cards are equal
                if self._under >  other._under:
                    return True
                if self._under < other._under:
                    return False

                return self._kickers > other._kickers

            elif self.rank is Rank.one_pair:
                return False

            # n of a kind, n pairs -- check kickers
            elif self.rank in (Rank.four_of_a_kind, Rank.three_of_a_kind):
                return self._kickers > other._kickers

        return False

if __name__ == "__main__":
    NUM_DEALS = 20
    NUM_CARDS = 5
    for _ in range(NUM_DEALS):
        deck = CardDeck("Ian")
        deck.shuffle()
        my_cards: CardList = deck.draw_n(NUM_CARDS)
        their_cards: CardList = deck.draw_n(NUM_CARDS)
        my_hand = Pokerhand(my_cards)
        their_hand = Pokerhand(their_cards)
        print("MY HAND", my_hand.rank, my_hand._card_values, my_hand._kickers)
        print(my_hand.cards)
        print("THEIR HAND", their_hand.rank, their_hand._card_values, their_hand._kickers)
        print(their_hand.cards)
        print(f"{my_hand > their_hand = }")
        print('-' * 60)
        
