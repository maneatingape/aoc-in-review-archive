# \[2022 Day 2\] In Review (Rock Paper Scissors)

`Other`

Setting up camp on the beach, a Rock Paper Scissors tournament breaks out for deciding who gets the tent closest to the snacks.  More evidence that Santa might not have Elves, but Hobbits.

We're given a "strategy guide" to follow, and we get the classic trope where we assume something for part 1, only to get the actual instructions for part 2.  The input is 2500 lines, which contain a letter A-C (representing Rock, Paper, and Scissors) and a response X-Z.  For part 1, we assume that response is also just Rock-Paper-Scissors (and so need to work out the result), but for part 2 we find out that that's the result (Lose-Draw-Win) we should go for (and so we need to work out what to throw).

I did this one a number of ways... like using a table.  And there is naturally a pattern to them, as the numbers walk sequentially through the table (part 1 counts diagonally, part 2 counts vertically with a sidestep)... so I did a cute little Smalltalk solution that generates the tables from the walks.

Those aren't really serious solutions... those are solutions trying to be different knowing that I was going to do a dc solution for this and that would be the serious one (when you do multiple languages, sometimes you need to stretch on the easier problems to not do the same thing again and again).  

So for converting the input, I just turned the letters into their ASCII values.  A-C and X-Z are nice blocks of three that are fairly nice to work with to produce a function that does the scoring.  The result is nice small solutions:

    echo -n "Part 1: "
    perl -pe's#(\w)#ord $1#eg' input | dc -f- -e'0[_3R4%d3R4%-5+3%3*1+++z1<L]dsLxp'

    echo -n "Part 2: "
    perl -pe's#(\w)#ord $1#eg' input | dc -f- -e'0[_3R4%d3R4%+1+3%1+r3*++z1<L]dsLxp'

The Perl version of that looks like this:

    while (<>) {
        # convert input to ordinals
        # Using %4 means that a ε [1,3] and b ε [0,2], so some added shifting needed
        my ($a, $b) = map { ord($_) % 4 } split;

        # LDW is (b - (a-1) + 1) % 3 (+1 to shift to 0-2), move score is b + 1
        $part1 += ($b - $a + 2) % 3 * 3 + $b + 1;

        # LDW is just 3 * b, move score is ((a-1) + b) mod 3, but with residue on [1,3]
        $part2 += ($a + $b + 1) % 3 + 1 + 3 * $b;
    }

Note that the dc solution actually uses a `5+` in part 1 (adding a +3 to the +2), because of how it handles negatives in mods.

So this one was pretty fun.  One of the reasons I like doing dc solutions is because they encourage things like taking ASCII values (typically not perfectly convenient) and molding the function you want out of them.

⇧ **4** ⇩ (100% upvoted) · 💬 **6** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1vd9vp2/2022_day_2_in_review_rock_paper_scissors/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1vd9vp2>

---

**💬 Comments** (6 archived) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Aug 2, 2026, 08:42 UTC

Conveniently, every line is 4 bytes (incl. one newline), so I read the input file into an array of u32 ints and took the lowest 2 bits of the letters to compose a 4-bit index of two separate arrays of length 12 of which 9 values are used: AX = 1, CX = 3, AZ = 9, CZ = 11.

    const uint32_t hash = (data[i] & 0x3U) | (data[i] >> 14 & 0xCU);
    sum1 += score1[hash];  // part 1
    sum2 += score2[hash];  // part 2

Pretty chuffed at the time to come up with this bit twiddling solution which seems obvious in hindsight. The space between the letters may have been put there deliberately to make it a nice 4 bytes?

