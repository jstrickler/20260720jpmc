class PlayingCard:
    """
    Description of class...
    """
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    @property
    def suit(self):  # getter property
        return self._suit.title()
    
    @suit.setter
    def suit(self, value):  # setter property
        if isinstance(value, str):
            self._suit = value
        else:
            raise TypeError(f"suit must be str, not {type(value).__name__}")

    @property
    def rank(self):
        return self._rank
    
    @rank.setter
    def rank(self, new_value):
        if isinstance(new_value, str):
            self._rank = new_value
        else:
            raise TypeError(f"rank must be str, not {type(new_value).__name__}")

    def __str__(self):
        return f"{self.rank}-{self.suit}"
    
    def __repr__(self):
        return f"PlayingCard('{self.rank}', '{self.suit}')"

if __name__ == "__main__":    
    c1 = PlayingCard("8", 'diamonds')
    c2 = PlayingCard("A", 'HEARTS')
    print(c1)
    print(f"{c1 = }")
    print(f"{c1.suit = }")
    print(f"{c1.rank = }")
    c1.rank = "9"

    
    
