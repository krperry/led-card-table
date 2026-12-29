# Research

LED Card Table is a new design. It is not a copy of an old product.

## The time of the handhelds

- Some electronic games of about 1980 had several card games in one case. An
  example is [Jackpot by Entex](https://handheldempire.com/game.jsp?game=637),
  which has blackjack, gin and other games. LED Blackjack and LED Gin Rummy
  tell more about it in their own research.
- We know no old handheld with these twelve games, and the table does not
  pretend that there was one. The green cloth and the four cards in the
  picture are ours.

## The rules of the games

The table changes no rule. Each game has a RESEARCH.md with its sources,
choices and guesses.

The rules were checked when each game was made, mostly with
[Pagat](https://www.pagat.com/alpha/) and with the manuals of the old
handhelds. See:

- [Blackjack](https://github.com/krperry/led-blackjack/blob/main/RESEARCH.md),
  version 1.0.0
- [Bridge](https://github.com/krperry/led-bridge/blob/main/RESEARCH.md),
  version 1.0.0
- [Crazy
  Eights](https://github.com/krperry/led-crazy-eights/blob/main/RESEARCH.md),
  version 1.0.0
- [Cribbage](https://github.com/krperry/led-cribbage/blob/main/RESEARCH.md),
  version 1.0.0
- [Gin Rummy](https://github.com/krperry/led-gin-rummy/blob/main/RESEARCH.md),
  version 1.0.0
- [Go Fish](https://github.com/krperry/led-go-fish/blob/main/RESEARCH.md),
  version 1.0.0
- [Hearts](https://github.com/krperry/led-hearts/blob/main/RESEARCH.md),
  version 1.0.0
- [Memory
  Match](https://github.com/krperry/led-memory-match/blob/main/RESEARCH.md),
  version 1.0.0
- [Poker](https://github.com/krperry/led-poker/blob/main/RESEARCH.md), version
  1.0.0
- [Solitaire](https://github.com/krperry/led-solitaire/blob/main/RESEARCH.md),
  version 1.0.0
- [Spades](https://github.com/krperry/led-spades/blob/main/RESEARCH.md),
  version 1.0.0
- [War](https://github.com/krperry/led-war/blob/main/RESEARCH.md), version
  1.0.0

## Choices

- The classic table is as short as possible: games, settings and help.
  Everything else is only in the extended table.
- The games are copies in the folder `games`. So the table works without any
  other repository beside it, and a change in a game cannot break it by
  surprise.
- Each game runs in a process of its own, as in the LED Games collection. A
  game that fails does not take the table with it.
- Players have the names of colors, so nobody has to type. Everyone is the
  first one.
- War, Go Fish, Crazy Eights and Memory Match are called easy games because
  their rules are short. That is our opinion.

## Where everything here comes from

- **Code for menus, speech and sound:** from the LED games by the same author,
  under the MIT License.
- **Sounds:** made from arithmetic by `sounds.py`, `tablesounds.py` and
  `waves.py`. There is no music, and there are no recordings of any device.
- **Voice in the opening announcement:** the speech that comes with Windows.
- **Icon and cards:** drawn by `picture.py`.