Sub microsecond runtime, or 3.7 µs on a Pi5 (not counting reading the input file from disk). I tried some variants with byte arrays or 2D arrays but the const arrays with scores are so small anyway that it doesn't matter on the platforms I tried. https://github.com/ednl/adventofcode/blob/main/2022/02.c

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vd9vp2/2022_day_2_in_review_rock_paper_scissors/p17yqrk/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p17yqrk)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Aug 2, 2026, 09:11 UTC
>
> Neat idea! I always forget about looking for perfect hashes on the input.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vd9vp2/2022_day_2_in_review_rock_paper_scissors/p1820xc/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p1820xc)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Aug 3, 2026, 17:03 UTC
>
> That's nice! The same idea as my combined ax hash, but a cycle or two faster to evaluate!
>
> I have considered a full-on SIMD approach:
>
> Load 8 lines into a 32-byte AVX register, use your mask, shift, mask, add combo to turn it into a hash or index, this will be a number in the 0-15 range, right?
>
> Pack two such 8-element arrays of 32-bit values into a single 16-element of 16-bit values (discarding the top 16 bits), then do two in-register lookups of all 32 bytes: Each nybble will turn into the correct increment for either part1 or part2, with all the zero bytes staying as zero. At this point we aggregate the results into part1/part2 16-entry accumulators, this can never overflow since the final sums are in the 12K range.
>
> At the end we have to a pair of horizontal sums to get the final results.
>
> It seems like each group of 16 input lines can be done with
>
> 2 x load, 2 x shift+mask/mask/add, 1 x pack 32 to 16 bit, 2 x byte permute, 2 x add
>
> for 15 basic AVX ops, almost all of them can at least run 2x superscalar so down to less than half a clock cycle per line?
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vd9vp2/2022_day_2_in_review_rock_paper_scissors/p1hcmjh/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p1hcmjh)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 2, 2026, 10:47 UTC

My perfect hash for both parts simultaneously in golfed C was fun:

    #include<stdio.h>
    int a,b,c;char d[4];int main(void){for(;~scanf("%4c",d);a+=c/10,b+=c%10)
    c=".<jAyM!Y0^"[(*d&3)*3-(d[2]&3)]-22;printf("%d %d",a,b);}

Just 150 bytes.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vd9vp2/2022_day_2_in_review_rock_paper_scissors/p18dh0v/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p18dh0v)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 2, 2026, 12:45 UTC
>
> My m4 golf ends up at 152 bytes:
>
>     eval(translit(_(include(i)),define(_,`ifelse($1,,`) eval(',`+index(
>     ..BXCYAZAXBYCZCXAYBZ,$1)/2_(shift($@))+index(..BXCXAXAYBYCYCZAZBZ,$1)/2')')
>      ,`,'))
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vd9vp2/2022_day_2_in_review_rock_paper_scissors/p18ujmi/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p18ujmi)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Aug 3, 2026, 15:47 UTC

I did this one completely table-driven (in Perl):

    my %x2p = ('X' => 1, 'Y' => 2, 'Z' => 3);
    my %win = ('AX' => 3, 'AY' => 6, 'AZ' => 0, 'BX' => 0, 'BY' => 3, 'BZ' => 6, 'CX' => 6, 'CY' => 0, 'CZ' => 3);
    my %end = ('AX' => 'Z', 'AY' => 'X', 'AZ' => 'Y', 'BX' => 'X', 'BY' => 'Y', 'BZ' => 'Z', 'CX' => 'Y', 'CY' => 'Z', 'CZ' => 'X');
    
    my $part1 = 0;
    my $part2 = 0;
    
    foreach (<F>) {
        chomp;
        my ($a, $x) = split;

        $part1 += $x2p{$x} + $win{$a.$x};
        my $y = $end{$a.$x};
        $part2 += $x2p{$y} + $win{$a.$y};
    }

Note that the %end hash converts the part2 inputs so that the part1 tables can be used again.

For Rust I would start by making the inputs all small (0,1,2) numbers, allowing the table lookups to be very fast, as well as entirely skipping the x2p table which just does a slow numeric conversion.

The end and win tables would need either 9 or 12 entries, the speed is about the same since multiplying by 3 can be done with LEA and 4 by LEA or SHL.

Maybe

    let (a,x) = (((bytes[0] - b'A' + 2) & 12) as usize, (bytes[2] - b'X') as usize);
    // a will be 0, 4, 8, so pre-multiplied by 4
    part1 += x + win[a+x];
    let y = end[a+x];
    part2 += y + win[a+y];

which would be about 10 x86 instructions with about 5 cycles of latency, but the OoO core can unroll this to run multiple iterations at once, so just a handful of microseconds?

It is obviously possible to combine/extend the tables, so that part1 is a direct (a,x) lookup (part1 += part1table\[ax\] and the same for part2, dropping the ops count to 5 or 6.

...

Ape claims 3 us so I'm in the right ballpark. :-)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vd9vp2/2022_day_2_in_review_rock_paper_scissors/p1gujkg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p1gujkg)</sub>
