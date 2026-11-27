# \[2025 Day 1\] In Review (Secret Entrance)

`Other`

And so we arrive to last years problems, and the first year with only 12 days.  The Elves have learned project management, and so we don't have a regular Christmas emergency... it's just that all the Elves are assigned tasks and there's no one left to decorate the North Pole.  And so that falls to us.  Arriving at the secret entrance to the base, we discover that the password has been changed, and so our first task will be getting it out of the safe.

The input for this one is a list of turns for the lock, one per line (4780 in my input)... a little more complicated than just numbers as they start with L or R (left is towards lower, so the numbers go clockwise).  We want to find out the number of times that a move ends on 0 for part 1, and for part 2 we invoke method 0x434C49434B (packed ASCII for CLICK), which involves also counting the times 0 occurs during moves.  This can happen multiple times in a move, over as 900 of the lines in my input involve 3-digit numbers.

This is a typical day 1 problem, it involves a little more than just numbers in the parsing, and simple operations with them... in this case adding modulo 100.  And so my quick part 1 was just:

    my $pos = 50;
    my @turns = map { y#LR#- #; $pos = ($pos + $_) % 100 } <>;

    say "Part 1: ", scalar grep { !$_ } @turns;

Part 2 involves some trickiness.  I tried to be fast and quick, and got caught with a wrong answer and needed to debug.  I can't remember exactly what caught me.  This is a case for "discretion is the better part of valour"... if I had gone with basic brute force (looping to do one click at a time) I probably would have gotten it correct the first time.  But I was trying for a fastish time and so I wasn't thinking things completely through.  And there are things to worry about.

First is the fact that many moves involve going around multiple times.  If you didn't notice those in input (they are buried a bit in mine... more than 100 in from either end), you could miss that you want the full `divmod`... add the div and adjust/add with the remainder.

Second, you need to make sure you aren't double counting ending and starting at a 0.  In the end I did this:

    # Multiple rotations
    $part2 += int(abs($move) / 100);
    $move = $move % (100 * ($move <=> 0));  # mod maintaining direction (sign)

    # Move through/to 0 (but not from, as that would double count)
    my $new_pos = $pos + $move;
    $part2++ if ($pos and !(0 < $new_pos < 100));

That "mod maintaining direction" comment comes from the fact that I looked in `perlop` for the behaviour of `%` in Perl with negative values.  That's a portability issue in a lot of places... languages may default to hardware (which can vary).  With Perl it is defined, unless you're using `use integer` which gives direct access to `%` from your C compiler, which may be different.  In the case of the three languages I mostly do in AoC, Perl and GNU Smalltalk are the same, but dc behaves different.

And, of course, I did a solution for dc (maintaining always doing day 1 in it at least... 2025 is the first year I actually did a dc solution on every day).  My initial solution used `?` to read the lines in order for processing... but with the addition of `tac` in front to reverse the input lines, it's easy to convert to the newer dc (and we need to get rid of the L/R by just making these negative/positive numbers):

    echo -n "Part 1: "
    tac input | tr 'LR' '_ ' | dc -f- -e'0[r1+r]sP50[3R+A0%d0=Pz2<M]dsMxrp'

    echo -n "Part 2: "
    tac input | tr 'LR' '_ ' | dc -f- -e'0[0*]sZ50[3RA0~rd*v4R+_3Rrd3R+d1r0<Zrd1rA0>Z3R+3R0=Z3R+rA0d3R+r%z2<M]dsMxrp'

For my Smalltalk solution I decided on doing things a bit differently.  I read the input, summing things up as a prefix array without the mod (the last value for my input is around -8800):

    pos := 50.
    stops := (stdin lines contents collect: [:line |
                | mag |
                mag := line allButFirst asNumber.
                pos := pos + (line first == $L ifTrue: [mag negated] ifFalse: [mag]).
             ]) asOrderedCollection addFirst: 50; yourself.

Then I used my "chain" iterator (which works "between" adjacent pairs of the list) to get a count of zeros for each step (by taking the difference in the number of 100s):

    zeros := stops chain: [:a :b |
                (b > a) ifTrue:  [((a // 100) - (b // 100)) abs]
                        ifFalse: [((a negated // 100) - (b negated // 100)) abs]
             ].

Then I extracted the answers from these:

    ('Part 1: %1' % {stops count: [:s | (s \\ 100) == 0]}) displayNl.
    ('Part 2: %1' % {zeros sum}) displayNl.

Maybe not the best, but at least a bit different.  When doing multiple languages, with these simple early day problems, it's good to find alternate approaches to keep things interesting.

⇧ **8** ⇩ (100% upvoted) · 💬 **11** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1xkw7xs/2025_day_1_in_review_secret_entrance/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1xkw7xs>

---

**💬 Comments** (11 archived) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Nov 1, 2026, 07:37 UTC

For the reasons you mention — the subtlety of having to figure out multiple turns and remember the direction, and that div/mod works differently in different languages or on different architectures — I think this was a lot harder than a usual day 1 problem. I certainly had to spend time carefully writing down all the possible situations, which I don't normally do on day 1.

I solved it by keeping a state of "raw dial value" (not divided or modded), "raw DIV 100" (the number of full turns which is negative in C for net left), and "raw MOD 100 == 0" (is the dial at zero right now?). Then for each line: save the old state, calculate the new state, count the zeroes naively:

    zero1 += cur.zero;
    zero2 += (cur.full - old.full) * dir;

and adjust `zero2` according to these tables where `od` = old dial, `cd` = current dial, `oz` = old zero, `cz` = current zero:

     R   |  cd<0   cd=0   cd>0
    -----+---------------------
    od<0 | +cz-oz  +1-oz  +1-oz
    od=0 |    -      -      0
    od>0 |    -      -      0
    
     L   |  cd<0   cd=0   cd>0
    -----+---------------------
    od<0 |    0      -      -
    od=0 |    0      -      -
    od>0 |  +1-oz  +1-oz +cz-oz

which, in a Kernaugh diagram sort of way, comes down to:

    if (dir * cur.dial < 0)
        // Increasing while negative, or decreasing while positive
        // (=select first column for R, last column for L)
        zero2 += cur.zero - old.zero;
    else if (dir * old.dial < 0)
        // Went to or across zero
        // (=select first row for R, last row for L)
        zero2 += !old.zero;

where dir=-1 for L and +1 for R. Not so simple! But maybe I overcomplicated it. Maybe by a lot? It runs in 9 µs on an M4 chip, 45 µs on a Pi5. https://github.com/ednl/adventofcode/blob/main/2025/01.c

<sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xkw7xs/2025_day_1_in_review_secret_entrance/19rywfefgcf5x/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rywfefgcf5x)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Nov 2, 2026, 18:42 UTC
>
> Yeah, the general idea behind Kernaugh diagrams is just so useful for giving you a nice visualization to spot what cases are connected.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xkw7xs/2025_day_1_in_review_secret_entrance/19s1ibo00w5hh/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s1ibo00w5hh)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Nov 1, 2026, 13:47 UTC · edited Nov 1, 2026, 15:26 UTC

I did, like most of you(?), stumble a bit at the reverse ('L\*) corner cases, but ended up with a simple iterative solver:

    pub fn process(inp:&str) -> (i32, i32)
    {
        let mut part1 = 0;
        let mut part2 = 0;
        let mut pos = 50;
        for line in inp.lines() {
            let dir = line.as_bytes()[0];
            let len = line[1..].parse::<i32>().unwrap();
            if dir == b'L' {
                if pos == 0 {
                    part2 -= 1;
                }
                pos -= len;
                loop {
                    if pos < 0 {
                        pos += 100;
                        part2 += 1;
                    }
                    if pos >= 0 { break; }
                }
                if pos == 0 {
                    part1 += 1;
                    part2 += 1;
                }
            } else if dir == b'R' {
                pos += len;
                while pos >= 100 {
                    pos -= 100;
                    part2 += 1;
                }
                if pos == 0 {
                    part1 += 1;
                }
            }
        }
        (part1, part2)
    }

My Perl code used div/mod since there the number of source lines interpreted is more significant, but in Rust I guesstimated that there wasn't that many really large counts.

I suspect that the completely stock parsing approach is responsible for at least part of gap from 44 vs down to [u/maneatingape](https://www.reddit.com/user/maneatingape/) 24 us, but I can try to update that and/or the div/mod loop and compare again!

EDIT:

Fixing the parser to work directly on u8 dropped the time from 44 to 14.8 us.

EDIT2:

First attempt to use div/mod dropped the time all the way to 3.9 us, but the part2 answer is wrong so I don't know how much of a slowdown I'll see after fixing the 'L' logic. :-)

Anyway, these times are on my brand new local AI machine with an "AMD Ryzen AI MAX+ PRO 395 w/Radeon 8060S", 128 GB of shared CPU/GPU/NPU memory and 4 TB SSD. I had a small unexpected windfall (consulting gig) so I needed to spend part of it during the current tax year.

I just need to setup something like Qwen 2.5 or 3 coder, then see what it can do :-)

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xkw7xs/2025_day_1_in_review_secret_entrance/19rzcwo1s1y9s/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rzcwo1s1y9s)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Nov 1, 2026, 17:29 UTC
>
> (off-topic) Have a look at [/u/skeeto](https://www.reddit.com/user/skeeto/) 's lean coding harness: https://nullprogram.com/blog/2026/10/31/
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xkw7xs/2025_day_1_in_review_secret_entrance/19rzmt1z2igud/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rzmt1z2igud)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Nov 1, 2026, 21:46 UTC
> >
> > Thanks!
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xkw7xs/2025_day_1_in_review_secret_entrance/19rzya53cxigy/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rzya53cxigy)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Nov 1, 2026, 17:45 UTC · edited Nov 1, 2026, 21:02 UTC

I found this one fascinating! I read the description for Part 2, said to myself "there are far too many edge cases for me to deal with at this time of the morning", threw in an extra for loop to process the turns one click at a time and got the solution in a couple of minutes.

I *suspect* the difficulty spike on this one was accidental. I'm wiling to bet the beta testers possibly didn't struggle with the edge cases, and they also spotted the simple one-click approach. Since there's both an easy way and a 'hard' way, the conclusion would have to be that this is perfect for an early day puzzle - but I'm not sure it was anticipated how many beginners would try to stick with the 'hard' approach. I'm sure it didn't help that not all of the inputs exercised all of the edge cases, meaning that people checking the mega-thread for hints would unfortunately find solutions with identical bugs to ones that they themselves were falling foul of.

I wrote a post on how to solve this one with [no left turns](https://www.reddit.com/r/adventofcode/comments/1prqnom/2025_day_1_part_2c_no_left_turns/), which I thought was a silly but neat way of sidestepping all of the edge cases.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xkw7xs/2025_day_1_in_review_secret_entrance/19rznjmpy6hfk/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rznjmpy6hfk)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Nov 2, 2026, 08:22 UTC

This morning I woke up with the solution for the signed modulo problem in my head:

            if dir == b'L' {
                if pos > 0 {pos = 100 - pos;}
                pos += len;
                let pdiv = pos / 100;
                pos = pos % 100;
                part2 += pdiv;
                if pos > 0 {pos = 100 - pos;}
            } else { //if dir == b'R' {
                pos += len;
                let pdiv = pos / 100;
                pos = pos % 100;
                part2 += pdiv;
            }
            if pos == 0 {
                part1 += 1;
            }

  
I.e avoid it completely by making all numbers unsigned and do a mirror flip before/after every left turn!

Even on my Surface (still in bed) this runs in 8 us. :-)

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xkw7xs/2025_day_1_in_review_secret_entrance/19s0qmxfiose8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s0qmxfiose8)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Nov 2, 2026, 18:57 UTC
>
> Nice, you've independently rediscovered the same no-left-turn approach I also stumbled across!
> https://www.reddit.com/r/adventofcode/comments/1prqnom/2025_day_1_part_2c_no_left_turns/
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xkw7xs/2025_day_1_in_review_secret_entrance/19s1izlz5zu0y/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s1izlz5zu0y)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Nov 1, 2026, 11:34 UTC

This was indeed complicated for a day 1 compared to other years, but still not too hard once you figure out the corner cases. I went with a golfed m4 solution, ultimately getting it squeezed down to 196 bytes, and without ever worrying about modulus by a negative number:

    define(_,`ifelse($2,,eval($1+100),$3,1,`_(_($1+_($1%_||$2<1-)*),+_$2)',
    $3,0,`+$4_(_($1$2+($2<0&$4)*),',$2,0,`+!) _($1/)',`_($@,_($2<-$1%),
    !_(($1$2)%))')')_(_(50,translit(include(I)0,LR
    ,`-+)'))

For every line of input, I tracked an accumulated position in $1 where pos/100 is the part 2 score and pos%100 is the current dial position; for lines that move more than 100, I repeated the line while stepping 100 at a time.

This was also the year I played with writing some solutions in Forth, so that I could improve my implementation of henceForth that compiles to Intcode. I remember struggling with how to get both gforth and swiftforth to recognize end of input in a way that would also work with my henceForth engine that I was still tweaking at the time.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xkw7xs/2025_day_1_in_review_secret_entrance/19rz702legiip/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rz702legiip)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Nov 2, 2026, 18:37 UTC
>
> Not worrying about negative modulus is one of the features of my Smalltalk solution for part 2 (part 1 uses them to test if the last 2-digits are 0 which isn't a problem).  Although I read the documented definition, I didn't know for sure when I coded that what the actual implementation was.  I just got around to digging around to see it (it's a primitive so it's deep in the VM, and I typically don't look further than the Smalltalk kernel).  It does have special handling beyond just raw use of the the C compiler `%` to make sure that it's giving the documented behaviour.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xkw7xs/2025_day_1_in_review_secret_entrance/19s1i3fmyl1ab/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s1i3fmyl1ab)</sub>

---

**[u/Boojum](https://www.reddit.com/user/Boojum/)** · Nov 2, 2026, 05:48 UTC

I rather liked this one, as Part 2 felt like it had dual difficulties.

You could do it the easy way and brute-force it by just looping the ticks for each turn and be done with it with relatively little trouble.  So from that perspective, it's not a bad puzzle for a beginner or someone who doesn't want to overthink things.

Or you could choose to do it the "hard" way and try to do a constant-time update for each turn, no matter how large the turn.  And if you do that, you run into all the subtle edge cases and trickiness described by everyone here and in the megathread.  (I don't have much to say about my solution for that, since I arrived at pretty much the same thing everyone else here did.)

But yeah, I kind of enjoy the ones like this where there's both an easy, straightforward way, and a tricky, clever way, and you can handicap yourself by going for the later.  (Or possibly just outsmart yourself by going immediately for the clever way and not considering the easy way first.  It kind of reminds of [2024 Day 5 "Print Queue"](https://adventofcode.com/2024/day/5), where I tried to be cute and topo sort everything up front and fell for the trap there.)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xkw7xs/2025_day_1_in_review_secret_entrance/19s0jspzr08u8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s0jspzr08u8)</sub>
