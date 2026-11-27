# \[2023 Day 14\] In Review (Parabolic Reflector Dish)

`Other`

The mirrors were pointing at a parabolic reflector dish which is probably used to heat the lava.  And which also has its mirrors in disarray.  There's a system involving a platform and rolling rocks to align things by tilting, spinning, and deforming.  We need to spin it to get the rocks to the edges of the platform, but want to make sure that the structure can bear the load.

And so we get a 100x100 grid with three values... in addition to empty (.) and solid block (#), we have rolling rocks (O).  Part 1 just requires tilting it north and calculating the load after the rocks stop.  And for my initial solution, I didn't actually bother moving the rocks... I just used a state machine in the direction of travel for each column.   The idea is simple... count Os, and when you get to a #, add the difference of triangular numbers to the answer (and reset the counter).  Because all the rocks in that section roll to the top (which is the direction of scoring increase), so the score of them is the big triangle of the top rock minus the triangle under that train of rocks:

    for (my $y = $#Grid; $y >= 0; $y--) {
        if ($Grid[$y][$x] eq 'O') {
            $count++;
        } elsif ($Grid[$y][$x] eq '#') {
            my $h = @Grid - $y - 1;
            # difference of triangles: [h(h+1) - (h-c)(h-c+1)]/2
            $part1 += ($count * (2 * $h - $count + 1)) / 2;
            $count = 0;
        }
    }

I was clearly thinking of doing this in dc (this solution is designed to be simple to implement), and did do part 1 later:

    perl -pe's/(.)/$1 /g;y/.O#/012/' | dc -e'?zdsn[d2r:a1-d0<I]dsIx+[[zd;a3*3R+r:az0<L]dsLx?z0<M]dsMx[lc1+sc]sC[rdlcd3R2*r-1+*2/ls+ss0scr]sSln[d;a0r[3~d1=C2=Sr1+rd0<H]dsHx*+1-d0<I]dsIxlsp'

My notes pointed out that I wasn't feeling well that day, so this was done quickly.  That probably also explains the lack of a Smalltalk solution on this day.

Part 2 is the classic scale up... do a full spin cycle (all four directions in NWSE order) one billion times.  My initial solution for this used the Vector class and did the above state machine.  Clear Os when you count them, backfill when you hit a #.  

And then we need cycle detection (standard find the loop, use that with some modular arithmetic to get the answer).  And for a quick answer at first, I just used the load score function, and to be safe I looked for a duplicate cycle (not just the first repeat, but two repeats of equal size... 2 points is a line, 3 is pattern).  And I did double check that the numbers were also the same in the two ranges for added safety (not actually needed for my input).  Then I used dc to do the calculation for the index and copy-pasted from the script output to submit.  I later wrote the code to do the calculation, and also did a perfectly safe version (that's actually just as fast), using a massive hash key of the positions of all the rolling rocks (so no question that the first repeat is a cycle).  As I wasn't feeling well, this one got left in that state.

Coming back to it, I saw it ran in over 20s.  And figured that was mostly Vector overhead (it was worth for quick coding at the time).  And sure enough, it's an order of magnitude faster without it.  Playing with it further, I decided to reverse the state machine... run it the direction opposite the motion.  The only reason I did it the other way was the convenience for part 1 and dc.  The backwards state machine is about 9% faster... it doesn't have that backfilling loop.  Instead, if works like this:

    for (my $j = 0; $j <= $Size; $j++) {
        my $tile = $Grid[ $x[0] ][ $x[1] ];
        if ($tile == 1) {
            $pos[$mdim] += $mdelta;
            $Grid[ $x[0] ][ $x[1] ] = 0;
            $Grid[ $pos[0] ][ $pos[1] ] = 1;
        } elsif ($tile == 2) {
            @pos = @x;
        }

        $x[$mdim] += $mdelta;
    }

When we get to a # we set `pos` to it to know where to roll rocks to.  Then when we find rocks, we increment that and move the rock.  For a tiny extra boost, I also switched to an (axis, delta) pairing for the vectors instead (x,y).  There's still more that I could have done, especially with scoring and hashing.  But this is good enough for now... how often does this load need to be calculated?

⇧ **6** ⇩ (88% upvoted) · 💬 **20** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1wfub55/2023_day_14_in_review_parabolic_reflector_dish/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1wfub55>

---

**💬 Comments** (21 archived; Reddit counted 20) · Sort by: **Top**

---

**[u/Boojum](https://www.reddit.com/user/Boojum/)** · Sep 14, 2026, 08:34 UTC

For the hash key for cycle detection, I just turned it into one big string, exactly as I'd print it, newlines and all.

For figuring out the end state and dealing with the modular arithmetic, I've found that instead of stopping as soon as I've detected a cycle and then figuring out which of the previous entries in the cycle would match the end state, I prefer to just continue on with the simulation until the number of iterations remaining until the end (i.e., 1,000,000,000 minus the current iteration count) is an exact multiple of the cycle length.  Then I can just stop and know the current state is equivalent to the final state, and I can do whatever processing I need on it to get the answer.  It's slightly wasteful in run time in that it requires going on and doing an extra partial cycle of simulation.  But the benefit is that I've found it easy to implement and *way* less error prone.  I can nail the code for it on the first try.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wfub55/2023_day_14_in_review_parabolic_reflector_dish/p9prnp7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9prnp7)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 14, 2026, 11:51 UTC
>
> That's a little bit easier to implement,  but effectively the same work.
>
> My code is the obvious
>
> if $grid2cycle{$grid} {
>   $cycle_len = $cycle - $grid2cycle{$grid};
>   ...
> }
>
> If I should try the I/ednl approach, I would have had to run at least 106 initial iterations, but then I would not have needed a hash table for loop detection, just a plain '==' equality operator against the warm-up endpoint.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wfub55/2023_day_14_in_review_parabolic_reflector_dish/p9qhq53/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9qhq53)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Sep 14, 2026, 09:47 UTC
>
> Yeah, I've done that too when iterations aren't expensive or things seem tricky.  Here, though my initial run was testing a potentially unsafe hash to see if I could get a quick answer.  So I didn't have the code implemented other before printing out the iterations and scores.   So I just used that to calculate the answer by hand (the cycle length was only 7), and then I coded that because it was already worked out.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wfub55/2023_day_14_in_review_parabolic_reflector_dish/p9q03be/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9q03be)</sub>

> **[u/TheZigerionScammer](https://www.reddit.com/user/TheZigerionScammer/)** · Sep 14, 2026, 11:51 UTC
>
> How much memory would holding one copy of the entire board as string per cycle take?
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wfub55/2023_day_14_in_review_parabolic_reflector_dish/p9qhr2m/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9qhr2m)</sub>
>
> > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 14, 2026, 12:02 UTC
> >
> > I did some back-of-envelope calculations earlier:
> >
> > * 100x100 board, 1 byte per cell = 10,000 bytes. \~150 steps to find cycle = \~1.5Mb
> > * 100x100 board, 1 bit per cell = 1,250 bytes. \~150 steps to find cycle = \~185Kb
> >
> > Using the SHA-256 of the board gets you down to \~5Kb, or you can use MD5 for an even smaller footprint.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wfub55/2023_day_14_in_review_parabolic_reflector_dish/p9qjirc/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9qjirc)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Sep 14, 2026, 12:30 UTC
> > >
> > > For my input, the requested "load" worked as a unique ID, so that's just one int per state. But I think it only worked after reaching steady state, so I had to gamble how far that was.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wfub55/2023_day_14_in_review_parabolic_reflector_dish/p9qoeag/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9qoeag)</sub>
>
> > **[u/Boojum](https://www.reddit.com/user/Boojum/)** · Sep 15, 2026, 07:27 UTC
> >
> > In my case, it looked like the strings were 10,199 characters long, and my cycle-detection table had 139 entries.  So around around 1,417,611 characters total in my case.  A bit profligate, but still small enough to fit within my machine's L2 (and only half again bigger than the L1).
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wfub55/2023_day_14_in_review_parabolic_reflector_dish/p9wx12g/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9wx12g)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 14, 2026, 09:01 UTC

