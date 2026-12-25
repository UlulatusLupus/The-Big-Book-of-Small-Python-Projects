# The Big Book of Small Python Projects

## Introduction

## #1 Bagels
<p>In Bagels, a detective logic game, you must guess a secret three-digit 
number based on clues. The game offers one of the following hints in 
response to your guess: "Pico" when your guess has a correct digit in the 
wrong place, "Fermi" when your guess has a correct digit in the correct 
place, and "Bagels" if your guess has no correct digits. You have 10 tries 
to guess the secret number.</p>

### How It Works
<p>Keep in mind that this program uses not integer values but rather string 
values that contain numeric digits. For example, <code>'426'</code> is a 
different value that <code>426</code>. We need to do this because we are 
performing string comparisons with the secret number, not math operations. 
Remember that <code>'0'</code> can be a leading digit: the string 
<code>'026'</code> is different from <code>'26'</code>, but the integer 
<code>026</code> is the same as <code>26</code>.</p>

#### To Do
<ul>
<li>Change the number of digits for the secret number by changing 
<code>NUM_DIGITS</code>.</li>
<li>Change the number of guesses the player gets by changing 
<code>MAX_GUESSES</code>.
</li>
<li>Try to create a version with letters as well as digits in the secret 
number.</li>
</ul>

## #2 Birthday Paradox
<p>The Birthday Paradox, also called the Birthday Problem, is the 
surprisingly high probablitly that two people will have he same birthday 
even in a small group of people. In a group of 70 people, there is a 99.9 
percent chance of two people having a matching birthday. But even in a 
group as small as 23 people, there is a 50 percent chance of a matching 
birthday. This program performs several probability experiments to 
determine the percentages for groups of different sizes. We call these 
types of experiments, in which we conduct multiple random trials to 
understand the likely outcomes, Monte Carlo experiments.</p>
<p>You can find out more about the Birthday Paradox at <a>https://en.
wikipedia.org/wiki/Birthday_problem</a>.</p>

### How It Works
<p>Running 100,000 simulations can take a while, which is why lines 95 and 
96 report that another 10,000 simulations have finished. This feedback can 
assure the user that the program hasn’t frozen. Notice that some of the 
integers, like <code>10_000</code> on line 95 and <code>100_000</code> on 
lines 93 and 103, have underscores. These underscores have no special 
meaning, but Python allows them so that programmers can make integer values 
easier to read. In other words, it’s easier to read “one hundred thousand” 
from <code>100_000</code> than from <code>100000</code>.</p>

### How It Works
<p>Running 100,000 simulations can take a while, which is why lines 95 and 
96 report that another 10,000 simulations have finished. This feedback can 
assure the user that the prgram hasn't frozen. Notice that some of the 
integers, like <code>10_000</code> on line 95 and <code>100_000</code> on 
lines 93 and 103, have underscores. These underscores have no special 
meaning, but Python allows them so that programmers can make integer values 
easier to read. In other words, it's easier to read "one hundred thousand" 
from <code>100_000</code> than from <code>100000</code>.</p>

## #3 Bitmap Message
<p>This program uses a multiline string as a <i>bitmap</i>, a 2D image with 
only two possible colors for each pixel, to determine how it should 
display a message from the user. In this bitmap, space characters represent 
an empty space, and all other cahracters are replaced by characters in the 
users message. The provided bitmap resembles a world map, but you can 
change this to any image you would like. The binary simplicity of the 
space-or-message-characters system makes it good for beginners. Try 
experimenting with different messages to see what the results look like!</p>

### How It Works
<p>Instead of individually typing each character of the world map pattern, 
you can copy and paste the whole thing from <a>https://inventwithpython.
com/bitmapworld.txt</a>. A line of 68 periods at the top and bottom of the 
pattern acts as a ruler to help you align it correctly. However, the 
program will still work if you make typos in the pattern.</p>

