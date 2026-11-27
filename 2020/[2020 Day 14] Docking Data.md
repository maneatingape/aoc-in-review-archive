# \[2020 Day 14\] In Review (Docking Data)

`Other`

As we approach the sea port, the captain asks for help because the sea port's computer system isn't compatible.  Possibly because it's very old... [36-bit computers](https://en.wikipedia.org/wiki/36-bit_computing) are an important part of computer history, and were popular at one point, but that was a long time ago.  In addition to that we have a weird bit-masking system in the initialization that we need to emulate.  And so we get a bit twiddling problem.

The input consists of 100 sections starting with a `mask` line followed by `mem` instructions that use it.  They aren't delimited by blank lines.  Masks contain `X` for some bits... the number of Xs varies from 4 to 9, and there can be a bit of a spread in the distribution.  My input has 8 fives and 24 sevens... I've seen a second input that has a more equal distribution (and it can noticeably impact runtime for part 2).  The mem indexes in the input are 16-bits... and those are used as such for part 1, making it easy to just store  if you want (unless you're on a C=64).  Part 2 switches things up by modifying the addresses and so the 36-bit address space comes into play.  That's less easy to store... a hash table/dictionary is going to be better (especially when it comes to summing the values... that's a very sparse array).

Part 1 just wants us to use the mask to set the marked 0s and 1s and leave the Xs alone.  That's were the bit-masking comes in... if you have a mask of bits you want set, you OR it.  It you have a mask of bits you want unset, you AND the inverse mask.  It's a really basic thing, that everybody used to have to know.  I remember that in mid-90s, I started to have to regularly help students that suddenly found themselves having to deal with that low level for the first time.

And so, I read in the masks with:

    $or_mask  = oct( "0b" . ($1 =~ y/X/0/r) );
    $and_mask = oct( "0b" . ($1 =~ y/X/1/r) );

It's useful to remember that `oct` in Perl has the ability to do other bases (unlike `hex`).  However, since these are 36-bit values, Perl proceeds to give warnings about doing that translation... so I did need to turn 'portable' warnings off.

With the masks translated, it's just `$mem{$1} = ($2 | $or_mask) & $and_mask;` to apply them.

Part 2 steps things up.  First, as mentioned, the memory address is what's modified now.  But it also make the Xs "floating" bits that take on both values in all combinations... so there are 16-512 sets to be made now for each instruction.  And to iterate over all those possibilities (it's not that many, unless you try to run the example for part 1, as that has 34 Xs), I used recursion. 

First thing though is that we no longer need the AND mask, we need a mask of the floating bit locations:

    $float_mask = oct( "0b" . ($1 =~ y/X1/10/r) );

We still need the OR mask, as the 1s are still forced on (and the 0s left alone... OR behaviour).

As for iterating over all the float possibilities:

    my $bit = $float - ($float & ($float - 1));  # get lowest set bit
    my $new = $float ^ $bit;                     # toggle bit off
    
    &recurse_write( $loc & ~$bit, $val, $new );  # float bit off
    &recurse_write( $loc |  $bit, $val, $new );  # float bit on

Grab a mask of the lowest bit, strip it from the float mask, and then mask it into the location and recurse on both cases.  When `$float` is 0, we hit the base case and finally set the value and return.

And so this was a fun little bit of bit twiddling.  It's pretty nostalgic for me, I seldom get to work down at that level.  And my choice of using dc for low level fun with AoC doesn't help with that... it has no bit operations.

⇧ **3** ⇩ (100% upvoted) · 💬 **4** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1u5cgr2/2020_day_14_in_review_docking_data/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1u5cgr2>

---

**💬 Comments** (5 archived; Reddit counted 4) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 14, 2026, 08:29 UTC

For my input:

- X count 4-9 in mask: 16,11,16,22,21,14
- 100 masks, 478 mem instructions
- number of addresses repeatedly used 1x-4x: 339,60,5,1

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u5cgr2/2020_day_14_in_review_docking_data/orkd1vl/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_orkd1vl)</sub>

---

**[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Jun 14, 2026, 10:15 UTC

This one is fun as it's a disguised [inclusion-exclusion principle](https://en.wikipedia.org/wiki/Inclusion-exclusion_principle) problem. This is much faster than the brute force approach.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u5cgr2/2020_day_14_in_review_docking_data/orkp8tn/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_orkp8tn)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 16, 2026, 16:43 UTC
>
> This was a good approach for saving memory as well!
>
> \~66,000 unique addresses was going to be a bear to squash down into the memory limits, but it was only \~14.4Kb to track the source address ranges for intersection. Running significantly faster (\~25.5ms -> \~0.4ms) is very a nice benefit.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u5cgr2/2020_day_14_in_review_docking_data/pa70npw/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pa70npw)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 14, 2026, 18:32 UTC
>
> This one has really bothered me because I have been unable to invent a fast way to solve it. 😥
> My best effort so far takes 2ms and it isn't portable:
> I use the pdep opcode via an unsafe compiler intrinsic _pdep_u64(n, mask) that distrbutes the power of two permutations across the X bits.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u5cgr2/2020_day_14_in_review_docking_data/orn8khf/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_orn8khf)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 14, 2026, 11:38 UTC

My original m4 solution to this in 2020 did part 2 by set inclusion/exclusion, taking around five seconds to complete because I visited each character of a 36-byte string when deciding if sets overlapped (each mem line stored in memory only once, but O(n<sup>2</sup>) line comparisons). I then rewrote it to compute every address visited by recursion in a hashtable (only O(1) effort per memory visited, but a line can occupy up to 512 memory locations in the hashtable). This was much more memory intensive (around 175k memory entries), which performed faster at four seconds if I started GNU m4 1.4.17 with `-H131071` for a larger-than-default hashtable, but slower at 6 seconds with the default table size (I later patched m4 to default to a smarter hashtable size).

This month, I revisted my solutions. Instead of doing the work on 36-byte strings one character at a time, I swapped over to using a pair of 18-bit values (since m4 only has builtin 32-bit math). This runs much faster - the O(n\*2<sup>k</sup>) recursive solution (where k is the average number of X in the mask) sped up to 1.4s, but going back to inclusion-exclusion on sets after O(n<sup>2</sup>) set comparisons got me to 0.7s. Of the 110k pairs of sets checked for intersections, my input only had 245 initial overlaps, and only 1463 checks between overlaps to see how much a later overlap affected an earlier one.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u5cgr2/2020_day_14_in_review_docking_data/orkzmsh/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_orkzmsh)</sub>