I took the approach of moving the rocks, and that was quite fun. The one neat bit in my approach for that was to pass in both a tilt direction and a sorting function into the simulation step. The sorting function ensured the rocks were updated going from bottom to top in the new orientation, so that the settled position is just a linear scan with no special case handling for bumping into non-settled rocks.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wfub55/2023_day_14_in_review_parabolic_reflector_dish/p9puskj/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9puskj)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 14, 2026, 07:11 UTC

My pattern here was similar, but less sophisticated: Started out with a North() function, the copypastaed that into East, South, West.

For the loop detection Perl makes it trivial to use the entire string as hash key, but I did improve the rolling stones to be similar to your second version, working in the opposite direction: Finding gaps, then moving down any rollers.

With my input which has the first loop after 119 full  cycles, this took almost a second, so lots & lots of speedups needed for a Rust version!

    C:\GitHub\aoc\2023\day14>aoc14.pl input.txt
    Found a repeating pattern at cycle 119 from 106
    110407
    87273
    Used 0.968s

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wfub55/2023_day_14_in_review_parabolic_reflector_dish/p9pi3c1/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9pi3c1)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 14, 2026, 12:35 UTC
>
> My cycle was 72, detected at spin 176; my daughter got a cycle of 14 detected at spin 115. I scored every other spin (east and west moves do not change the score; only north and south do); and my hash for detecting a repetition was merely the combination of the north/south score after a series of 4 spins. For my input, this had a false positive (spin 107 and 122 had the same score pair, before the input was cyclic), but my comments mention that by tracking the last time since a score pair was seen, and then waiting until at least three consecutive spin groups see the same delta to an earlier cycle with the same score pair, I was confident enough that I had gone beyond the initial instability into a true cycle, without having to figure out how to hash anything more complicated than two integers.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wfub55/2023_day_14_in_review_parabolic_reflector_dish/p9qpc8d/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9qpc8d)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Sep 14, 2026, 09:48 UTC
>
> My cycle was size 7, and I found it at 106.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wfub55/2023_day_14_in_review_parabolic_reflector_dish/p9q0ai2/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9q0ai2)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Sep 14, 2026, 10:50 UTC
> >
> > Wow, my cycle length is 84. I started with 100 cycles to get to a steady state, just a gamble that worked. Then 84 to detect the cycle, and then 60 left over to complete 1B mod 84.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wfub55/2023_day_14_in_review_parabolic_reflector_dish/p9q8ex2/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9q8ex2)</sub>
> >
> > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 14, 2026, 11:07 UTC
> > >
> > > Quite a bit of variability in the input then! My cycle size is 26 starting at 125.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wfub55/2023_day_14_in_review_parabolic_reflector_dish/p9qauy4/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9qauy4)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 14, 2026, 12:57 UTC