<p>The <code>bitmap.splitlines()</code> method call on line 43 returns a 
list of strings, each of which is a line in the multiline 
<code>bitmap</code> string. Using a multiline string makes the bitmap 
easier to edit into whatever pattern you like. The program fills in any 
non-space character in the pattern, which is why asterisks, periods, or any 
other character do the same thing.</p>

<p>The <code>message[i % len(message)]</code> code on line 51 causes the 
repetition of the text in <code>message</code>. As <code>i</code> increases 
from <code>0</code> to a number larger than <code>len(message)</code>, the 
expression <code>i % len(message)</code> evaluates to <code>0</code> again. 
This causes <code>message[i % len(message)]</code> to repeat the characters 
in <code>message</code> as <code>i</code> increases.</p>

## #4 Blackjack
<p>Blackjack, also known as 21, is a card game where players try to get as 
close to 21 points as possible without going over. This program uses images 
drawn with text characters, called _ASCII_ art. American Standard Code for 
Information Interchange (ASCII) is a mapping of text characters to numeric 
codes that computers used before Unicode replaced it. The playing cards in 
this program are an example of ASCII art:</p>
&nbsp___&nbsp&nbsp&nbsp&nbsp___
<br>|A&nbsp&nbsp&nbsp&nbsp|&nbsp&nbsp|10&nbsp&nbsp|</br>
|&nbsp&nbsp♣&nbsp&nbsp|&nbsp&nbsp|&nbsp&nbsp♦&nbsp&nbsp|
<br>|__A|&nbsp&nbsp|_10|</br>
<p>You can find other rules and the history of this card game 
at <a>https://en.wikipedia.org/wiki/Blackjack</a>.</p>

### How It Works
<p>The card suit symbols don’t exist on your keyboard, which is why we call 
the <code>chr()</code> function to create them. The integer passed to 
<code>chr()</code> is called a Unicode code point, a unique number that 
identifies a character according to the Unicode standard. Unicode is often 
misunderstood. However, Ned Batchelder’s 2012 PyCon US talk &quot;Pragmatic 
Unicode, or How Do I Stop the Pain?&quot; is an excellent introduction to 
Unicode, and you can find it at <a>https://youtu.be/sgHbC6udIqc/</a>. 
Appendix B gives a full list of Unicode characters you can use in your Python 
programs.</p>

#### To Do
<p>After entering the source code and running it a few times, try making 
experimental changes to it. Blackjack has several custom rules that you 
could implement.</p>
<ul>
<li>If the first two cards have the same value, a player can split them 
into two hands and wager on them separately.</li>
<li>If the player receives a “blackjack” (the ace of spades and a black 
jack) for their first two cards, the player wins a ten-to-one payout.</li>
</ul>
<p>You can find out more about the game from <a>https://en.wikipedia.
org/wiki/Blackjack</a>.</p>

## #5 Bouncing DVD Logo
<p>If you are of a certain age, you’ll remember those ancient technological 
devices called DVD players. When not playing DVDs, they would display a 
diagonally traveling DVD logo that bounced off the edges of the screen. 
This program simulates this colorful DVD logo by making it change direction 
each time it hits an edge. We’ll also keep track of how many times a logo hits 
a corner of the screen. This creates an interesting visual animation to look 
at, especially for the magical moment when a logo lines up perfectly with a 
corner.</p>

<p>You can’t run this program from your integrated development environment 
(IDE) or editor because it uses the <code>bext</code> module. Therefore, 
it must be run from the Command Prompt or Terminal in order to display 
correctly. You can find more information about the <code>bext</code> module 
at <a>https://pypi.org/project/bext/</a>.</p>

### How It Works
<p>You may remember Cartesian coordinates from your math class in school. In 
programming, the x-coordinate represents an object’s horizontal position 
and the y-coordinate represents its vertical position, just like in 
mathematics. However, unlike in mathematics, the origin point (0, 0) is in the 
upper-left corner of the screen, and the y-coordinate increases as you go 
down. The x-coordinate increases as the object moves right, just like in 
mathematics. <a href="display">Figure 5-2</a> shows the coordinate system 
for your screen.</p>
<img src="https://inventwithpython.com/bigbookpython/images/000023.png" alt="">
<figcaption><p><a id="display">Figure 5-2</a>:The origin point (0, 0) is in 
the upper left of the screen, while the x- and y-coordinates increase going 
right and down, respectively.</p></figcaption>

