# \[2019 Day 17\] In Review (Set and Forget)

`Other`

Now back in deep space proper, we get warning of an impending solar flare.  Probably not too much of a threat, because we are 20+ AU out and the intensity will drop with inverse-square law.  But there's small robots with sensitive electronics we need to warn and the Wi-Fi's blocked so we only have some cameras and a vacuum robot to use.

Today we get to add the ASCII interface to the Intcode machine.  Sending a string is as simple as queueing up the ASCII values of the characters to send one at a time when asked.  And output comes in the form of ASCII values, or large non-ASCII values.  The cut-off between the two isn't explicitly specified... but there is a link to the Wikipedia page on ASCII with a table to show that it's 7-bit.  Although assuming 8-bit or even 16-bit would work, because these values are answer and are substantially bigger.

Part 1 is going to output a grid and halt and we're given a simple test to verify that we've implemented ASCII correctly and can parse the output.  It's finding intersections like on day 3, but on a tiny grid in a format where we don't get given the lines.  It's easy to get an answer just by scanning and checking neighbours.  But you will need to parse things as lines for part 2.

Where we modify the first address and it goes into an interactive mode.  Which I can do with `intcode -m0:2 -r input` now (the -r uses readline library... originally I didn't have that in).  This gives us access to a very different sort of AoC problem, in that we're given a little macro language to code in.  And I initially did this one by hand.  Because I like doing puzzles, and coming up with the macros by myself is something I wanted to do, before coding something to automatically solve.

An interesting thing here is that part 1's detecting of intersections puts the idea in your head that maybe this is a trapdoor dropping puzzle where we need to find a certain path as well.  And in the problem text for part 2, it gives that `10,L,8,R,6` is a valid macro, suggesting that we might need to break up a "turn-distance" pair (making things less like day 3 were it's all direction-distance pairs).  Both of which are kind of red herrings (although there may be solutions with them).  And while solving by hand, I did have them in the back of my mind, but since I'm not a computer, I went with making simplifying assumptions (until they fail).

Those would be:

* that since there is a path from beginning to end without turning at an intersection (with only forced turns), we should focus on that and not the intersections
* that the command pairs weren't going to be broken, the robot has to turn right at the start, and it's simply best if all macros start and end on the same state (start with a turn, end with a move)

So first step was making the list of the single path I'd chosen.  And that had distances only of 4, 6, and 10.  A sign that this is way to go, as turning at intersections and making more different numbers is probably not good.  And I still have the file I used to calculate from that list... It's got one move per line, and I'd start by picking a macro for A at the top, and adding blank lines to section off the parts where that occurs in the list.  Then try for a B that only left a C.  And at 4 lines for A, there was a 3 line B between two As at the start, that when sectioned off from the rest, left a single missing pattern C repeating in the holes.  It wasn't too hard to find, and it fit the character limit, and so I typed it in and got my answer.  Then wrote code to do that search.

I've never reverse engineered this one (it's easy to spot looking at the input that there's code, then ASCII values, then more code, then some data).  Just dumping the run of part 1, results in labels getting up to `$aqr`, because it's clearly calculating and building the grid out past the code in memory (29 \* 39 = 1131, which would be `aqm` in base-26).  I also has a little script to do `strings` on Intcode and here they are (they are all plain text):

    [334] Main:
    [342] Expected function name but got:
    [376] Function A:
    [389] Function B:
    [402] Function C:
    [415] Continuous video feed?
    [441] Expected R, L, or distance but got: $
    [479] Expected comma or newline but got: +
    [516] Definitions may be at most 20 characters!
    [558] ^>v<

Of course, given the path string you can also throw regex at it to make it work out how to divide things up.  It's actually really quite simple once you seen it.  Capture a group of up to 20, repeat it as much as you want, capture a second group, repeat both as much as you want, capture the third group, repeat all of them as much as you want... match the full the string and you've got the winner.

And so we get another great use for Intcode, in that you really probably weren't expecting to learn and use a new language.  And if this isn't enough of a language for you, that will be covered later.

⇧ **3** ⇩ (81% upvoted) · 💬 **3** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1tfnfbt/2019_day_17_in_review_set_and_forget/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1tfnfbt>

---

**💬 Comments** (4 archived; Reddit counted 3) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 17, 2026, 12:50 UTC

Observations from my solutions over the years - part 2 starts with the same output as part 1 so you can shave time by running only the part 2 vm. I got annoyed that part 2 redisplays the final grid before the answer even when you say n for continuous video feed (on a slow intcode machine like my barem4 solution, that is time spent twiddling thumbs; nearly half of my 30 second runtime was just to ignore all that unwanted output - unless I break the black box and poke memory to bypass it). I also was annoyed that m4 does not have a built-in converter to or from ascii - I had to implement conversion tables myself.

But automating compression was fun - I determined that testing 3 nested loops of 5 downto 2 inclusive turn/length pairs inclusive would always work at finding an answer (6 was too long to fit string lengths, and 1 is too short to do enough compression). I do remember seeing one upping the ante post where the only possible solution splits up a line mid-sequence and not all of ABC started with a turn - but the official inputs aren't that mean.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tfnfbt/2019_day_17_in_review_set_and_forget/omardd7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_omardd7)</sub>

---

**[u/Crespyl](https://www.reddit.com/user/Crespyl/)** · May 17, 2026, 22:22 UTC

I just want to say that I've been really enjoying these review posts; 2019 was my first year of AoC, and it's still my favorite thanks to the Intcode puzzles.  I never finished Synacore while it was online, but AoC 2019 was the closest I got to the high of working on my Synacore VM.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tfnfbt/2019_day_17_in_review_set_and_forget/omdsw0m/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_omdsw0m)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · May 18, 2026, 20:30 UTC

Looking at my old Rust code I obviously stopped as soon as I got the answers, leaving all the debug tracing enabled. Just commenting out all of that dropped my runtime from several milliseconds to 157 us.

The new code I had to add this day was really very minimal, just an iteration across the input string, converting each byte into an i64 and push that onto the cpu.inputs vector before calling cpu.run().

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tfnfbt/2019_day_17_in_review_set_and_forget/omjq5qy/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_omjq5qy)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 1, 2026, 18:44 UTC

I found [this link](https://www.reddit.com/r/adventofcode/comments/ebstnb/2019_day_17_clearing_the_dust/) with a nice visualization, and more importantly, a nice hint on reverse-engineering the scoring. If you trace which memory locations are written most frequently, all versions of the input file that I have encountered write periodically to location 438, with a value that increments by adding the x\*y of the current location on the grid as it crawls through execution of your compression script, before that location is then output as the final answer to part 2. And the grid itself is stored in the second data block as a run-length-encoded string, which is expanded out to later memory and then the starting position superimposed on top. So you can directly decode that data (be sure you know how wide the lines are, the RLE can cross line boundaries) and then count up your own x\*y sum without having to execute any intcode.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tfnfbt/2019_day_17_in_review_set_and_forget/op6d9xv/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_op6d9xv)</sub>
