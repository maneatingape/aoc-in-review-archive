# \[2019 Day 13\] In Review (Care Package)

`Other`

Today the Elves have sent us a version of Breakout to prevent space madness.  Apparently we're either lazy or on a massive ship like Red Dwarf, because we're not willing to go the arcade on the other side of this ship.  And so we need to build our own Intcode running arcade cabinet.  Or maybe we just wanted to do that anyways.

Part 1 is much like the previous Intcode problem.  If you have a good implementation it's a simple state machine to track the output statements (and no input function is needed).

Part 2 finally gives us a taste of what Intcode problems will be... as we don't just have to follow an input protocol, we need to come up with the values to send ourselves.  Which can be done by implementing an interface and playing the game if you want.  But this isn't a great version of Breakout, the paddle only can angle things at 45° (and also isn't controlled by a "paddle" aka potentiometer)... so we might as well hack the game to play itself.

The simplest way is just to track where the ball and paddle are (when they get drawn) and move/keep the paddle under the ball:

    sub input {
        return ($Ball[0] <=> $Paddle[0]);
    }

But what made this fun, was that it encourages finding other ways to cheat.  Just looking at the input, it's clearly in three sections.  The first has the signature values and feel of Intcode.  The second is mostly 0s, 1s, and 2s... it is very clearly the starting board layout.  The final part is a bunch of 2 digit numbers which is clearly data and there's only purpose for that, a scoring table.  The last value is a 6 digit number, which seems to only be there to verify that the input is fully received.

So, first thing to try: draw a wall at the bottom of the input.  The board layout is right there, and modifying it is easy for this (and send 0 for input when asked).  And it works.  So there's nothing special about the paddle in the code.  The code reflects off walls, including at the bottom.

Doing this with code requires finding the size of the board and the location.  You could just scan from the end for it.  I found the loops that draw the board and the less-than instruction against the sizes (x is at 47, y is at 60).  I've seen two inputs, and the code section doesn't seem variable length, resulting in the board starting at 639.  The table length is variable, because the board is different sizes for different inputs.  But, none of that was needed for this... scanning works.

That sort of thing is needed for reverse engineering the scoring.  Because the score table is the same size as the board, but it's not accessed directly.  It as transposition multiplied by one constant and adding another, taken mod the size.  There's a function to build the stack frame for a score call that sets the magic values (that starts at 601).

    my $mult = &get_value( 611 );
    my $add  = &get_value( 615 );
    my $size = &get_value( 619 );

Getting $size here is more of a validation thing.  We can compare it against the x and y dimensions from the loops as well as the expected board start (639) and the values of the table locations that we can grab from the instructions that index the tables:

    my $board = &get_const( 588 );      # indexing board instruction
    my $table = &get_const( 630 );      # indexing table instruction

The &get\_value function evaluates a set (and checks that it is one), the &get\_const is getting the immediate mode parameter (as they can be in either position) of the key add.  And so my code was filled with `warn`s and `die`s asserting that the input is what's expected.  There's multiple ways to get values, and its easy to compare them for sanity.  For example:

    die "Mismatch: start of table ($table) with end of code"    if ($table != $#Code - $size);
    die "Mismatch: start of board ($board) with end of code"    if ($board != $#Code - 2 * $size);

In the end, the scoring for a block at `($x,$y)` is:

    my $sc_off = (($y_size * $x + $y) * $mult + $add) % $size;
    $score += $Code[$table + $sc_off];

The routine that does this is at 429 to 455.  But the routine from 456 to 546 was also fun to look at.  As you see, we need `mod`, but Intcode doesn't have it.  The 456 routine does mod by repeated subtraction.  But not just a plain and simple loop... the mod is of a multiplication which can get fairly large.  And to accommodate that in a faster way, it does it in steps... first by subtracting `64 * $size` then `8 * $size` and finally `$size`.  Without that, the code would be slower.  And the run of my input is already at 550k instructions.

I just loved this one.  It reminds of back when me and my friends were hacking around exploring and modifying games.

⇧ **3** ⇩ (100% upvoted) · 💬 **4** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1tbwrrj/2019_day_13_in_review_care_package/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1tbwrrj>

---

**💬 Comments** (7 archived; Reddit counted 4) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 13, 2026, 13:25 UTC

This one was the puzzle where I first posted progress with [a screengrab video](https://repo.or.cz/aoc_eblake.git/blob/686c9bc44263e69844e42e080efeeb2a3cc70200:/2019/day13-in-barem4.mp4) (no audio) of running the solution in [barem4](https://www.reddit.com/r/adventofcode/comments/1laodlk/2019_day_13crippled_m4_solving_intcode_with_just/), as proof that you can do A LOT of things with just macro definitions and text substitution.  The output screen refreshes at about 1fps (not terribly fast, but I also didn't need to add any sleep statements compared to other languages that run frames faster than the human eye can detect).

To date, I've only ever solved the puzzle as a black box; 3.7s runtime in m4. I really should investigate adding a peephole optimization or reverse-engineering the scoring based on the positions; it might be nice to get all my (hacked) intcode solutions under 1 second runtime.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tbwrrj/2019_day_13_in_review_care_package/olkax9c/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_olkax9c)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · May 13, 2026, 21:58 UTC
>
> I did do a curses version of this on the day too in Perl.  It does have a sleep for 0.01.  Removing the sleep makes it a little too fast to watch.  Without it, early on it looks like your playing with a power-up that lets the ball trample through blocks without bouncing back.
>
> One of the nice things about using curses is that it will do the frame delta itself, as the whole point of the library was an interface to access termcap and to minimize characters sent.  Because you don't want to completely redraw things on a dumb terminal with low baud rate, you really want to minimize the I/O.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tbwrrj/2019_day_13_in_review_care_package/olnew49/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_olnew49)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · May 13, 2026, 22:32 UTC
>
> One thing that I haven't gotten around but meant to is a solution that hacks memory when input is called to just control where the ball is instead (and return 0 for the paddle).  Make it hit the 200+ blocks found in part 1 one at a time without all the silly bouncing.  
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tbwrrj/2019_day_13_in_review_care_package/olnlasp/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_olnlasp)</sub>
>
> > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 20, 2026, 16:30 UTC
> >
> > I just did that, and got a 10x speedup.  First, I traced which memory locations (less than the stack) get written most frequently, and from there dumped the memory region 379-392 on every opcode 3 to see how the memory changes between frames, and get a feel for which variables are worth tweaking. Without having to disassemble any of the functions, it was pretty easy to see that hacking memory\[388\]=x, memory\[389\]=y+1, memory\[391\]=-1 should warp the ball (picked like that for each x,y in reverse order of how the blocks were first reported before the initial opcode 3, so as to not place the ball on top of a wall); but just those three changes put me in an infloop. Rather than debug why, I made one more hack to also poke grid\[oldxy\]=0 and grid\[newxy\]=4, at which point there was enough state in place that intcode did all the rest of the collision checks and scoring, but without the dead time waiting for the ball to travel to the next brick.
> >
> > I still want to do the no-code solution where I scrape everything out of the file and run my own score loop (will probably have runtime under 15ms), but this intermediate hack of warping the ball instead of moving the paddle was fun.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tbwrrj/2019_day_13_in_review_care_package/omw4j9u/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_omw4j9u)</sub>

> **[u/weirdobserver404](https://www.reddit.com/user/weirdobserver404/)** · Jun 10, 2026, 13:14 UTC
>
> that barem4 video was unhinged. seeing intcode run on something that basically boils down to text substitution is wild. the 1fps refresh is a vibe though.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tbwrrj/2019_day_13_in_review_care_package/oqtz4w5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqtz4w5)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 13, 2026, 15:39 UTC

I got a slight speedup when I realized that the part 2 program starts by outputting the same grid as part 1; you can run the program only once instead of twice, and stop the computation of part 1 at the first read, eliminating the need to reset memory between runs and time that would be spent re-visiting the output of the initial layout.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tbwrrj/2019_day_13_in_review_care_package/oll3tou/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oll3tou)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · May 17, 2026, 15:25 UTC

Zero attempts to optimize this, it still runs (on the old Surface) in 3x the [u/maneatingape](https://www.reddit.com/user/maneatingape/) reference time, so pretty good. Doing part & 2 at once would get the delta a bit smaller.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tbwrrj/2019_day_13_in_review_care_package/ombklhp/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ombklhp)</sub>
