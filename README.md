# The Big Book of Small Python Projects

## Introduction
<p>This curated collection of simple Python projects lets you dive right in 
and make digital art, games, animations, number-crunching tools and more – 
right away! Forget standard step-by-step tutorials; instead, author Al 
Sweigart takes a learn-by-doing approach that provides you with over 80 
programs to manually copy, run, and play with. Once you see how the code 
works, it’s time to experiment with your own changes and practice 
re-creating them yourself.</p>

<p>Each project is a standalone mini-chapter that includes a sample run of 
the program’s output, the source code, and suggestions for customization. 
Whether it’s a vintage screensaver, a snail-racing game, a clickbait 
headline generator, or animated strands of your DNA, these simple, 
text-based programs are small – limited to 256 lines of code or less – and 
designed to be self-contained in a single source-code file so you can 
easily post and share them online.</p>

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
<br>|A&nbsp&nbsp&nbsp&nbsp|&nbsp&nbsp|10&nbsp&nbsp|<br>
|&nbsp&nbsp♣&nbsp&nbsp|&nbsp&nbsp|&nbsp&nbsp♦&nbsp&nbsp|
<br>|__A|&nbsp&nbsp|_10|<br>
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
mathematics. <a>Figure 5-2</a> shows the coordinate system 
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
the numbers one to six. Instead of having an <code>if</code> statement 
followed by five <code>elif</code> statements, we have a dictionary, stored in 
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
<li>Adjust the percentage of cells that start as living, instead of always 
using 50 percent.</li>
<li>Add the ability to read in the initial state from a text file, so the 
user can edit the starting cell states manually.</li>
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
<li>Add a multiplication modifier to complement the addition and 
subtraction modifier.</li>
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

## #23 Etching Drawer
<p>When you move a pen point around the screen with the WASD keys, the 
etching drawer forms a picture by tracing a continuous line, like the <i>Etch 
A Sketch</i> toy. Let your artistic side break out and see what images you can 
create! This program also lets you save your drawings to a text file so you 
can print them out later. Plus, you can copy and paste the WASD movements 
of other drawings into this program, like the WASD commands for the Hilbert 
Curve fractal presented on lines 6 to 14 of the source code.</p>

### How It Works
<p>Like Project 17, “Dice Math,” this program uses a dictionary stored in a 
variable named <code>canvas</code> to record the lines of the drawing. The 
keys are <code>(x, y)</code> tuples and the values are strings representing 
the line shape to draw at those x, y coordinates on the screen. A full list 
of Unicode characters you can use in your Python programs is given in 
Appendix B.</p>

<p>Line 126 has a function call to open() that passes an encoding='utf-8' 
argument. The reasons are beyond the scope of this book, but this is 
necessary for Windows to write the line characters to a text file.</p>

## #24 Factor Finder
<p>A number’s factors are any two other numbers that, when multiplied with 
each other, produce the number. For example, 2 × 13 = 26, so 2 and 13 are 
factors of 26. Also, 1 × 26 = 26, so 1 and 26 are also factors of 26. 
Therefore, we say that 26 has four factors: 1, 2, 13, and 26.</p>.

<p>If a number only has two factors (1 and itself), we call that a prime 
number. Otherwise, we call it a composite number. Use the factor finder to 
discover some new prime numbers! (Hint: Prime numbers always end with an 
odd number that isn’t 5.) You can also have the computer calculate them 
with Project 56, “Prime Numbers.”</p>

<p>The math for this program isn’t too heavy, making it an ideal project for 
beginners.</p>

### How It Works
<p>We can tell if a number is a factor of another number by checking if the 
second number evenly divides the first number. For example, 7 is a factor 
of 21 because 21 ÷ 7 is 3. This also gives us another of 21’s factors: 3. 
However, 8 is not a factor of 21 because 21 ÷ 8 = 2.625. The fractional 
remainder component tells us this equation did not divide evenly.</p>

<p>The <code>%</code> mod operator will perform division and tell us if 
there’s a remainder: <code>21 % 7</code> evaluates to <code>0</code>, 
meaning there is no remainder and 7 is a factor of 21, whereas <code>21 % 
8</code> evaluates to <code>1</code>, a nonzero value, meaning that 
it isn’t a factor. The factor finder program uses this technique on line 35 
to determine which numbers are factors.</p>

