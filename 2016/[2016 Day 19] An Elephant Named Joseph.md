# \[2016 Day 19\] In Review (An Elephant Named Joseph)

`Other`

And so, even though we're in the middle of a heist in EBHQ, the Elves still manage to contact us for help... with their "White Elephant" party.

Now, on reading this, I immediately spotted that this was converted in a video I had seen ([Numberphile/The Josephus Problem](https://www.youtube.com/watch?v=uCsD3ZGzMgE)).  But I couldn't remember much about the video or the exact details, but I remembered that the sequence was something simple once you saw the terms.  So, I could have worked out a few by hand... but since the game in question is just linked rink operations, and I had a fondness for such things (having spent time decades go at a company where the code used them everywhere).  So it was just second nature for me to blat out:

    my @elf = (1 .. $num_elves - 1, 0);
    
    my $curr;
    for ($curr = 0; $curr != $elf[$curr]; $curr = $elf[$curr]) {
        $elf[$curr] = $elf[ $elf[$curr] ];
    }
    
    print "$num_elves: ", $curr + 1, "\n";

Cause it's just walking around a ring, deleting what's in front of you, until there's one thing.  The most unnatural thing about it for me was not using pointers, but array indices.

Runs in a second, but it's good enough to print out a bunch of the sequence, and for reference later, and a star now.  But, the real goal was seeing the sequence so I could up with the equation, and it's a simple sequence, it counts up by 2s (the odd numbers) until you have a power of 2 number of elves and resets (the video goes into details why).  Not a hard thing to calculate... remove the high bit (the biggest power of 2 less that the number... where things reset), then you just need to get the nth odd number from the remainder (2n + 1).  This is [OEIS A006257](https://oeis.org/A006257), if you want to see more (I see someone has a bit using XOR).

For part 2, I figured something similar was probably up.  So I blatted out another bit of ring code:

    my $ptr = int( $num_elves / 2 ) - 1;
    for (my $num = $num_elves; $num > 1; $num--) {
        $elf[$ptr] = $elf[ $elf[$ptr] ];
        $ptr = $elf[$ptr] if ($num % 2);
    }

Here, I'm not tracking the current elf, but the position before the next to be removed (which is also what I did in part 1, but there they were the same).  Which moves at half rate around the ring... \`$ptr\` only advances on even.

This reveals slightly more complicated pattern.  It's still counting up and resetting, but it counts by ones for a bit, then by twos, and then resets after hitting a power of 3.  Which suggests that it will have a relationship to trinary (like Josephus had to binary).  And the steps by 1s are conventient in sections were the high trit is 1 and by 2s when the high trit is 2.  So, it requires a bit more work to figure out.  Finally looking it up now, years later, I find that this is called the n-cowboy shootout problem ([A334473](https://oeis.org/A334473)).

And since this is so nice to calculate and doesn't require bit operations.  I naturally did it in dc, and it's nice and short.  Value is passed in via -eNUM of -fFILE at the beginning.

    echo -n "Part 1: "
    dc -f/tmp/input -e'8d^[2/rd3Rd3R<L]dsLx-2*1+p'
    
    echo -n "Part 2: "
    dc -f/tmp/input -e'9d^[3/rd3Rd3R<L]dsLx[+]s+d3Rd3R~rd1-5R*_3R*+d0=+p'

You can see at the end of part 1, there's a `- 2* 1+`, it's stripping the highest power two found by the loop and doing 2n + 1.  Notice that it's limited to `8d^` (8<sup>8</sup>)... if you want bigger, use `8dd*^` (8<sup>64</sup>). I do not recommend `8dd^^`.

Part 2 finds the biggest power of 3 under 9d\^ (9<sup>9</sup>).  The calculation takes the biggest power of three and the target and does \~ (divmod), breaking it into the high trit and the rest.  Then it basically does:

    result = high * rest + (high - 1) * pow + !rest * number

For my input, only the first term matters (high \* rest), because in trinary my number has a high trit of 1 (so really... just strip the high trit) and a non-zero rest, which zero the other terms.  Meaning if I assumed that was true of all inputs, my part 2 would only be 1 character more than part 1 (but note that 4000000 above starts with a 2).

This puzzle could be good for a beginner... maybe with some prompting.  Part 1 is a good little introduction to linked structures if you want to do that.  And both parts, if given a list of the number sequence, the pattern is apparent and simple (linear sections).  So a beginner probably could figure out some way to hack a function to create it, even if it's messy.  Or, at the very least, figure out their answer by hand.

⇧ **2** ⇩ (63% upvoted) · 💬 **3** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1r8tpbs/2016_day_19_in_review_an_elephant_named_joseph/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1r8tpbs>

---

**💬 Comments** (3 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 19, 2026, 15:27 UTC

Looking at my git history, my original solution in C in 2017 just brute-forced an array of over 3 million elements and ran the algorithm verbatim, completing in under half a second.  But my m4 solution in 2021 picked up on the Josephus problem (an O(1) solution to part 1) and the trinary nature of part 2 (although I admit to doing an O(log n) series of eval() calls over successive powers of 3 in decimal compared against my input value, rather than just a single eval(value, 3) to output the value in base 3) to complete in under 10ms.  Always fun when a day late in the season has a lightning-fast solution.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r8tpbs/2016_day_19_in_review_an_elephant_named_joseph/o696tlq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o696tlq)</sub>

---

**[u/Boojum](https://www.reddit.com/user/Boojum/)** · Feb 20, 2026, 08:35 UTC

Looking back at my code, I just kept it simple and went with a doubly-linked circular list.  If you just keep track of which elf is the next one to be eliminated, and completely ignore *who* is doing the eliminating, then the only real difference between Parts 1 and 2 is where you start the eliminations, and whether you skip the next elf or not based on whether the count of remaining elves is even.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r8tpbs/2016_day_19_in_review_an_elephant_named_joseph/o6e207h/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o6e207h)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Feb 20, 2026, 21:43 UTC

This was yet another puzzle where my uncommented Perl code didn't tell me \_anything\_ about what problem it is solving! Reading here I realize that it is the classic playground circle pick/elimination routine. :-)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r8tpbs/2016_day_19_in_review_an_elephant_named_joseph/o6hxuod/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o6hxuod)</sub>