I quickly got part 1, but then tabled my efforts on part 2 for this until mid-January, making this puzzle my 49th star for the year, followed by the 50th for day 25 part 2 immediately after.  It is also one of my slowest runtime solutions for the year, at nearly 6 seconds - but that is still an impressive speed: when compared to other years, where I had solutions requiring over a minute (in 2020) or more than an hour (md5 in 2015 and 2016), 2023 was the first year where I was able to run all 25 days serially in under 30 seconds.  My part 2 solution involved an up-front computation of jump points (every free point in the grid knows the four positions of the nearest obstacles), then every spin was a two-part pass: for every rolling rock, increment the counter at its nearest jump point, then for every obstacle, distribute out all rocks that gathered at that point back along the direction they jumped from (computing the score for north/south movements was easy to do during the jump point redistribution). Visually, moving west with

    ..#.O.OO.#O.#

would result in:

    ..3......1..0

and then:

    ..#OOO...#O.#

My hash for cycle detection was the most recent north and south spin scores, combined with checking that the delta to the previous instance of that hash held constant for at least three consecutive spins. It did mean scoring every other spin, but that was not too bad given the way my jump points worked.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wfub55/2023_day_14_in_review_parabolic_reflector_dish/p9qti19/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9qti19)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 14, 2026, 13:15 UTC