<p>The <code>math.sqrt()</code> function returns the square root of the number 
passed to it. For example, <code>math.sqrt(25)</code> returns <code>5.0</code> 
because 5 times itself is 25, making it the square root of 25.</p>

## #25 Fast Draw
<p>This program tests your reaction speed: press Enter as soon as you see 
the word DRAW. But careful, though. Press it before DRAW appears, and you 
lose. Are you the fastest keyboard in the west?</p>

### How It Works
<p>The <code>input()</code> function pauses the program while waiting for 
the user to enter a string. This simple behavior means that we can’t create 
real-time games with just <code>input()</code>. However, your programs will 
buffer keyboard input, meaning that if you pressed the C, A, and T keys 
before <code>input()</code> is called, those characters will be saved, and 
they’ll appear immediately once <code>input()</code> executes.</p>

<p>By recording the time just before the <code>input()</code> call on line 
22 and the time just after the <code>input()</code> call on line 24, we can 
determine how long the player took to press ENTER. However, if they pressed 
enter before <code>input()</code> was called, the buffered enter press 
causes <code>input()</code> to return immediately (usually in about 3 
milliseconds). This is why line 26 checks if the time was less than 0.01 
seconds, or 10 milliseconds, to determine that the player pressed enter too 
soon.</p>

## #64 Seven-Segment Display Module
<p>A seven-segment display is a type of LCD component used to display 
numbers in pocket calculators, microwave ovens, and other small electronic 
devices. Through different combinations of seven line-shaped segments in an 
LCD, a seven-segment display can represent the digits 0 through 9. They 
look like this:</p>

<pre>
   __         __    __          __    __   __    __    __
  |  |    |   __|   __|  |__|  |__   |__     |  |__|  |__|
  |__|    |  |__    __|     |   __|  |__|    |  |__|   __|
</pre>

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
are joined together with newlines on line 84 so that the function returns a 
single multiline string suitable to pass to <code>print()</code>.</p>

#### To Do
<ul>
<li>Create new fonts for numbers, such as using five rows and the block 
character string returned by <code>chr(9608)</code>.</li>
<li>Look at the Wikipedia article for seven-segment displays to find out 
how to display letters and then add those to <i>sevseg.py</i>.</li>
<li>Learn about sixteen-segment displays from <a>https://en.wikipedia.
org/wiki/Sixteen-segment_display</a> and create a <i>sixteenseg.py</i> 
module to generate numbers in that style.</li>
</ul>

# Appendix A
## Tag Index
<p>The projects in this book are marked with a set of tags that describe 
the type of program they are. The first tag indicates their size: tiny (1 
to 63 lines), short (64 to 127 lines), large (128 to 255 lines), and 
extra-large (256 lines or more). The size tags are as follows:</p>
<ol>
<li><b>tiny</b>: #3 Bitmap Message, #7 Caesar Hacker, #12 Collatz Sequence, 
#14 Countdown, #15 Deep Cave, #16 Diamonds, #19 Digital Clock, #20 Digital 
Stream, #24 Factor Finder, #25 Fast Draw, #31 Guess the Number, #32 
Gullible, #35 Hex Grid, #40 Leetspeak, #42 Magic Fortune Ball, #46 Million 
Dice Roll Statistics Simulator, #49 Multiplication Table, #50 Ninety-Nine 
Bottles, #52 Numeral Systems Counter, #56 Prime Numbers, #57 Progress Bar, 
#58 Rainbow, #60 Rock Paper Scissors (Always-Win Version), #61 ROT13 Cipher,
#65 Shining Carpet, #67 Sine Message, #72 sPoNgEcAsE, #74 Text-To-Speech 
Talker</li>
<li><b>short</b>: #1 Bagels, #2 Birthday Paradox, #5 Bouncing DVD Logo, #6 
Caesar Cipher, #8 Calendar Maker, #10 Cho-Han, #13 Conway’s Game of Life, 
#18 Dice Roller, #21 DNA Visualization, #26 Fibonacci, #29 Forest Fire Sim, 
#51 niNety nniinE BoOttels, #53 Periodic Table of the Elements, #54 Pig Latin, 
#55 Powerball Lottery, #59 Rock Paper Scissors, #64 Seven-Segment Display 
Module, #66 Simple Substitution Cipher, #69 Snail Race, #71 Sound Mimic, 
#76 Tic-Tac-Toe, #77 Tower of Hanoi, #80 Vigenère Cipher</li>
<li><b>large</b>: #4 Blackjack, #9 Carrot in a Box, #11 Clickbait Headline 
Generator, #17 Dice Math, #22 Ducklings, #23 Etching Drawer, #28 Flooder, 
#30 Four in a Row, #33 Hacking Minigame, #34 Hangman and Guillotine, #36 
Hourglass, #37 Hungry Robots, #39 Langton’s Ant, #41 Lucky Stars, #43 
Mancala, #44 Maze Runner 2D, #47 Mondrian Art Generator, #48 Monty Hall 
Problem, #62 Rotating Cube, #63 Royal Game of Ur, #68 Sliding Tile Puzzle, 
#70 Soroban Japanese Abacus, #73 Sudoku Puzzle, #75 Three-Card Monte, #78 
Trick Questions, #79 Twenty Forty-Eight, #81 Water Bucket Puzzle</li>
<li><b>extra-large</b>: #27 Fish Tank, #38 J’accuse!, #45 Maze Runner 3D</li>
</ol>

