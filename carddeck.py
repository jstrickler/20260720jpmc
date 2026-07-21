import random
from playingcard import PlayingCard

class CardDeck:
    RANKS = '2 3 4 5 6 7 8 9 10 J Q K A'.split()
    SUITS = 'Clubs Diamonds Hearts Spades'.split()

    def __init__(self):
        self._cards = []
        self._make_deck()

    def __len__(self):
        return len(self._cards)
    
    def __str__(self):
        type_name = type(self).__name__
        return f"{type_name}:{len(self)}"
    
    def __repr__(self):
        type_name = type(self).__name__
        return(f"{type_name}()")

    def _make_deck(self):
        for suit in self.SUITS:
            for rank in self.RANKS:
                card = PlayingCard(rank, suit)
                self._cards.append(card)
        # add jokers???

    @property
    def cards(self):
        return self._cards
    
    def shuffle(self):
        random.shuffle(self._cards)

    def draw(self):
        if len(self) == 0:
            raise ValueError("No cards left in deck")
        return self._cards.pop()


if __name__ == "__main__":
    d1 = CardDeck()
    d1.shuffle()
    print(f"{d1.cards = }")
    print(d1)
    print(f"{d1 = }")
    for _ in range(5):
        print(d1.draw())
    print(f"{len(d1) = }")
        

