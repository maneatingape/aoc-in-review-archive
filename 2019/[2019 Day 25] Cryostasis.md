# \[2019 Day 25\] In Review (Cryostasis)

`Other`

Today we arrive at Santa's Reindeer-class starship.  Now dead in space.  We breach the hull to get a small droid on board to find the password to the airlock.  And thus begins ADVENT for Advent of Code.  Back in the 90s, me and a couple friends were having fun playing Infocom games together, with lots of silliness.  Discussing each move and coming up with the stupidest things.  While playing Plundered Hearts ("Swoon!"), it drove one of our younger friends to go off and play the game himself... only seriously.  It didn't take him long to hammer through, but we had a lot more fun.

This was a change of pace... for Christmas we get gifted a text adventure game to play.  So that's what I did that day.  Map the ship, collect the items (everyone gets a selection of 8 from a longer list... I remember discussions that day collecting the list) and discover the traps (everyone gets the full set of 5... it'd be a shame to miss one).  Then solve a little logic problem of matching the correct weight on the pressure plate.

I remember the first thing I solved with my input was that the mutex was the heaviest item... and carrying everything but the mutex wasn't enough.  So it was required.  The candy cane and the loom when added to the mutex made things too heavy, which ruled them out.  After which I pretty much stumbled on the answer quickly while doing tests of the rest.

I did find a second input, and that one was a little harder.  A few tests left me knowing that either mutex or candy cane was needed, and testing the mutex discovered that mutex + anything is too heavy (mutex happening to be the heaviest there too), so mutex wasn't in the solution, candy cane was.  And so on.

So it's a little logic problem, and it did feel like the heavy items were really heavy... like orders of magnitude.  Any given item was always heavier than the sum of all lighter items than it.  So it wasn't surprising when I reverse engineered things much later than the masses are essentially bit flags.

First step to reverse engineering was decoding the strings (well, I did spotted the powers of 2 table, and biggish numbers in the 4600s that I thought were likely weight related data).  The first thing the code does is output the text for the Hull Breach room, and it needs to run the decoder to do that, so just watch it run.  Strings aren't null terminated, they start with their length... the character values are shifted by `+ index + length`.  My decoder function does this:

    my $len = $code[$addr++];
    for (my $j = 0; $j < $len; $j++) {
        $ret .= chr( $code[$addr + $j] + $len + $j );
    }

With this I could run through the code and dump all the strings, getting their addresses, which allows me to find where specific routines and data are.  Like that the first statement (after setting the stack pointer) is to load the address of the first room (Hull Breach) data (3124) to print it.  Examining that area we can work out the room data structure:

    3124 - @3131 Hull Breach (name of room)
    3125 - @3143 Description of room
    3126 - 0 or 1553                               false or check inventory routine
    3127 - 0                                       NORTH
    3128 - @3252 (Crew Quarters structure)         EAST
    3129 - @3401 (Holodeck structure)              SOUTH
    3130 - 0                                       WEST
    3131 - Name length
    3131 - Name start
    ...
    3143 - Description length
    3144 - Description start
    ...

And so on.  Last two are the Checkpoint (@4457) and the Pressure Plate (@4556).

After which we get the items staring at 4601.  The structure for them is four values for each:

    +0 - location
    +1 - name
    +2 - mass (+27 + index in item table)
    +3 - 0 or address of special take routine (for traps)