<p>The remaining tags indicate the features of the program:</p>
<ol>
<li><b>artistic</b>: #3 Bitmap Message, #5 Bouncing DVD Logo, #13 Conway’s 
Game of Life, #14 Countdown, #15 Deep Cave, #16 Diamonds, #17 Dice Math, 
#19 Digital Clock, #20 Digital Stream, #21 DNA Visualization, #22 Ducklings,
#23 Etching Drawer, #27 Fish Tank, #33 Hacking Minigame, #35 Hex Grid, #36 
Hourglass, #39 Langton’s Ant, #45 Maze Runner 3D, #47 Mondrian Art 
Generator, #58 Rainbow, #62 Rotating Cube, #65 Shining Carpet, #67 Sine 
Message, #69 Snail Race, #70 Soroban Japanese Abacus</li>
<li><b>beginner</b>: #3 Bitmap Message, #6 Caesar Cipher, #7 Caesar Hacker, #9 
Carrot in a Box, #10 Cho-Han, #11 Clickbait Headline Generator, #12 Collatz 
Sequence, #15 Deep Cave, #16 Diamonds, #20 Digital Stream, #24 Factor 
Finder, #25 Fast Draw, #31 Guess the Number, #32 Gullible, #35 Hex Grid, 
#40 Leetspeak, #42 Magic Fortune Ball, #46 Million Dice Roll Statistics 
Simulator, #49 Multiplication Table, #50 Ninety-Nine Bottles, #58 Rainbow, 
#65 Shining Carpet, #69 Snail Race, #71 Sound Mimic, #72 sPoNgEcAsE, #74 
Text-To-Speech Talker</li>
<li><b>bext</b>: #5 Bouncing DVD Logo, #27 Fish Tank, #28 Flooder, #29 Forest 
Fire Sim, #36 Hourglass, #39 Langton’s Ant, #47 Mondrian Art Generator, #58 
Rainbow</li>
<li><b>board game</b>: #30 Four in a Row, #43 Mancala, #63 Royal Game of Ur, 
#76 Tic-Tac-Toe</li>
<li><b>card game</b>: #4 Blackjack, #75 Three-Card Monte</li>
<li><b>cryptography</b>: #6 Caesar Cipher, #7 Caesar Hacker, #61 ROT13 Cipher, 
#66 Simple Substitution Cipher, #80 Vigenère Cipher</li>
<li><b>game</b>: #1 Bagels, #4 Blackjack, #9 Carrot in a Box, #10 Cho-Han, #17 
Dice Math, #25 Fast Draw, #28 Flooder, #30 Four in a Row, #31 Guess the 
Number, #33 Hacking Minigame, #34 Hangman and Guillotine, #37 Hungry Robots,
#38 J’accuse!, #41 Lucky Stars, #43 Mancala, #44 Maze Runner 2D, #45 Maze 
Runner 3D, #48 Monty Hall Problem, #59 Rock Paper Scissors, #60 Rock Paper 
Scissors (Always-Win Version), #63 Royal Game of Ur, #68 Sliding Tile 
Puzzle, #69 Snail Race, #71 Sound Mimic, #73 Sudoku Puzzle, #75 Three-Card 
Monte, #76 Tic-Tac-Toe, #77 Tower of Hanoi Puzzle, #79 Twenty Forty-Eight, 
#81 Water Bucket Puzzle</li>
<li><b>humor</b>: #11 Clickbait Headline Generator, #32 Gullible, #38 
J’accuse!, #42 Magic Fortune Ball, #55 Powerball Lottery, #60 Rock Paper 
Scissors (Always-Win Version), #78 Trick Questions</li>
<li><b>math</b>: #2 Birthday Paradox, #6 Caesar Cipher, #7 Caesar Hacker, #12 
Collatz Sequence, #17 Dice Math, #24 Factor Finder, #26 Fibonacci, #46 
Million Dice Roll Statistics Simulator, #48 Monty Hall Problem, #49 
Multiplication Table, #52 Numeral Systems Counter, #56 Prime Numbers, #62 
Rotating Cube, #66 Simple Substitution Cipher, #70 Soroban Japanese Abacus, 
#80 Vigenère Cipher, #81 Water Bucket Puzzle</li>
<li><b>maze</b>: #44 Maze Runner 2D, #45 Maze Runner 3D</li>
<li><b>module</b>: #57 Progress Bar, #64 Seven-Segment Display Module</li>
<li><b>multiplayer</b>: #41 Lucky Stars, #69 Snail Race</li>
<li><b>object-oriented</b>: #22 Ducklings, #73 Sudoku Puzzle</li>
<li><b>puzzle</b>: #1 Bagels, #33 Hacking Minigame, #34 Hangman and 
Guillotine, #38 J’accuse!, #68 Sliding Tile Puzzle, #73 Sudoku Puzzle, #77 
Tower of Hanoi Puzzle, #79 Twenty Forty-Eight, #81 Water Bucket Puzzle</li>
<li><b>science</b>: #21 DNA Visualization, #53 Periodic Table of the 
Elements</li>
<li><b>scrolling</b>: #15 Deep Cave, #20 Digital Stream, #21 DNA 
Visualization, #22 Ducklings, #50 Ninety-Nine Bottles, #51 niNety nniinE 
BoOttels, #56 Prime Numbers, #58 Rainbow</li>
<li><b>simulation</b>: #2 Birthday Paradox, #13 Conway’s Game of Life, #18 
Dice Roller, #29 Forest Fire Sim, #36 Hourglass, #39 Langton’s Ant, #46 
Million Dice Roll Statistics Simulator, #48 Monty Hall Problem, #55 
Powerball Lottery, #70 Soroban Japanese Abacus</li>
<li><b>two-player</b>: #9 Carrot in a Box, #30 Four in a Row, #43 Mancala, #63 
Royal Game of Ur, #76 Tic-Tac-Toe</li>
<li><b>word</b>: #11 Clickbait Headline Generator, #34 Hangman and Guillotine, 
#40 Leetspeak, #51 niNety nniinE BoOttels, #54 Pig Latin, #72 
sPoNgEcAsE</li>
</ol>

