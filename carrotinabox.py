"""Carrot in a Box, by Al Sweigart al@inventwithpython.com
A silly bluffing game between two human players. Based on the game
from the show 8 Out of 10 Cats.
View this code at https://nostarch.com/big-book-small-python-projects
Tags: large, beginner, game, two-player"""

import random

print('''Carrot in a Box, by Al Sweigart al@inventwithpython.com

This is a bluffing game for two human players. Each player has a box. One 
box has a carrot in it. To win, you must have the box with the carrot in 
it.

This is a very simply and silly game.

The first player looks into their box (the second player must close their 
eyes during this). The first player then says "There is a carrot in my box" 
or "There is not a carrot in my box". The second player then gets to decide 
if they want to swap boxes or not
''')
input('Press Enter to begin...')

p1Name = input('Human player 1, enter you name: ')
p2Name = input('Human player 2, enter you name: ')
# TODO Add a third player that the second player must bluff to.
playerNames = p1Name[:11].center(11) + '    ' + p2Name[:11].center(11)  # TODO Add the third player to this statement.

print('''HERE ARE TWO BOXES: 
  __________     __________
 /         /|   /         /|
+---------+ |  +---------+ |
|   RED   | |  |   GOLD  | |
|   BOX   | /  |   BOX   | /
+---------+/   +---------+/''')
# TODO Change the ASCII art for the boxes and carrots to something more ornate.

print()
print(playerNames)
print()
print(p1Name + ', you have a RED box in front of you.')
print(p2Name + ', you have a GOLD box in front of you.')
# TODO Add a third player box assignment.
print()
print(p1Name + ', you will get to look into your box.')
print(p2Name.upper() + ', close your eyes and don\'t look!!')
# TODO Add a third player 'close your eyes and don't look!!' statement.
input('When ' + p2Name + ' has closed their eyes, press Enter...')  # TODO Add the third player to this statement.
print()

print(p1Name + ' here is the inside of your box:')
# TODO Add a third box to the random.randit.
if random.randint(1, 2) == 1:
    carrotInFirstBox = True
else:
    carrotInFirstBox = False

if carrotInFirstBox:
    print('''
    ___VV____
   |   VV    |
   |   VV    |
   |___||____|    __________
  /    ||   /|   /         /|
 +---------+ |  +---------+ |
 |   RED   | |  |   GOLD  | |
 |   BOX   | /  |   BOX   | /
 +---------+/   +---------+/
  (carrot!)''')
    # TODO Change the ASCII art for the boxes and carrots to something more ornate.
    print(playerNames)
else:
    print('''
    _________
   |         |
   |         |
   |_________|    __________
  /         /|   /         /|
 +---------+ |  +---------+ |
 |   RED   | |  |   GOLD  | |
 |   BOX   | /  |   BOX   | /
 +---------+/   +---------+/
 (no carrot!)''')
    # TODO Change the ASCII art for the boxes and carrots to something more ornate.
    print(playerNames)

input('Press Enter to continue...')

print('\n' * 100)  # Clear the screen by printing several newlines.
print(p1Name + ', tell ' + p2Name + ' to open their eyes.')  # TODO Add third player to this statement.
input('Press Enter to continue...')

print()
print(p1Name + ', say one of the following sentences to ' + p2Name + '.')  # TODO Add the third player to this statement.
print('  1) There is a carrot in my box.')
print('  2) There is not a carrot in my box.')
print()
input('Then press Enter to continue...')

print()
# TODO --Block Start-- Add the third player to this block.
print(p2Name + ', do you want to swap boxes with ' + p1Name + '? YES/NO')
while True:
    response = input('> ').upper()
    if not (response.startswith('Y') or response.startswith('N')):
        print(p2Name + ', please enter "YES" or "NO".')
    else:
        break
# TODO --Block End--
firstBox = 'RED '  # Note the space after the "D".
secondBox = 'GOLD'
# TODO Add third box color assignment.
# TODO Add third box swap assignment.
if response.startswith('Y'):
    carrotInFirstBox = not carrotInFirstBox
    firstBox, secondBox = secondBox, firstBox

print('''HERE ARE THE TWO BOXES:
  __________     __________
 /         /|   /         /|
+---------+ |  +---------+ |
|   {}  | |  |   {}  | |
|   BOX   | /  |   BOX   | /
+---------+/   +---------+/'''.format(firstBox, secondBox))
# TODO Change the ASCII art for the boxes and carrots to something more ornate.
print(playerNames)

input('Press Enter to reveal the winner...')
print()

if carrotInFirstBox:
    print('''
   ___VV____      _________
  |   VV    |    |         |
  |   VV    |    |         |
  |___||____|    |_________|
 /    ||   /|   /         /|
+---------+ |  +---------+ |
|   {}  | |  |   {}  | |
|   BOX   | /  |   BOX   | /
+---------+/   +---------+/'''.format(firstBox, secondBox))
# TODO Change the ASCII art for the boxes and carrots to something more ornate.

else:
    print('''
   _________      ___VV____
  |         |    |   VV    |
  |         |    |   VV    |
  |_________|    |___||____|
 /         /|   /    ||   /|
+---------+ |  +---------+ |
|   {}  | |  |   {}  | |
|   BOX   | /  |   BOX   | /
+---------+/   +---------+/'''.format(firstBox, secondBox))
# TODO Change the ASCII art for the boxes and carrots to something more ornate.

print(playerNames)

# This modification made possible through the 'carrotInFirstBox' variable
if carrotInFirstBox:
    print(p1Name + ' is the winner!')
else:
    print(p2Name + ' is the winner!')
# TODO Add third player winner statement.
print('Thanks for playing!')
# TODO Add a "would you like to play again?" feature that lets the players
#  play again while keeping score.
