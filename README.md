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