# Appendix B
## Character Map
<p>The <code>print()</code> function allows you to easily make any 
character you can type on the keyboard appear on the screen. However, there 
are many other characters you may like to display: the hearts, diamonds, 
clubs, and spades card suits; lines; shaded boxes; arrows; music notes; and 
so on. You can obtain string values of these characters by passing their 
numeric code, called a Unicode code point, to the <code>chr()</code> 
function. Text is stored on computers as a series of numbers, with each 
character represented by a different number. This appendix contains a list 
of such code points.</p>

### Using the chr() and ord() Functions
<p>Python’s built-in <code>chr()</code> function accepts an integer 
argument and returns a string of the number’s character. The 
<code>ord()</code> function does the opposite: it accepts a string argument 
of a single character and returns the character’s number. This number is 
the code point for the character in the Unicode standard.</p>

<p>For example, enter the following into the interactive shell:</p>

<pre>>>> chr(65)
'A'
>>> chr(66)
'B'
>>> chr(9829)
'♥'
</pre>

<p>Not all numbers are valid code points for printable characters. The 
terminal windows that show the text output of programs may be limited in 
which characters they can display. The font the terminal window uses also 
must support the character your program prints. The terminal window prints 
a Unicode replacement character,</p>

<img src="https://inventwithpython.com/bigbookpython/images/000009.png" alt="">

<p>, for any character it is unable to print.</p>

<p>Windows’ terminal window has a far more limited range of characters it 
can display. This set is known as the Windows Glyph List 4, and it appears 
in this appendix and on Wikipedia at <a>https://en.wikipedia.
org/wiki/Windows_Glyph_List_4</a>.</p>

