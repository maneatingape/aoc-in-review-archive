# \[2023 Day 13\] In Review (Point of Incidence)

`Other`

We arrive at Lava Island, which unsurprisingly has a lack of the lava we're looking for.  Finding a valley of mirrors instead, we decide to head in the direction most are pointing.  The problem is the other mirrors that have fallen out their frames.  Since they're hard to see and we don't want to walk into one, we need to figure out how to spot them.

The input is 100 rectangular monochrome/binary grids.  The dimensions are all odd from 7 to 17.  That is useful, as symmetries are involved again in this puzzle, but only the even ones.  So no grid contains a mirror from edge to edge, there's always a margin.  That can be useful for some solutions, as can the fact that for the answer, we start counting columns/rows from 1 (leaving 0 available for "none").  As symmetry is involved, there is the occasional grid that has some aesthetic beauty.  Number 8 in mine looks a little like a butterfly.

The day this one ran, I went to bed early because I had things to do in the morning.  My times show that I did this around 6-7 in the morning, before heading out.  And so the job was a bit programmer efficient in approach.  Like day 11, this one gives 2D grids, but we can make them 1D row and column arrays by reading the data as binary numbers.  Numbers that are easy to push, pop, and compare.  Because this problem has a [PDA (Push Down Automaton)](https://en.wikipedia.org/wiki/Pushdown_automaton) nature to it (matching nesting, so state machine with a stack).  It's especially nice for part 2 where we want to accept exactly 1 error (a smudge).  Finding the bits that are different between two numbers is one of XOR's many hats.  And testing for only one bit is just `num & (num - 1)` (because the only numbers with one bit are powers of two, and they're the point where binary rolls over and so have no digits in common with their predecessor).

In order to get things done quick, the first programmer efficient choice I made was to scan forwards and backwards separately (so row, reverse row, col, reverse column).  For part 1, that just means you push when the next value doesn't match the top of the stack, and pop when it does (standard nesting matching).  If the stack hits the bottom at any point, you've found the reflection.  I did do a version of this today that does both forward and backward in one pass... which adds that you need to keep the stuff you popped for the backwards scanning part of the machine.  I'm thinking I might have looked at doing this at some point.  Because that butterfly case was pulled out into it's own file... and it's does test exactly if you're doing that right (it's got the overlap where forwards wants to pop, but you need it for the backwards scan that actually matches).  The input this time seems very good for testing your code.  There's another key case where just the last two columns are the reflection that needed testing (with the backwards scan that margin disappears) and it was caught by #51.  This is why I often point out that getting any solution is a first step.  By having a simple guaranteed to work programmer efficient solution, I can spot where my more complicated approaches don't match yet.

For part 2, I went even more programmer efficient.  Meaning with in addition to four directional scans, I brute forced it.  The grids are small, and the symmetries are all even sized, so the number of possible cases is halved.  Here's the method from the Smalltalk version, I did later that day (when I still didn't have much time):

    Integer extend [ oneBitSet  [^(self bitAnd: (self - 1)) == 0] ]
    
    ...
    
    findSmudgedIndex [
        " Scan from start to each even depth "
        (1 to: self size // 2) do: [:depth |
            | front back smudge pushVal popVal |
            front  := 1.
            back   := depth * 2.
            smudge := 0.
    
            [(front < back) and: [smudge < 2]] whileTrue: [
                pushVal := self at: front.
                popVal  := self at: back.
                (pushVal ~= popVal) ifTrue: [
                    " add one if 1 bit, 2 if more "
                    smudge := smudge + ((pushVal bitXor: popVal) oneBitSet ifTrue:  [1]
                                                                           ifFalse: [2]).
                ].
                front := front + 1.
                back  := back - 1.
            ].
    
            " Check equals 1 only when exactly one 1-bit difference is seen "
            (smudge == 1) ifTrue: [ ^depth ].
        ].
        ^0
    ]

And it basically got left that way, because the solution runs really fast anyways... converting to  numbers and the bit twiddling are enough that the shell time is the same for the solution as for just starting up.

For my little improvement/variation on part 2 today, I made it recursive DFS search, a bit like day 12.  For part 2, smudged matches are a bit like a wild card.  Sometimes you want to pop from you stack to de-nest and other times you don't want to "spend your one smudge" yet and push that value (test #0 in my input was actually a good test for this).  And so in those cases we may recurse twice (if the first try comes back zero (meaning it failed)).  Of course, once a path has spent it's smudge, that choice goes away for the rest of the branch and it's just doing part 1.

Which means, that, yes, I have added to my TODO to upgrade that further to being able to do both parts in the same search at the same time (in base case you just catch if it's 0 or 1 smudge and prune more before you get there).

⇧ **6** ⇩ (100% upvoted) · 💬 **9** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1wf04ep/2023_day_13_in_review_point_of_incidence/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1wf04ep>

---

**💬 Comments** (9 archived) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Sep 13, 2026, 12:42 UTC

As usual, I wasn't programmer efficient—almost a given while programming in C. Did manage to get it much faster than [maneatingape](https://github.com/maneatingape/advent-of-code-rust#2023)'s 66 µs by extensive bit twiddling: 20 µs on an M4, 59 µs on a RPi5 https://github.com/ednl/adventofcode/blob/main/2023/13.c

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wf04ep/2023_day_13_in_review_point_of_incidence/p9jc7gf/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9jc7gf)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 13, 2026, 17:59 UTC
>
> We are probably more or less equivalent, once again. :-)
>
> Just checked my acer: 28.8 us (vs 52.8 on the Surface).
>
> Obvious ideas still not tested: AIX movemask to extract the '#' status for all points on a line.
>
> Recursive chunk-wise bit matrix transpose: This is a bit more difficult than for a square matrix, but not horribly so since we don't need to overwrite the source, just do the inner square first, then do the remaining n\*m slice in n\*n blocks.
>
> It is the mirror-checking code that does the major part of the work, solving both parts at once like this:
>
>     fn mirror(out:&[u64], p1:usize, p2:usize) -> (usize, usize)
>     {
>         let mut res:[usize;2] = [p1, p2];
>         for i in 1..out.len() {
>             let mut diff = (out[i] ^ out[i-1]).count_ones();
>             if diff <= 1 {
>                 let mut up = i-1;
>                 let mut dn = i+1;
>                 let mut mirror = true;
>                 while up > 0 && dn < out.len() {
>                     diff += (out[up-1] ^ out[dn]).count_ones();
>                     if diff > 1 {
>                         mirror = false;
>                         break;
>                     }
>                     up -= 1; dn += 1;
>                 }
>                 if mirror {
>                     res[diff as usize] = i;
>                     if res[0] != 0 && res[1] != 0 {return (res[0],res[1])}
>                 }
>             }
>         }
>         (res[0],res[1])
>     }
>
> One XOR and one BITCOUNT instruction to compare two lines make for very fast pruning of both initial negatives and near matches that fail later in the process.
>
> I don't have any easy way to generate performance histograms of Rust on Windows (in order to figure out where the larger parts of the processing time is spent), something I've been used to since the early 1990'ies. :-(  
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wf04ep/2023_day_13_in_review_point_of_incidence/p9lc3g8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9lc3g8)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 13, 2026, 18:58 UTC
> >
> > I checked godbolt: I'm pretty sure clang is recognising my bit matrix transpose and turns it into a block of AVX instructions!
> >
> > The transpose function is only called once, so it ends up imbedded (inlined into) in the full process() logic, but I can't see any other code block which would be suitable for AVX optimization:
> >
> >     fn transpose(inp:&[u64], xlen:usize) -> Vec<u64>
> >     {
> >         let mut out:Vec<u64> = Vec::new();
> >         for y in 0..xlen {
> >             let mut bits = 0;
> >             for x in 0..inp.len() {
> >                 let b = (inp[x] >> y) & 1;
> >                 bits += b << x;
> >             }
> >             out.push(bits);
> >         }
> >         out
> >     }
> >
> >   
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wf04ep/2023_day_13_in_review_point_of_incidence/p9lrcxi/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9lrcxi)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Sep 14, 2026, 01:47 UTC
> > >
> > > Yes, I'm sure this is effectively the same, but I haven't checked the translation:
> > >
> > >     static void transpose(const u32 *const restrict src, u32 *restrict dst, const u32 rows, const u32 cols)
> > >     {
> > >         for (u32 j = 0; j < cols; ++j) {
> > >             u32 n = 0;
> > >             for (u32 i = 0; i < rows; ++i)
> > >                 n = n << 1 | (src[i] >> (cols - j - 1) & 1);
> > >             *dst++ = n;
> > >         }
> > >     }
> > >
> > > I got a small speedup from replacing all int with u32 (maybe), eliminating min/max functions that were only used once (maybe), adding restrict to the transpose function params (probably). Now: 18 µs on M4, 25 µs on M1, 56 µs on Pi5.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wf04ep/2023_day_13_in_review_point_of_incidence/p9o6cqe/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9o6cqe)</sub>
> > >
> > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 14, 2026, 07:01 UTC
> > > >
> > > > The only transpose difference is that you generate the new bit lines from the high end, while I use natural order for incoming bits so that I have to do a variable shift to place the next bit correctly: Since we're seeing similar times, clang must turn both patterns into effectively the same SIMD block. :-)
> > > >
> > > > This might be the first time I have seen a compiler write better code than what I could have done myself, at least without first having to make it non-portable.
> > > >
> > > > The POPCNT generator also recognizes several patterns, but there I prefer to use the Rust standard count\_ones().
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wf04ep/2023_day_13_in_review_point_of_incidence/p9pgt5a/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9pgt5a)</sub>