The masses are 0 for traps and distinct powers of 2 for the others (bit flags), once you subtract 27 and the index.  (Both the inputs I've seen use 27 here).

The answer is encoded in a table from 1901-1933... one bit per value, determined by a threshold.  The threshold is calculated by the instruction at 1582.  The values accessed by that are hidden by storing them between functions at 2486 and 1352:

    [2483] 2106
    [2484] 0
    [2485] 0
    [2486] 89
    [2487] 109
    [2488] 1

The first three values are how a return statement is done (the other way is `2105,1,0`), and the last two are allocating stack (the start of a routine).

Both inputs I've seen, the solution is 4 items and so 4 bits.  So the threshold could be ignored if the number of bits is always 4 (just find the four largest numbers in the table).

There are a bunch of other interesting things to look at, like the parser and the function that outputs the number for the answer (doing printf).

Of course, reverse engineering isn't the only way to code a solution... you could de a little "expert system" that can play the game, build the map, knows what's a valid item, picks those up (avoiding traps), and heads to the checkpoint and does some algorithm to find the combination.  I haven't bothered doing that yet... instead I have a messy little randomizer, which I think is important to have first, because it allows me to mess with things and produce new inputs with specific characteristics (like different numbers of bits, maps that have loops, new descriptions and items) to properly test such a system.

I love this problem... it's an example of something that can only have been done in the Intcode year.  Intcode is most of what defines this year, with problems that can be treated as black boxes that just provide an interface to an unknown machine, but can also be examined.  It also gave us the experience of coding in a new language.  The problems in-between those are also really solid... we got some nice exploration of linear transformations and recursive geometries.  It was nice going through now to notice that the oxygenation maze is similar to the Universal Orbit Map, something I hadn't really thought about before.  This is probably my favourite year, part of that is that Intcode makes everything gel together into a larger experience.

⇧ **4** ⇩ (100% upvoted) · 💬 **4** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1tn7mfj/2019_day_25_in_review_cryostasis/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1tn7mfj>

---

**💬 Comments** (5 archived; Reddit counted 4) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 25, 2026, 15:26 UTC

This puzzle was a true Christmas present. I was genuinely surprised at how awesome it turned out! I initially solved this puzzle on the day I first saw it (Dec 26th because I was offline with family on the 25th) by hand via interactive exploration coupled with teaching my C intcode engine to replay an ever-growing script file to avoid typing the prefix lines that I already knew worked from the last run attempt. My C code also has a loop to try all 256 combinations of 8 inventory items once I got bored of trying to solve relative weighting myself. I didn't get my 50th star until a couple days later when finally solving day 18.

Then I wanted to solve in my m4 engine, AND make my solution generic to arbitrary inputs (I did get my hand on a second input at the time thanks to my daughter's login). One problem I initially faced was that the day 25 input was much longer than other intcode days, so merely reading it into memory with a `shift($@)` loop (inherently O(n<sup>2</sup>) in m4) was slow, taking several seconds for each restart of my code before reaching the first program output. Over the years, I've since learned tricks to speed that up, and can now parse with an O(n) pass over the input file by changing `,` into `)` when coupled with a self-feeding macro that supplies in an open-ended `(` until seeing an ending sentinel.

Next, writing a maze crawler didn't seem too bad, and automating item selection saves on typing, but each attempt at the pressure plate is an order of magnitude slower than any other motion or inventory command. So I came up with a Gray code iteration to minimize churn helped reduce runtime (one inventory change per movement attempt). But it's even faster to realize a weighted search by utilizing three buckets of heavy, essential, and unknown. All items start in unknown. Then do an iterative narrowing of the field by first checking all essentials plus one unknown item at a time to learn which are too heavy (move those to heavy, never use again), then all but one unknown to learn which ones are essential because the rest are too light on their own. That's more inventory change commands per attempt than Gray code, but less work overall since attempts are so much slower than inventory change. The first pass visits the pressure plate 8 times and sorts at least 1 item (usually more), a second pass visits 7 or fewer items (based on how many the first pass sorted), and you are guaranteed an answer within 7 passes as the unknown list shrinks (no more than 28 attempts, usually less, although I've been meaning to write a program to exhaustively test all 8! relative weightings to determine the actual average solution time by this method). Later, I learned that everyone's puzzle uses 4 of the 8 items, but a weighted search still beats 8-choose-4 = 70 guesses, which in turn beats all possible 2<sup>8</sup> = 256 guesses.

But my real problem with making my m4 solution generic to arbitrary input was that m4 lacks a native character-to-integer ASCII converter, so I needed some way to code up a generic macro that would represent the sequence of ASCII codes mapped to item 1, and so forth. I figured I could just grab this information out of the intcode file itself - which was my first foray into disassembling intcode (all earlier days I had solved just fine as a black box).  I traced execution of how output strings were produced, and quickly deciphered the function that takes an address and turns a length+decreasing integer encoding into output, to be able to grab all decoded strings out of the file in one pass (alas, the numeric answer is not a pre-coded string - that would have been too easy).

I then searched for spots in the input file that reference known string addresses, and it wasn't much longer before I had deciphered the table of rooms and table of items. But at that point it dawned on me - what happens if I rewrite memory locations in those tables,  rather than waiting for normal program operation to change it? I could already see which 8 out of 13 items were safe (0 instead of a function address) and their weights weren't too much harder (27+index+power of 2 in my input matches your finding, so at this point it appears universal to all inputs), and what changed when I take or drop an item. So poking intcode memory to manually change an item's owner between -1 and the pressure room bypasses the need to even know the item's name or current room, and sorting the items by weight meant that I could solve the pressure room in at most 8 attempts total (heaviest-to-lightest). I still haven't reverse-engineered how item weights transform into the proof-of-work answer code, but poking memory to arbitrarily change my inventory without any "take" or "drop", and reducing the number of attempts needed by trying items in a smarter order, gave a nice speedup. I also realized that if I can poke memory to change inventory, I can poke memory to rewire room connections. So up front, I change every room in the table to have the pressure plate room to the north. I can no longer BFS the maze, but I don't need to - just start intcode, then a tight loop of moving north, reading the output, tweaking inventory to warp items in or out of my possession without even knowing the item names, until the problem is solved in 8 or fewer iterations of that loop.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tn7mfj/2019_day_25_in_review_cryostasis/onsvehv/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_onsvehv)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · May 25, 2026, 15:39 UTC

