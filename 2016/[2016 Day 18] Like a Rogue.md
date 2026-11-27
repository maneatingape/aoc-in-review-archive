# \[2016 Day 18\] In Review (Like a Rogue)

`Other`

Today we find ourselves in a room full of traps.  And we decide to naturally mark them using the characters from classic roguelikes (as the title alludes to)... or is that "ironically mark them"?

Because the layout is in rows determined by a 1D cellular automata.  With the rules presented in a somewhat obscure way.  The short of it is that the current state of a cell doesn't matter, only the number of trap neighbours.  And since if's "alive" on 1 neighbour and "dead" on 0 or 2... well, that's just `^` (XOR again).

In fact, this is the "Rule 90" cellular automata.  And, sure enough, if you throw things like `...............^...............` at it you start to see that it produces Sierpiński triangle like patterns.  It does have the nice feature (for creating puzzles like this) that it preserves the initial entropy (it means that my input starts with around half of them being traps, and the answers end up not too far from 50 * iterations).   Here's a histogram of number of traps at each iteration for my input (each # is 1000, the full range is 28-72).  That's a nice bell curve.

    37      #
    38      #
    39      ##
    40      ####
    41      ######
    42      ########
    43      ###########
    44      ###############
    45      ###################
    46      #######################
    47      ##########################
    48      #############################
    49      ###############################
    50      ###############################
    51      ###############################
    52      #############################
    53      ##########################
    54      #######################
    55      ###################
    56      ###############
    57      ############
    58      ########
    59      ######
    60      ####
    61      ##
    62      #
    63      #

But for solving, since I don't have a 128-bit machine to store the row, I did my initial version quickly with an array.  I used 0 for safe and 1 for traps, so I could just directly add the result to the safe counter (which also meant having a sentinel at the end).  It meant the rule is now XNOR, or simply `==`, so I used that.  It takes about 12s for part 2, but that's good enough for a reference starter solution and a quick and easy star.  It also means that the problem isn't so big that a beginner can put something together that won't take forever.

Next up, using bignums to do the `(row>>1) ^ (row<<1)` I immediately wanted to do.  Smalltalk naturally promotes to bignums (and to fractions too).  But it's not fast, and so the solution took a minute.  But then again, `use bignum` with Perl is much slower yet.  I'm guessing that they're not really designed for bit operations.

So I went to hacking together simple specialized bignums for the problem.  Dividing the number in half and using an array of two 50-bit numbers to represent a row.  It's a fun little thing to do, the only tricky bits are handling under and overflow bits in the shifts.  And masking when necessary to keep things 50-bit.

But we still need to calculate safe squares, which are "width - bit count of 1s".  And so we're counting bits again too.  And I find that this is one time I actually pulled out a 64-bit version of SWAR (SIMD Within A Register).  And it's not bad at just over 1s (quick test has iterating with `num &= num - 1` spends 2.5s on this).  For testing purposes, I decided that I'd try pulling in a library popcountl (from Bit::Fast).  And it reduces the bit counting time to about .5s.  So I decided to poke around in the module to check what it was doing (other than being compiled).  And it did have a slightly more inefficient SWAR as the backup to compile in... but since it would be compiled with Gnu C, it would be using the compiler builtin instead for that.  Which brings up the question, does the "old hardware" I do AoC with actually have the `POPCNT` instruction?  And the answer is... it would be one of the first Intel processors to support it, as it's part of the 45nm Nahalem microarchitecture series.  So it should be compiling to use that.  And, hey, it means that that computer meets at least one requirement for installing Windows 11. :)

⇧ **2** ⇩ (67% upvoted) · 💬 **4** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1r7x7zy/2016_day_18_in_review_like_a_rogue/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1r7x7zy>

---

**💬 Comments** (5 archived; Reddit counted 4) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Feb 18, 2026, 08:26 UTC

A good way to split up the 128-bit number in two 64-bit ones, is even and odd bits. That way you can update the even part from the odd part and vice versa. No edge bits influence the other half, you only need one mask. Time in C on arm64 was cut in half.

I can't remember, I probably didn't come up with this myself...

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r7x7zy/2016_day_18_in_review_like_a_rogue/o60qasa/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o60qasa)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Feb 18, 2026, 21:37 UTC
>
> Yeah, that works.  I only needed one mask for just splitting it though... because I split it equally (so the test is two 5-bits) assuming even length.  With an odd length I'd need to either have a second mask (or shift the longer mask >>1)... but that's still true of splitting into even and odd bits, because in working that out, I still found I wanted two masks to avoid special cases.  I did it with:
>
>     @row = (($row[1] ^ ($row[1] >> 1)) & $mask[1], ($row[0] ^ ($row[0] << 1)) & $mask[0]);
>
> Only one of the masks actually does anything, but it's a different one for even and odd length cases.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r7x7zy/2016_day_18_in_review_like_a_rogue/o64pg4v/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o64pg4v)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 18, 2026, 15:32 UTC

>quick test has iterating with num &= num - 1

The classic SWAR popcount (for anyone with hardware that can't do it with a native instruction) is to break the work into log n chunks, rather than iterating a bit at a time; shown here on 64-bits:

    cnt = (val & 0x5555555555555555) + ((val >> 1) & 0x5555555555555555);
    cnt = (cnt & 0x3333333333333333) + ((cnt >> 2) & 0x3333333333333333);
    cnt = (cnt & 0x0f0f0f0f0f0f0f0f) + ((cnt >> 4) & 0x0f0f0f0f0f0f0f0f);
    cnt = (cnt & 0x00ff00ff00ff00ff) + ((cnt >> 8) & 0x00ff00ff00ff00ff);
    cnt = (cnt & 0x0000ffff0000ffff) + ((cnt >> 16) & 0x0000ffff0000ffff);
    cnt = (cnt + (cnt >> 32)) & 0xffff;

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r7x7zy/2016_day_18_in_review_like_a_rogue/o62h1gg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o62h1gg)</sub>

---

**[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Feb 18, 2026, 09:05 UTC

It's possible to compute any arbitrary row using [exponentiation by squaring](https://en.wikipedia.org/wiki/Exponentiation_by_squaring). You may wonder what use this is, since we need the sum of every row, but it enables the rows to be split into blocks and parallelized using SIMD or multithreading.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r7x7zy/2016_day_18_in_review_like_a_rogue/o60uhas/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o60uhas)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Feb 22, 2026, 23:40 UTC

I took a quick look at my Perl code, it used a string index() to locate '\^' vs '.'

for (my $i = 0; $i < length($tiles); $i++) {

my $prev = substr($t,$i,3);

$n .= index("\^\^. .\^\^ \^.. ..\^", $prev) >= 0 ? "\^" : ".";

}

Notice the space chars between each pattern that results in a new '\^'. :-)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r7x7zy/2016_day_18_in_review_like_a_rogue/o6v2hdr/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o6v2hdr)</sub>