Thanks to ultrapost's prod, this was my first foray into [writing m4 without fifthglyph](https://www.reddit.com/r/adventofcode/comments/18i0xtn/comment/kef2lpo/?screen_view_count=1&ext-referrer=DIRECT). Only GNU m4 can do it; POSIX lacks a crucial bootstrapping construct. I only did part 1 in this way, but using only 785 chars (including notations!) for a solution by parsing was fun.

    dnl Look Ma - no fifth glyph! Only works with GNU m4; POSIX says
    dnl translit(,1-3) is a no-go.  So drop non-GNU m4 now:
    syscmd([ -z "__gnu__" ] || kill -s HUP $PPID)dnl
    dnl Now to bootstrap macros...
    translit(dDfinD(d_fin_,dDfn(dDfinD))dDfinD(fifth,D),CD,d-f)dnl
    dnl Ahh. Now I can do work
    d_fin_(first,$1)d_fin_(input,translit(first(includ`'fifth)(I),.#
    ,123))d_fin_(x,0)d_fin_(y,0)d_fin_(X,first(`ind'fifth`x')(input,3))d_fin_(Y,
    first(`l'fifth`n')(translit(input,O12)))d_fin_(loop,`if'fifth`ls'fifth`($1,$2,,
    `d_fin_(c$1,0)$0(incr($1),$2)')')loop(0,X)d_fin_(doO,`+Y-c$1`'d_fin_(`c$1',
    incr(c$1))do1($@)')d_fin_(do1,`d_fin_(`x',incr($1))')d_fin_(do2,`d_fin_(`c$1',
    incr($2))do1($@)')d_fin_(do3,`d_fin_(`x',0)d_fin_(`y',incr($2))')first(fifth(
    )`val')(patsubst(input,.,`do\&(x,y)'))

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wfub55/2023_day_14_in_review_parabolic_reflector_dish/p9qwzfe/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9qwzfe)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 22, 2026, 19:43 UTC
>
> Just now, I did part 2 too. Now this fits in 590 chars (alas, without my annotations), but clocks in at 7m40s.
>
>     translit(dDfinD(f,$1D),CD,d-f)translit(_(4,_(2,_(f(includ)(I)0_))),O.#
>     f(f(d)fin)(p,$0atsubst($@))f(f(d)fin)(_,`f(f(if)ls)($1$2,2$3,$3,$1,4,`_(3,$2)
>     _(a,0,$2)',$#,0,f()val(0,2,100),$2,,`_(8,100,$1)',$1,2,`_(2,p($2,21,12),$2)',
>     $1,3,`f()val(_(9,99,$2))',`a$3',$1$3,`_(f(f(d)fin)(a$3,$2)a,incr($2),_(6,
>     $3))',$1,a,`_(3,_(7,f()val((10**9-$2)%($2-a$3)-1),,$3))',$1,,`_(_(_(_(2,
>     $2))))',$1,6,`_(,_(,_(,_(,$2))))',$2,-1,$4,$1,7,`_(7,f(d)cr($2),,_(6,$4))',
>     $1,.,`p(substr($4,$3,10101),\(.\)p(_,0,.),\1)',$1,8,`_(.,$@)_(8,f(d)cr($2),
>     $3)',`+0r1:p(_(.,$@),[02])*(100-$2)_(9,f(d)cr($2),$3)')'),1200)
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wfub55/2023_day_14_in_review_parabolic_reflector_dish/pbfgx4m/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pbfgx4m)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 14, 2026, 16:54 UTC

I've considered the following approach to save memory for the full grid back-reference in a direct hash after every full 4-move cycle:

Start with a small number of cycles (maybe N=50), then use a sparse cache:

Record the weight of the board after every 10 rounds, for each round compare the current weight with all the previous entries in the table, if we find a match, calculate the cycle length, save the current board and then run cycle\_length more rounds before verifying that the actual boards are identical.

For the cycle starts and lengths quoted here this would require up to 84+9=93 worst case extra iterations.

Alternatively, instead of saving the full grid reference, or a secure hash (SHA256?), we could bet on a really fast hash, like XXHASH64, we could just save these values instead of the actual board, this is most likely to give the correct answer with way less memory required.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wfub55/2023_day_14_in_review_parabolic_reflector_dish/p9sarzb/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9sarzb)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 14, 2026, 17:19 UTC
>
> If you're looking for low memory footprint solutions, I've had good results using [Brent's cycle detection algorithm](https://en.wikipedia.org/wiki/Cycle_detection#Brent's_algorithm).
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wfub55/2023_day_14_in_review_parabolic_reflector_dish/p9sgx40/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9sgx40)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 14, 2026, 18:46 UTC
> >
> > I did not mention the classic one-step vs two-step approach, but that would work here, with the same two full copies of the grid as the memory requirement.
> >
> >   
> > The link was interesting, turns out Gosper was very similar to my initial version of my post above, when I wrote that I would use exponential step size increases for the hare while iterating the tortoise, but it was not immediately obvious to me that it would be better/faster than what I ended up posting. :-)
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wfub55/2023_day_14_in_review_parabolic_reflector_dish/p9t1r27/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9t1r27)</sub>
> >
> > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 14, 2026, 19:49 UTC
> > >
> > > Since I know you like low-level solutions, what about a custom hash using either the AES or SHA instruction sets? You don't need a full-on cryptographic hash, so a few rounds would probably be more than enough for this use case.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wfub55/2023_day_14_in_review_parabolic_reflector_dish/p9tgyrq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9tgyrq)</sub>
> > >
> > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 14, 2026, 22:16 UTC
> > > >
> > > > That's actually quite interesting, maybe I'll try it after we finish 2023..
> > > >
> > > > This evening I ported & optimized day15, we'll discuss that in a few hours probably. :-)
> > > >
> > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wfub55/2023_day_14_in_review_parabolic_reflector_dish/p9udrtk/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9udrtk)</sub>