<p>The code points for characters are often listed with a base-16 
hexadecimal number, as opposed to the base-10 decimal numbers we are used 
to. Instead of the decimal digits <code>0</code> to <code>9</code>, 
hexadecimal has the digits <code>0</code> to <code>9</code> and then 
continues with the letters <code>A</code> to <code>F</code>. Hexadecimal 
numbers are often written with a <code>0x</code> prefix to denote that the 
number that follows is in hex.</p>

<p>You can convert a decimal integer value to a string of the hexadecimal 
number with the <code>hex()</code> function. You can convert a string of the 
hexadecimal number to a decimal integer with the <code>int()</code> 
function, passing <code>16</code> as the second argument. For example, 
enter the following into the interactive shell:</p>

<pre>
>>> hex(9)
'0x9'
>>> hex(10)
'0xa'
>>> hex(15)
'0xf'
>>> hex(16)
'0x10'
>>> hex(17)
'0x11'
>>> int('0x11', 16)
17
>>> int('11', 16)
17
</pre>

<p>When calling the <code>chr()</code> function, you must pass a decimal 
integer as the argument, not a hexadecimal string.</p>

## Table of Code Points
<p>The following are all the Unicode code points in the set known as 
Windows Glyph List 4, which are the characters supported by the Windows 
terminal program, Command Prompt. Both macOS and Linux can display more 
characters than are in this list, but to keep your Python programs 
compatible, I recommend you stick to the characters in this table.</p>