>you could do a little "expert system" that can play the game, build the map, knows what's a valid item, picks those up (avoiding traps), and heads to the checkpoint and does some algorithm to find the combination.

[That is exactly what I did](https://github.com/codewhippet/AdventOfCodeWhippet-Public/blob/main/AoC2019/Puzzle25.cpp). At first I hard-coded which items were the booby traps whenever the algorithm hit a new one, but after claiming my stars I went back later and coded up an IsBoobyTrap function so the solution could recognise the trap items and recover.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tn7mfj/2019_day_25_in_review_cryostasis/onsy8pq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_onsy8pq)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 29, 2026, 12:44 UTC

I've seen two different approaches to solving the final items.  
  
[maneatingape's](https://github.com/maneatingape/advent-of-code-rust/blob/main/src/year2019/day25.rs) focuses on minimizing move/drop actions by cycling through a Gray code, while also remembering information (any take after a previous set that is already too heavy will also be too heavy without needing to move; any drop after a previous set that is already too light will also be too light). This one is highly dependent on the permutation of item weights; in my testing of the input files I have come across, picking up the items in one order solves the puzzle in just 3 takes, 7 drops, and 7 moves; but picking up the items in a different order requires 69 takes, 73 drops, and 74 moves.

[askalski's](https://github.com/Voltara/advent2019-fast/blob/master/src/day25.cpp) focuses on learning as much information as soon as possible to minimize moves, at the expense of needing more take/drop between move attempts. Across the same input files, this varies between 15 takes, 19 drops, and 13 moves, to a high of 44 takes, 48 drops, and 39 moves. It is able to guarantee a lower maximum number of moves than just Gray code exploration on the worst-case arrangement, but requires more takes/drops than the best case Gray code arrangements.

Since drop is about 1500 intcode instructions, take is about 2000 instructions, and move is about 8500 (those numbers vary based on the string lengths of the item names, and on the relative position of the item in the in-memory array), a solution that can minimize move may still emulate faster than a solution that minimizes take/drop.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tn7mfj/2019_day_25_in_review_cryostasis/ook6zau/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ook6zau)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 25, 2026, 16:25 UTC

You can tell that Eric wrote this by reusing a lot of framework from his earlier Synacor challenge - both use the same logic of encoding ASCII strings in a way that can easily be decoded with an O(n) pass over the string but where the original is not directly visible in the input file by a mere `strings` pass. And they use the same concept of an array of rooms with connections to other room indices to form the map, and an array of items with an owner being either a room or the player. You don't need to peer inside the black box to solve this day, but Synacor does require you to make at least one edit to the underlying machine outside the realm of what changes can be made in-game. What I learned on making day 25 generic helped me solve Synacor much faster when I first discovered it in 2020 after polishing up my advent of code solutions.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tn7mfj/2019_day_25_in_review_cryostasis/ont82c7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ont82c7)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · May 26, 2026, 19:43 UTC

I remember this one quite well, not the least for the way I failed to write down the solution for my sets of inputs, so just now I had the pleasure of re-doing all that, including re-discovering my three literal dead ends.

In the end, my particular maze can be solved with 12 movements and 4 takes, I just needed to skip a single "safe" item: I first collected all of them, then at the Security checkpoint I dropped them one at a time, and that was sufficient to get the final answer. (I had accidentally skipped one required cul-de-sac item on my first go, so I tried a bunch of combinations, some too heavy and some too light before noting my omission.)

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tn7mfj/2019_day_25_in_review_cryostasis/oo17w1j/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oo17w1j)</sub>
