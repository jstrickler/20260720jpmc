import pytest
import sys
from card import Card
from carddeck import CardDeck
from pokerhand import Pokerhand, Rank

test_data: list[tuple[list[Card],Rank]] = [
    ([Card('10', CardDeck.CLUB), Card('J', CardDeck.CLUB), Card('Q', CardDeck.CLUB),
        Card('K', CardDeck.CLUB), Card('A', CardDeck.CLUB)], Rank.straight_flush),
    ([Card('8', CardDeck.CLUB), Card('8', CardDeck.DIAMOND), Card('8', CardDeck.HEART),
        Card('8', CardDeck.SPADE), Card('K', CardDeck.CLUB)], Rank.four_of_a_kind),
    ([Card('5', CardDeck.HEART), Card('5', CardDeck.SPADE), Card('K', CardDeck.HEART),
        Card('K', CardDeck.SPADE), Card('5', CardDeck.DIAMOND)], Rank.full_house),
    ([Card('2', CardDeck.CLUB), Card('7', CardDeck.CLUB), Card('5', CardDeck.CLUB),
        Card('4', CardDeck.CLUB), Card('J', CardDeck.CLUB)], Rank.flush),
    ([Card('3', CardDeck.CLUB), Card('4', CardDeck.DIAMOND), Card('5', CardDeck.CLUB),
        Card('6', CardDeck.SPADE), Card('7', CardDeck.HEART)], Rank.straight),
    ([Card('5', CardDeck.HEART), Card('5', CardDeck.SPADE), Card('K', CardDeck.HEART),
        Card('A', CardDeck.SPADE), Card('5', CardDeck.DIAMOND)], Rank.three_of_a_kind),
    ([Card('5', CardDeck.HEART), Card('6', CardDeck.SPADE), Card('6', CardDeck.HEART),
        Card('A', CardDeck.SPADE), Card('5', CardDeck.DIAMOND)], Rank.two_pair),
    ([Card('5', CardDeck.HEART), Card('6', CardDeck.SPADE), Card('K', CardDeck.HEART),
        Card('A', CardDeck.SPADE), Card('5', CardDeck.DIAMOND)], Rank.one_pair),
    ([Card('5', CardDeck.HEART), Card('6', CardDeck.SPADE), Card('K', CardDeck.HEART),
        Card('A', CardDeck.SPADE), Card('9', CardDeck.DIAMOND)], Rank.high_card),
]

@pytest.mark.parametrize("input,expected", test_data)
def test_get_best_hand(input, expected):
    ph = Pokerhand(input)
    assert ph.rank == expected