---

**[u/TheZigerionScammer](https://www.reddit.com/user/TheZigerionScammer/)** · Sep 13, 2026, 11:08 UTC

Hmm, I didn't think about the stack way of checking for symmetries, that approach was probably better than what I did where I manually checked every line of symmetry to see if the relevant number of lines on either side match.

My biggest pitfall was, in part 2, my code detecting the same mirrors from part 1 because sometimes the smudge doesn't break the symmetry of the original mirror, but you can't use it as the same answer again, does your code take that into account because I don't see it mentioned, or does the way you programmed it ignore when zero bits have been changed automatically?

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wf04ep/2023_day_13_in_review_point_of_incidence/p9ixsi7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9ixsi7)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Sep 13, 2026, 13:50 UTC
>
> This problem just sounded like a classic motivation for PDAs from CS class.
>
> As for how this handles that... it requires smudge == 1 to return a symmetry, otherwise it returns 0 at the end.  This is true of the new recursive version too... the base case is:
>
>     return ($smudge ? scalar(@cols) : 0)  if (!@stack);
>
> Making use of the guaranteed end margin (since its only testing forwards), it returns the number of columns remaining (which is guaranteed non-zero), which is converted to the mirror line at the top.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wf04ep/2023_day_13_in_review_point_of_incidence/p9jpd62/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9jpd62)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 14, 2026, 12:13 UTC

My m4 solution for this day came in under 100ms, although in 2023 this was the point where I started being perpetually behind (did not solve this until the 15th, because I was dividing my time on trying to get other missing stars as well). For each nxn grid, my solution visited each starting point from 1 to n to perform both a horizontal and vertical scan, with another bit of state if I had used up the smudge yet, and scoring a scan if one of the two directions from the scan reached the edge.  So O(n\^2) scans (n starting points times n/2 lines compared per starting point per direction), but when max n is 17 and my scans short-circuited on the first non-smudgeable comparison, it is not too time-consuming.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wf04ep/2023_day_13_in_review_point_of_incidence/p9qlbpo/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9qlbpo)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 13, 2026, 15:06 UTC

I solved it originally quite brute force with Perl.
Yesterday I implemented a proper bitmap Rust solver. I did both parts at once by not testing for equality but by checking that (prev<sup>curr).count_ones()</sup> <= 1

I transpose the bit matrix if one or two solutions are missing, then use the same horizontal mirror code. 52us on my Surface.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wf04ep/2023_day_13_in_review_point_of_incidence/p9k5y2t/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9k5y2t)</sub>