<p>The <code>bext</code> module’s <code>goto()</code> function works the 
same way: calling <code>bext.goto(0,0)</code> places the text cursor at the 
top left of the terminal window. We represent each bouncing DVD logo using 
a Python dictionary with the keys <code>'color'</code>, 
<code>'direction'</code>,<code>'x'</code>, and <code>'y'</code>. The values 
for the <code>'x'</code> and <code>'y'</code> are integers representing the 
logo’s position in the window. Since these values get passed to <code>bext.
goto()</code>, increasing them will move the logo right and down, while 
decreasing them will move the logo left and up.</p>

#### To Do
<ul>
<li>Change <code>NUMBER_OF_LOGOS</code> to increase the number of bouncing 
logos on the screen</li>
<li>Change <code>PAUSE_AMOUNT</code> to speed up or slow down the logos.</li>
</ul>

## #6 Caesar Cipher
<p>The Caesar cipher is an ancient encryption algorithm used by Julius 
Caesar. It encrypts letters by shifting them over by a certain number of 
places in the alphabet. We call the length of shift the <i>key</i>. For 
example, if the key is 3, then <i>A</i> becomes <i>D</i>, <i>B</i> becomes 
<i>E</i>, <i>C</i> becomes <i>F</i>, and so on. To decrypt the message, you 
must shift the encrypted letters in the opposite direction. This program 
lets the user encrypt and decrypt messages according to this algorithm.</p>