<ol>
<li>32 &lt;space&gt;</li>
<li>33 !</li>
<li>34 "</li>
<li>35 #</li>
<li>36 $</li>
<li>37 %</li>
<li>38 &</li>
<li>39 '</li>
<li>40 (</li>
<li>41 )</li>
<li>42 *</li>
<li>43 +</li>
<li>44 ,</li>
<li>45 -</li>
<li>46 .</li>
<li>47 /</li>
<li>48 0</li>
<li>49 1</li>
<li>50 2</li>
<li>51 3</li>
<li>52 4</li>
<li>53 5</li>
<li>54 6</li>
<li>55 7</li>
<li>56 8</li>
<li>57 9</li>
<li>58 :</li>
<li>59 ;</li>
<li>60 <</li>
<li>61 =</li>
<li>62 ></li>
<li>63 ?</li>
<li>64 @</li>
<li>65 A</li>
<li>66 B</li>
<li>67 C</li>
<li>68 D</li>
<li>69 E</li>
<li>70 F</li>
<li>71 G</li>
<li>72 H</li>
<li>73 I</li>
<li>74 J</li>
<li>75 K</li>
<li>76 L</li>
<li>77 M</li>
<li>78 N</li>
<li>79 O</li>
<li>80 P</li>
<li>81 Q</li>
<li>82 R</li>
<li>83 S</li>
<li>84 T</li>
<li>85 U</li>
<li>86 V</li>
<li>87 W</li>
<li>88 X</li>
<li>89 Y</li>
<li>90 Z</li>
<li>91 [</li>
<li>92 \</li>
<li>93 ]</li>
<li>94 ^</li>
<li>95 _</li>
<li>96 `</li>
<li>97 a</li>
<li>98 b</li>
<li>99 c</li>
<li>100 d</li>
<li>101 e</li>
<li>102 f</li>
<li>103 g</li>
<li>104 h</li>
<li>105 i</li>
<li>106 j</li>
<li>107 k</li>
<li>108 l</li>
<li>109 m</li>
<li>110 n</li>
<li>111 o</li>
<li>112 p</li>
<li>113 q</li>
<li>114 r</li>
<li>115 s</li>
<li>116 t</li>
<li>117 u</li>
<li>118 v</li>
<li>119 w</li>
<li>120 x</li>
<li>121 y</li>
<li>122 z</li>
<li>123 {</li>
<li>124 |</li>
<li>125 }</li>
<li>126 ~</li>
<li>161 ¡</li>
<li>162 ¢</li>
<li>163 £</li>
<li>164 ¤</li>
<li>165 ¥</li>
<li>166 ¦</li>
<li>167 §</li>
<li>168 ¨</li>
<li>169 ©</li>
<li>170 ª</li>
<li>171 «</li>
<li>172 ¬</li>
<li>173 -</li>
<li>174 ®</li>
<li>175 ¯</li>
<li>176 °</li>
<li>177 ±</li>
<li>178 ²</li>
<li>179 ³</li>
<li>180 ´</li>
<li>181 µ</li>
<li>182 ¶</li>
<li>183 ·</li>
<li>184 ¸</li>
<li>185 ¹</li>
<li>186 º</li>
<li>187 »</li>
<li>188 ¼</li>
<li>189 ½</li>
<li>190 ¾</li>
<li>191 ¿</li>
<li>192 À</li>
<li>193 Á</li>
<li>194 Â</li>
<li>195 Ã</li>
<li>196 Ä</li>
<li>197 Å</li>
<li>198 Æ</li>
<li>199 Ç</li>
<li>200 È</li>
<li>201 É</li>
<li>202 Ê</li>
<li>203 Ë</li>
<li>204 Ì</li>
<li>205 Í</li>
<li>206 Î</li>
<li>207 Ï</li>
<li>209 Ñ</li>
<li>210 Ò</li>
<li>211 Ó</li>
<li>212 Ô</li>
<li>213 Õ</li>
<li>214 Ö</li>
<li>215 ×</li>
<li>216 Ø</li>
<li>217 Ù</li>
<li>218 Ú</li>
<li>219 Û</li>
<li>220 Ü</li>
<li>221 Ý</li>
<li>223 ß</li>
<li>224 à</li>
<li>225 á</li>
<li>226 â</li>
<li>227 ã</li>
<li>228 ä</li>
<li>229 å</li>
<li>230 æ</li>
<li>231 ç</li>
<li>232 è</li>
<li>233 é</li>
<li>234 ê</li>
<li>235 ë</li>
<li>236 ì</li>
<li>237 í</li>
<li>238 î</li>
<li>239 ï</li>
<li>241 ñ</li>
<li>242 ò</li>
<li>243 ó</li>
<li>244 ô</li>
<li>245 õ</li>
<li>246 ö</li>
<li>247 ÷</li>
<li>248 ø</li>
<li>249 ù</li>
<li>250 ú</li>
<li>251 û</li>
<li>252 ü</li>
<li>253 ý</li>
<li>255 ÿ</li>
<li>256 Ā</li>
<li>257 ā</li>
<li>258 Ă</li>
<li>259 ă</li>
<li>260 Ą</li>
<li>261 ą</li>
<li>262 Ć</li>
<li>263 ć</li>
<li>268 Č</li>
<li>269 č</li>
<li>270 Ď</li>
<li>271 ď</li>
<li>272 Đ</li>
<li>273 đ</li>
<li>274 Ē</li>
<li>275 ē</li>
<li>278 Ė</li>
<li>279 ė</li>
<li>280 Ę</li>
<li>281 ę</li>
<li>282 Ě</li>
<li>283 ě</li>
<li>286 Ğ</li>
<li>287 ğ</li>
<li>290 Ģ</li>
<li>291 ģ</li>
<li>298 Ī</li>
<li>299 ī</li>
<li>302 Į</li>
<li>303 į</li>
<li>304 İ</li>
<li>305 ı</li>
<li>310 Ķ</li>
<li>311 ķ</li>
<li>313 Ĺ</li>
<li>314 ĺ</li>
<li>315 Ļ</li>
<li>316 ļ</li>
<li>317 Ľ</li>
<li>318 ľ</li>
<li>321 Ł</li>
<li>322 ł</li>
<li>323 Ń</li>
<li>324 ń</li>
<li>325 Ņ</li>
<li>326 ņ</li>
<li>327 Ň</li>
<li>328 ň</li>
<li>332 Ō</li>
<li>333 ō</li>
<li>336 Ő</li>
<li>337 ő</li>
<li>338 Œ</li>
<li>339 œ</li>
<li>340 Ŕ</li>
<li>341 ŕ</li>
<li>342 Ŗ</li>
<li>343 ŗ</li>
<li>344 Ř</li>
<li>345 ř</li>
<li>346 Ś</li>
<li>347 ś</li>
<li>350 Ş</li>
<li>351 ş</li>
<li>352 Š</li>
<li>353 š</li>
<li>354 Ţ</li>
<li>355 ţ</li>
<li>356 Ť</li>
<li>357 ť</li>
<li>362 Ū</li>
<li>363 ū</li>
<li>366 Ů</li>
<li>367 ů</li>
<li>368 Ű</li>
<li>369 ű</li>
<li>370 Ų</li>
<li>371 ų</li>
<li>376 Ÿ</li>
<li>377 Ź</li>
<li>378 ź</li>
<li>379 Ż</li>
<li>380 ż</li>
<li>381 Ž</li>
<li>382 ž</li>
<li>402 ƒ</li>
<li>710 ˆ</li>
<li>711 ˇ</li>
<li>728 ˘</li>
<li>729 ˙</li>
<li>731 ˛</li>
<li>732 ˜</li>
<li>733 ˝</li>
<li>900 ΄</li>
<li>901 ΅</li>
<li>902 Ά</li>
<li>904 Έ</li>
<li>905 Ή</li>
<li>906 Ί</li>
<li>908 Ό</li>
<li>910 Ύ</li>
<li>911 Ώ</li>
<li>912 ΐ</li>
<li>913 Α</li>
<li>914 Β</li>
<li>915 Γ</li>
<li>916 Δ</li>
<li>917 Ε</li>
<li>918 Ζ</li>
<li>919 Η</li>
<li>920 Θ</li>
<li>921 Ι</li>
<li>922 Κ</li>
<li>923 Λ</li>
<li>924 Μ</li>
<li>925 Ν</li>
<li>926 Ξ</li>
<li>927 Ο</li>
<li>928 Π</li>
<li>929 Ρ</li>
<li>931 Σ</li>
<li>932 Τ</li>
<li>933 Υ</li>
<li>934 Φ</li>
<li>935 Χ</li>
<li>936 Ψ</li>
<li>937 Ω</li>
<li>938 Ϊ</li>
<li>939 Ϋ</li>
<li>940 ά</li>
<li>941 έ</li>
<li>942 ή</li>
<li>943 ί</li>
<li>944 ΰ</li>
<li>945 α</li>
<li>946 β</li>
<li>947 γ</li>
<li>948 δ</li>
<li>949 ε</li>
<li>950 ζ</li>
<li>951 η</li>
<li>952 θ</li>
<li>953 ι</li>
<li>954 κ</li>
<li>955 λ</li>
<li>956 μ</li>
<li>957 ν</li>
<li>958 ξ</li>
<li>959 ο</li>
<li>960 π</li>
<li>961 ρ</li>
<li>962 ς</li>
<li>963 σ</li>
<li>964 τ</li>
<li>965 υ</li>
<li>966 φ</li>
<li>967 χ</li>
<li>968 ψ</li>
<li>969 ω</li>
<li>970 ϊ</li>
<li>971 ϋ</li>
<li>972 ό</li>
<li>973 ύ</li>
<li>974 ώ</li>
<li>1025 Ё</li>
<li>1026 Ђ</li>
<li>1027 Ѓ</li>
<li>1028 Є</li>
<li>1029 Ѕ</li>
<li>1030 І</li>
<li>1031 Ї</li>
<li>1032 Ј</li>
<li>1033 Љ</li>
<li>1034 Њ</li>
<li>1035 Ћ</li>
<li>1036 Ќ</li>
<li>1038 Ў</li>
<li>1039 Џ</li>
<li>1040 А</li>
<li>1041 Б</li>
<li>1042 В</li>
<li>1043 Г</li>
<li>1044 Д</li>
<li>1045 Е</li>
<li>1046 Ж</li>
<li>1047 З</li>
<li>1048 И</li>
<li>1049 Й</li>
<li>1050 К</li>
<li>1051 Л</li>
<li>1052 М</li>
<li>1053 Н</li>
<li>1054 О</li>
<li>1055 П</li>
<li>1056 Р</li>
<li>1057 С</li>
<li>1058 Т</li>
<li>1059 У</li>
<li>1060 Ф</li>
<li>1061 Х</li>
<li>1062 Ц</li>
<li>1063 Ч</li>
<li>1064 Ш</li>
<li>1065 Щ</li>
<li>1066 Ъ</li>
<li>1067 Ы</li>
<li>1068 Ь</li>
<li>1069 Э</li>
<li>1070 Ю</li>
<li>1071 Я</li>
<li>1072 а</li>
<li>1073 б</li>
<li>1074 в</li>
<li>1075 г</li>
<li>1076 д</li>
<li>1077 е</li>
<li>1078 ж</li>
<li>1079 з</li>
<li>1080 и</li>
<li>1081 й</li>
<li>1082 к</li>
<li>1083 л</li>
<li>1084 м</li>
<li>1085 н</li>
<li>1086 о</li>
<li>1087 п</li>
<li>1088 р</li>
<li>1089 с</li>
<li>1090 т</li>
<li>1091 у</li>
<li>1092 ф</li>
<li>1093 х</li>
<li>1094 ц</li>
<li>1095 ч</li>
<li>1096 ш</li>
<li>1097 щ</li>
<li>1098 ъ</li>
<li>1099 ы</li>
<li>1100 ь</li>
<li>1101 э</li>
<li>1102 ю</li>
<li>1103 я</li>
<li>1105 ё</li>
<li>1106 ђ</li>
<li>1107 ѓ</li>
<li>1108 є</li>
<li>1109 ѕ</li>
<li>1110 і</li>
<li>1111 ї</li>
<li>1112 ј</li>
<li>1113 љ</li>
<li>1114 њ</li>
<li>1115 ћ</li>
<li>1116 ќ</li>
<li>1118 ў</li>
<li>1119 џ</li>
<li>1168 Ґ</li>
<li>1169 ґ</li>
<li>8211 –</li>
<li>8212 —</li>
<li>8213 ―</li>
<li>8216 ‘</li>
<li>8217 ’</li>
<li>8218 ‚</li>
<li>8220 “</li>
<li>8221 ”</li>
<li>8222 „</li>
<li>8224 †</li>
<li>8225 ‡</li>
<li>8226 •</li>
<li>8230 …</li>
<li>8240 ‰</li>
<li>8249 ‹</li>
<li>8250 ›</li>
<li>8319 ⁿ</li>
<li>8359 ₧</li>
<li>8364 €</li>
<li>8470 №</li>
<li>8482 ™</li>
<li>8729 ∙</li>
<li>8730 √</li>
<li>8734 ∞</li>
<li>8745 ∩</li>
<li>8776 ≈</li>
<li>8801 ≡</li>
<li>8804 ≤</li>
<li>8805 ≥</li>
<li>8976 ⌐</li>
<li>8992 ⌠</li>
<li>8993 ⌡</li>
<li>9472 ─</li>
<li>9474 │</li>
<li>9484 ┌</li>
<li>9488 ┐</li>
<li>9492 └</li>
<li>9496 ┘</li>
<li>9500 ├</li>
<li>9508 ┤</li>
<li>9516 ┬</li>
<li>9524 ┴</li>
<li>9532 ┼</li>
<li>9552 ═</li>
<li>9553 ║</li>
<li>9554 ╒</li>
<li>9555 ╓</li>
<li>9556 ╔</li>
<li>9557 ╕</li>
<li>9558 ╖</li>
<li>9559 ╗</li>
<li>9560 ╘</li>
<li>9561 ╙</li>
<li>9562 ╚</li>
<li>9563 ╛</li>
<li>9564 ╜</li>
<li>9565 ╝</li>
<li>9566 ╞</li>
<li>9567 ╟</li>
<li>9568 ╠</li>
<li>9569 ╡</li>
<li>9570 ╢</li>
<li>9571 ╣</li>
<li>9572 ╤</li>
<li>9573 ╥</li>
<li>9574 ╦</li>
<li>9575 ╧</li>
<li>9576 ╨</li>
<li>9577 ╩</li>
<li>9578 ╪</li>
<li>9579 ╫</li>
<li>9580 ╬</li>
<li>9600 ▀</li>
<li>9604 ▄</li>
<li>9608 █</li>
<li>9612 ▌</li>
<li>9616 ▐</li>
<li>9617 ░</li>
<li>9618 ▒</li>
<li>9619 ▓</li>
<li>9632 ■</li>
<li>9633 □</li>
<li>9642 ▪</li>
<li>9643 ▫</li>
<li>9644 ▬</li>
<li>9650 ▲</li>
<li>9658 ►</li>
<li>9660 ▼</li>
<li>9668 ◄</li>
<li>9674 ◊</li>
<li>9675 ○</li>
<li>9679 ●</li>
<li>9688 ◘</li>
<li>9689 ◙</li>
<li>9702 ◦</li>
<li>9786 ☺</li>
<li>9787 ☻</li>
<li>9788 ☼</li>
<li>9792 ♀</li>
<li>9794 ♂</li>
<li>9824 ♠</li>
<li>9827 ♣</li>
<li>9829 ♥</li>
<li>9830 ♦</li>
<li>9834 ♪</li>
<li>9835 ♫</li>
</ol>