<p>In modern times, the Caesar cipher isn’t very sophisticated, but that 
makes it ideal for beginners. The program in Project 7, "Caesar Hacker" 
can brute-force through all 26 possible keys to decrypt messages, 
even if you don’t know the original key. Also, if you encrypt the message 
with the key 13, the Caesar cipher becomes identical to Project 61, "ROT 13 
Cipher".; Learn more about the Caesar cipher at <a>https://en.wikipedia.
org/wiki/Caesar_cipher</a>. If you’d like to learn about ciphers and code 
breaking in general, you can read my book <i>Cracking Codes with  
Python</i> (No Starch Press, 2018; <a>https://nostarch.com/crackingcodes/</a>).
</p>

### How It Works
<p>Like most cipher programs, the Caesar cipher works by translating 
characters into numbers, performing some math operations on those numbers, 
and translating the numbers back into text characters. In the context of 
ciphers, we call these text characters <i>symbols</i>. Symbols can include 
letters, numeric digits, and punctuation marks, each of which gets assigned 
a unique integer. In the case of the Caesar cipher program, the symbols are 
all letters, and their integers are their position in the 
<code>SYMBOLS</code> string: <code>'ABCDEFGHIJKLMNOPQRSTUVWXYZ'</code>.</p>

#### To Do
<ul>
<li>You can expand the encryptable symbols by adding characters to the 
<code>SYMBOLS</code> string.</li>
</ul>

## #7 Caesar Hacker
<p>This program can hack messages encrypted with the Caesar cipher from 
Project 6, even if you don’t know the key. There are only 26 possible keys 
for the Caesar cipher, so a computer can easily try all possible 
decryptions and display the results to the user. In cryptography, we call 
this technique a <i>brute-force attack</i>. If you’d like to learn more 
about ciphers and code breaking, you can read my book <i>Cracking Codes 
with Python</i> (No Starch Press, 2018; <a>https://nostarch.
com/crackingcodes/</a>).</p>

### How It Works
<p>Note that lines 20 to 36 in this program are nearly identical to lines 
55 to 78 in the Caesar cipher program. The hacking program implements the 
same decryption code, except that it does so in a <code>for</code> loop, 
which runs the code for every possible key.</p>

<p>Unfortunately, the hacking program isn’t sophisticated enough to 
identify when it has found the correct key. It relies on a human to read 
the output and identify which decryption produced the original English (or 
whichever written language was encrypted). Chapter 11 of the book 
<i>Cracking Codes with Python</i> (No Starch Press, 2018) details how you 
can write Python code to detect English messages.</p>

## #8 Calendar Maker
<p>This program generates printable text files of monthly calendars for the 
month and year you enter. Dates and calendars are a tricky topic in 
programming because there are so many different rules for determining the 
number of days in a month, which years are leap years, and which day of the 
week a particular date falls on. Fortunately, Python’s 
<code>datetime</code> module handles these details for you. This program 
focuses on generating the multiline string for the monthly calendar page.</p>

### How It Works
<p>Note that the <code>getCalendarFor()</code> function returns a giant 
multiline string of the calendar for the given month and year. In this 
function, the <code>calText</code> variable stores this string, which adds the 
lines, spaces, and dates to it. To track the date, the <code>currentDate</code> 
variable holds a <code>datetime.date()</code> object, which gets set to the 
next or previous date by adding or subtracting <code>datetime.
timedelta()</code> objects. You can learn about Python’s date and time 
modules by reading Chapter 17 of <i>Automate the Boring Stuff with Python</i> at 
<a>https://automatetheboringstuff.com/2e/chapter17/</a>.</p>

#### To Do
<ul>
    <li>Add text inside some of the boxes for holidays.</li>
    <li>Add text inside some of the boxes for reoccuring events.</li>
    <li>Print a "mini" calendar that has dates without boxes.</li>
</ul>

## #9 Carrot in a Box
<p>This is a simple and silly bluffing game for two human players. Each 
player has a box. One box has a carrot in it, and each player wants to have 
the carrot. The first player looks in their box and then tells the second 
player they either do or don’t have the carrot. The second player gets to 
decide whether to swap boxes or not.</p>

<p>The ASCII art in the code makes typing this program take a while (though 
copying and pasting the ASCII art can speed up the task), but this project 
is good for beginners because it is straightforward, with minimal looping 
and no defined functions.</p>

### How It Works
<p>This program relies on the second player closing their eyes so they 
don’t see the contents of the first player’s box. In order to keep the 
second player from seeing the box contents after this step, we need to find 
a way to clear the screen. Line 83 does this with <code>print('\n' * 
100)</code>. This prints 100 newline characters, causing the previously 
printed content to scroll up and out of view. This keeps the second player 
from accidentally seeing what was only intended for the first player. While 
the second player could always scroll up to see this text, it’d be obvious 
to the first player, who’s sitting right next to them, that they had done 
so.</p>

<p>On lines 114, 130, and 142, the spacing of the vertical lines may look 
incorrect, but the program replaces the curly braces with the string 
<code>'RED '</code> (with a space at the end) or <code>'GOLD'</code>. The four 
characters in these strings will cause the rest of the box’s vertical lines 
to line up with the rest of the ASCII-art image.</p>

#### To Do
<ul>
<li>Change the ASCII art for the boxes and carrots to something more 
ornate.</li>
<li>Add a "would you like to play again?" feature that lets the players 
play again while keeping score.</li>
<li>Add a third player that the second player must bluff to.</li>
</ul>

## #10 Cho-Han
<p>Cho-han is a die game played in gambling houses of feudal Japan. Two 
six-sided dice are rolled in a cup, and gamblers must guess if the sum is 
even (cho) or odd (han). The house takes a small cut of all winnings. The 
simple random number generation and basic math used to determine odd or 
even sums make this project especially suitable for beginners. More 
information about Cho-han can be found at <a>https://en.wikipedia.
org/wiki/Cho-han</a>.</p>

### How It Works
<p>The <code>random.randint(1, 6)</code> call returns a random integer 
between <code>1</code> and <code>6</code>, making it ideal for representing a 
six-sided die roll. However, we also need to display the Japanese words for 
the numbers one to six. Instead of having an <code>if</code> statement followed by 
five <code>elif</code> statements, we have a dictionary, stored in 
<code>JAPANESE_NUMBERS</code>, that maps the integers <code>1</code> to 
<code>6</code> to strings of the Japanese words. This is how line 57’s 
<code>JAPANESE_NUMBERS[dice1]</code> and <code>JAPANESE_NUMBERS
[dice2]</code> can display the Japanese words for the dice results in just 
one line of code.</p>

#### To Do
<ul>
<li>Implement one of the variations of this game, described in the 
Wikipedia article, where multiple players bet against each other. Add 
computer-controlled gamblers with their own purses to play against.</li>
<li>Add extra bonuses for certain rolls, such as 7 or snake eyes.</li>
<li>Allow the player to bet on a specific number to get a bonus to their 
wager.</li>
</ul>

## #11 Clickbait Headline Generator
<p>Our website needs to trick people into looking at advertisements! But 
coming up with creative, original content is too hard. Luckily, with the 
clickbait headline generator, we can make a computer come up with millions 
of outrageous fake headlines. They’re all low quality, but readers don’t 
seem to mind. This program generates as many headlines as you need from a 
Mad Libs–style template.</p>

<p>There’s a lot of text in this program for the headline templates, but the 
code itself is straightforward and suitable for beginners.</p>

### How It Works
<p>This program has several functions for generating different kinds of 
clickbait headlines. Each of them gets random words from 
<code>STATES</code>, <code>NOUNS</code>,<code>PLACES</code>, 
<code>WHEN</code>, and other lists. The functions then insert these words 
into a template string with the <code>format()</code> string method before 
returning this string. This is like a “Mad Libs” activity book, except the 
computer fills in the blanks, allowing the program to generate thousands of 
clickbait headlines in seconds.</p>

#### To Do
<ul>
<li>Add additional types of clickbait headlines.</li>
<li>Add new categories of words, beyond <code>NOUNS</code>, 
<code>STATES</code>, and so on.</li>
</ul>

## #12 Collatz Sequence
<p>The Collatz sequence, also called the 3n + 1 problem, is the simplest 
impossible math problem. (But don’t worry, the program itself is easy 
enough for beginners.) From a starting number, <i>n</i>, follow three rules 
to get the next number in the sequence:
<ol>
<li>If <i>n</i> is even, the next number <i>n</i> is <i>n</i> / 2.</li>
<li>If <i>n</i> is odd, the next number <i>n</i> is <i>n</i> * 3 + 1.</li>
<li>If <i>n</i> is 1, stop. Otherwise, repeat.</li>
</ol>
<p>It is generally thought, but so far not mathematically proven, that every 
starting number eventually terminates at 1. More information about the 
Collatz sequence can be found at <a>https://en.wikipedia.
org/wiki/Collatz_conjecture</a>.</p>

### How It Works
<p>The <code>%</code> mod operator can help you determine if a number is 
even or odd. Remember that this operator is a sort of “remainder” operator. 
While 23 divided by 7 is 3-remainder-2, 23 mod 7 is simply 2. Even numbers 
divided by 2 have no remainder, while odd numbers divided by 2 have a 
remainder of 1. When <code>n</code> is even, the condition in <code>if n % 
2 == 0:</code> on line 33 evaluates to <code>True</code>. When 
<code>n</code> is odd, it evaluates to <code>False</code>.</p>

## #13 Conway's Game of Life
<p>Conway’s Game of Life is a cellular automata simulation that follows 
simple rules to create interesting patterns. It was invented by 
mathematician John Conway in 1970 and popularized by Martin Gardner’s 
“Mathematical Games” column in <i>Scientific American</i>. Today, it’s a 
favorite among programmers and computer scientists, though it’s more an 
interesting visualization than a true “game.” The two-dimensional board has 
a grid of “cells,” each of which follows three simple rules:
<ol>
<li>Living cells with two or three neighbors stay alive in the next step of 
the simulation.</li>
<li>Dead cells with exactly three neighbors become alive in the next step of 
the simulation.</li>
<li>Any other cell dies or stays dead in the next step of the simulation.
</li>
</ol>
<p>The living or dead state of the cells in the next step of the simulation 
depends entirely on their current state. The cells don’t “remember” any 
older states. There is a large body of research regarding the patterns that 
these simple rules produce. Tragically, Professor Conway passed away of 
complications from COVID-19 in April 2020. More information about Conway’s 
Game of Life can be found at <a>https://en.wikipedia.
org/wiki/Conway%27s_Game_of_Life</a>, and more information about Martin 
Gardner at <a>https://en.wikipedia.org/wiki/Martin_Gardner</a>.</p>

### How It Works
<p>The state of the cells is stored in dictionaries in the 
<code>cells</code> and <code>nextCells</code> variables. Both dictionaries 
have <code>(x, y)</code> tuples for keys (where <code>x</code> and 
<code>y</code> are integers), <code>'O'</code> for living cells, and 
<code>' '</code> for dead cells. Lines 40 to 44 are set up to print a 
representation of these dictionaries onto the screen. The <code>cells</code> 
variable’s dictionary represents the current state of the cells, while 
<code>nextCells</code> stores the dictionary for the cells in the next step 
in the simulation.</p>

#### To Do
<ul>
<li>Adjust the percentage of cells that start as living, instead of always using 50 percent.</li>
<li>Add the ability to read in the initial state from a text file, so the user can edit the starting cell states manually.</li>
</ul>

## #14 Countdown
<p>This program displays a digital timer that counts down to zero. Rather 
than render numeric characters directly, the <i>sevseg.py</i> module from 
Project 64, “Seven-Segment Display Module,” generates the drawings for each 
digit. You must create this file before the Countdown program can work. 
Then, set the countdown timer to any number of seconds, minutes, and hours 
you like. This program is similar to Project 19, “Digital Clock.”</p>

### How It Works
<p>After running <code>import sevseg</code>, you can call the <code>sevseg.
getSevSegStr()</code> function to get a multiline string of the seven 
segment digits. However, the Countdown program needs to display a colon 
made out of asterisks in between the hours, minutes, and seconds. This 
requires splitting up the three lines of the multiline strings for these 
digits into three separate strings with the <code>splitlines()</code> 
method.</p>

#### To Do
<ul>
<li>Prompt the user to enter the starting countdown time.</li>
<li>Let the user enter a message to display at the end of the countdown.</li>
</ul>

## #15 Deep Cave
<p>This program is an animation of a deep cave that descends forever into 
the earth. Although short, this program takes advantage of the scrolling nature 
of the computer screen to produce an interesting and unending visualization, 
proof that it doesn’t take much code to produce something fun to watch. 
This program is similar to Project 58, “Rainbow.”</p>

### How It Works
<p>This program takes advantage of the fact that printing new lines 
eventually causes the previous lines to move up the screen. By printing a 
slightly different gap on each line, the program creates a scrolling 
animation that looks like the viewer is moving downward.</p>

<p>The number of hashtag characters on the left side is tracked by the 
<code>leftWidth</code> variable. The number of spaces in the middle is 
tracked by the <code>gapWidth</code> variable. The number of hashtag 
characters on the right side is calculated from <code>WIDTH - gapWidth - 
leftWidth</code>. This ensures that each line is always the same width.</p>

## #16 Diamonds
<p>This program features a small algorithm for drawing ASCII-art diamonds 
of various sizes. It contains functions for drawing either an outline or 
filled-in-style diamond of the size you dictate. These functions are good 
practice for a beginner; try to understand the pattern behind the diamond 
drawings as they increase in size.</p>

### How It Works
<p>A helpful approach to creating this program yourself is to “draw” 
diamonds of several sizes in your editor first and then figure out the 
pattern they follow as the diamond gets bigger. This technique will help 
you realize that each row of an outline diamond has four parts: the number 
of leading spaces, the exterior forward slash, the number of interior 
spaces, and the exterior backslash. Filled diamonds have several interior 
forward slashes and backslashes rather than interior spaces. Cracking this 
pattern is how I wrote <i>diamonds.py</i>.</p>

#### To Do
<ul>
<li>Create other shapes: triangles, rectangles, and rhombuses.</li>
<li>Output the shapes to a text file instead of the screen.</li>
</ul>

## #17 Dice Math
<p>This math quiz program rolls two to six dice whose sides you must add up 
as quickly as possible. But this program operates as more than just 
automated flash cards; it draws the faces of the dice to random places on 
the screen. The ASCII-art aspect adds a fun twist while you practice 
arithmetic.</p>

### How It Works
<p>The dice on the screen are represented by a dictionary stored in the 
<code>canvas</code> variable. In Python, tuples are similar to lists, but their 
contents cannot be changed. The keys to this dictionary are <code>(x, y)
</code> tuples marking the position of a die’s top left corner, while the 
values are one of the “dice tuples” in <code>ALL_DICE</code>. You can see in 
lines 28 to 80 that each dice tuple contains a list of strings, which 
graphically represents one possible die face, and an integer of how many 
pips are on the die face. The program uses this information to display the 
dice and calculate their sum total.</p>

<p>Lines 174 to 177 render the data in the canvas dictionary on the screen in 
a manner similar to how Project 13, “Conway’s Game of Life,” renders cells 
on the screen.</p>

#### To Do
<ul>
<li>Redesign the ASCII-art dice faces.</li>
<li>Add dice faces with seven, eight, or nine pips.</li>
</ul>

## #18 Dice Roller
<p><i>Dungeons & Dragons</i> and other tabletop role-playing games use special 
dice that can have 4, 8, 10, 12, or even 20 sides. These games also have a 
specific notation for indicating which dice to roll. For example, 3d6 means 
rolling three six-sided dice, while 1d10+2 means rolling one ten-sided die 
and adding a two-point bonus to the roll. This program simulates this dice 
rolling, in case you forgot to bring your own. It can also simulate rolling 
dice that don’t physically exist, such as a 38-sided die.</p>

### How It Works
<p>Most of the code in this program is dedicated to ensuring that the input 
the user entered is properly formatted. The actual random dice rolls 
themselves are simple calls to <code>random.randint()</code>. This function 
has no bias: each integer in the range passed to it is equally likely to be 
returned. This makes <code>random.randint()</code> ideal for simulating 
dice rolls.</p>

#### To Do
<ul>
<li>Add a multiplication modifier to complement the addition and subtraction modifier.</li>
<li>Add the ability to automatically remove the lowest die roll.</li>
</ul>

## #19 Digital Clock
<p>This program displays a digital clock with the current time. Rather than 
render numeric characters directly, the <i>sevseg.py</i> module from 
Project 64, “Seven-Segment Display Module,” generates the drawings for each 
digit. This program is similar to Project 14, “Countdown.”</p>

### How It Works
<p>The digital clock program looks similar to Project 14, “Countdown.” Not 
only do they both import the <i>sevseg.py</i>i module, but they must split 
up the multiline strings returned by <code>sevseg.getSevSegStr()</code> 
with the <code>splitlines()</code> method. This allows us to put a colon 
made of asterisks in between the digits for the hour, minute, and second 
sections of the clock. Compare this code with the code in Countdown to see 
how it is similar and how it is different.</p>

## #20 Digital Stream
<p>This program mimics the “digital stream” visualization from the science 
fiction movie <i>The Matrix</i>. Random beads of binary “rain” stream up from 
the bottom of the screen, creating a cool, hacker-like visualization. 
(Unfortunately, due to the way text moves as the screen scrolls down, it’s 
not possible to make the streams fall downward without using a module such 
as <code>bext</code>.)</p>

### How It Works
<p>Like Project 15, “Deep Cave,” this program uses the scrolling caused by 
<code>print()</code> calls to create an animation. Each column is 
represented by an integer in the columns list: <code>columns[0]</code> is 
an integer for the leftmost column, <code>columns[1]</code> is an integer 
for the column to the right of that one, and so on. The program initially 
sets these integers to <code>0</code>, meaning it prints <code>' '</code> 
(an empty space string) instead of a stream in that column. Randomly, it 
changes each integer to a value between <code>MIN_STREAM_LENGTH</code> and 
<code>MAX_STREAM_LENGTH</code>. That integer decreases by <code>1</code> each 
time a line is printed. As long as a column’s integer is greater than 
<code>0</code>, the program prints a random <code>1</code> or <code>0</code> in 
that column. This produces the “digital stream” effect you see on the 
screen.</p>

#### To Do
<ul>
<li>Include characters besides just 1s and 0s.</li>
<li>Include shapes besides lines, including rectangles, triangles, and 
diamonds.</li>
</ul>

## #21 DNA Visualization
<p>Deoxyribonucleic acid is a tiny molecule that exists in every cell of 
our bodies and contains the blueprint for how our bodies grow. It looks 
like a <i>double helix</i> (a sort of twisted ladder) of pairs of nucleotide 
molecules: guanine, cytosine, adenine, and thymine. These are represented 
by the letters G, C, A, and T. DNA is a long molecule; it’s microscopic, 
but if it were stretched out, its 3 billion base pairs would be 2 meters 
long! This program is a simple animation of DNA.</p>

### How It Works
<p>Similar to Project 15, “Deep Cave,” and Project 20, “Digital Stream,” 
this program creates a scrolling animation by printing strings from the 
<code>ROWS</code> list. The AT and CG pairs are inserted into each string 
with the <code>format()</code> string method.</p>

## #22 Ducklings
<p>This program creates a scrolling field of ducklings. Each duckling has 
slight variations: they can face left or right and have two different body 
sizes, four types of eyes, two types of mouths, and three positions for 
their wings. This gives us 96 different possible variations, which the 
Ducklings program produces endlessly.</p>

### How It Works
<p>This program represents ducklings with a <code>Duckling</code>code> class. 
The random features of each ducking are chosen in the <code>__init__()</code> 
method of this class, while the various body parts of each duckling are 
returned by the <code>getHeadStr()</code>, <code>getBodyStr()</code>, and 
<code>getFeetStr()</code> methods.</p>

## #64 Seven-Segment Display Module
<p>A seven-segment display is a type of LCD component used to display numbers in pocket calculators, microwave ovens, and other small electronic devices. Through different combinations of seven line-shaped segments in an LCD, a seven-segment display can represent the digits 0 through 9. They look like this:</p>
<code>
   __         __    __          __    __   __    __    __
  |  |    |   __|   __|  |__|  |__   |__     |  |__|  |__|
  |__|    |  |__    __|     |   __|  |__|    |  |__|   __|
</code>
<p>The benefit of this program is that other programs can import it as a 
module. Project 14, “Countdown,” and Project 19, “Digital Clock,” import 
the sevseg.py file so they can use its <code>getSevSegStr()</code> function.
You can find more information about seven-segment displays and other 
variations at <a>https://en.wikipedia.org/wiki/Seven-segment_display</a>.</p>

### How It Works
<p>The <code>getSevSegStr()</code> function first creates a list of three 
strings. The strings represent the top, middle, and bottom row of the 
numeric digits. Lines 27 to 75 have a long list of <code>if-elif</code> 
statements for each digit (and the decimal point and minus sign) that 
concatenates the rows of each digit to these strings. These three strings 
are joined together with newlines on line 84 so that the function returns a single multiline string suitable to pass to <code>print()</code>.</p>

#### To Do
<ul>
<li>Create new fonts for numbers, such as using five rows and the block 
character string returned by <code>chr(9608)</code>.</li>
<li>Look at the Wikipedia article for seven-segment displays to find out 
how to display letters and then add those to <i>sevseg.py</i>.</li>
<li>Learn about sixteen-segment displays from <a>https://en.wikipedia.
org/wiki/Sixteen-segment_display</a> and create a <i>sixteenseg.py</i> module to generate numbers in that style.</li>
</ul>