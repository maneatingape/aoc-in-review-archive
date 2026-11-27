# \[2017 Day 16\] In Review (Permutation Promenade)

`Other`

Today we run into a line of dancing programs.  And it's a familiar set of scrambling operations, this time presented in a terse one-line format that's about 48k long.

And so I split the input and made a loop and processed things as we've done before... shift, swap on position, swap on letters.  Part 1 only wants once through, which is pretty quick, and part 2 wants a billion times.  And so I just wrapped it a loop and did added a hash for loop checking... because that's the sort of thing to do.  Find the loop, a little calculation to find where a billion fits into it, output that value.

And sure enough, when this got a hash match at 63, and it's a repeat of the initial state.  So thinking about it, that makes sense, the inverse operation maps to a single string.  If the order of operations had a second way to produce the same result going forward, we'd be able to see the place where it could diverge going backwards.  But that really can't happen... sure you can swap position or letters and end up doing the same thing.  But in doing the inverse operation you always know which of those you're doing... you can't have a swap forward being an ambiguous swap backwards (both are self-inverses).  So, you can just check for the start position, which means that, if you've kept a list of the states, then you can simply get the result with `$list[ 1_000_000_000 % @list ]`.   End result is that it took less that a second, even with running through all the operations 63 times.

But afterwards I did do a "proper" permutation mapping.  And it's got a wrinkle, because shift and swap positions make a nice permutation group to work with (I do twisty puzzles, and so I get to play with alternating permutation groups regularly... trying simple things and noting the cycles they create and seeing if a commutator or mirror or something can make things into a simple tool like a pure 3-cycle).  Swapping based on contents isn't part of that though.  So I just tracked the mapping of letters separately and applied it to the permuted result (it's just renaming of the underlying permutation):

    @str = map {$swap{ $str[$perm[$_]] }} (0 .. $#perm);

Just map the previous str array through the permutation and swap translation (it's a composition of two functions instead of a single, but I rather like it).  I still went with the loop detection (I was just modifying from the original so it was there), but I can see that something this simple is now in the realm of potentially just shooting for the billion, with divide and conquer compositions or potentially brute force.

Overall a nice little scrambling problem.

⇧ **1** ⇩ (67% upvoted) · 💬 **8** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1rv60kc/2017_day_16_in_review_permutation_promenade/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1rv60kc>

---

**💬 Comments** (8 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 16, 2026, 11:10 UTC

My original C solution in 2017 detected the cycle and then skipped ahead based on the cycle length - my git commit even expressed surprise at how fast the cycle occurred. My m4 solution in 2021 just applied the transformation to itself (spin and exchange combine to track which order slots are in, and partner tracks which letter is in a slot) for exponentiation by squaring to reach one billion. Both approaches are much faster than brute force of one billion iterations, but a compiled language can probably still do a brute force in less than a minute.

Interestingly, since the goal is one billion, it is slightly faster to do 36 operations over three variables [a cycle of 9 instances of c2=c1.apply(c1); c5=c2.apply(c2).apply(c1); c10=c5.apply(c5) to grow by powers of ten] than it is to do 43 steps for traditional exponentiation by squaring with just two variables (30 instances of squaring, and 13 instances of applying the square to the accumulator, according to the bits in the binary representation of one billion).

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rv60kc/2017_day_16_in_review_permutation_promenade/oaq9gsl/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oaq9gsl)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 16, 2026, 17:07 UTC

Ah of course, the "partner" transformation is not influenced by the other two or vice versa. So you can do all the transformations in the order they are given in the input file, or you do spin+exchange first and then partner, or partner first and then spin+exchange, and you'll always get the same result. This means the cycle of spin+exchange has to be the same as the cycle of partner, or you wouldn't get back at the start pattern. So for the cycle detection of part 2 you only have to do one! Of course it may not save much time if the remainder is high, because to get the answer you need to do all transformations.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rv60kc/2017_day_16_in_review_permutation_promenade/oas2w61/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oas2w61)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 17, 2026, 03:06 UTC
>
> Cc. [/u/e\_blake](https://www.reddit.com/user/e_blake/) , not sure from your description if this is already what you do, if not it might be a helpful optimisation.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rv60kc/2017_day_16_in_review_permutation_promenade/oav9aro/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oav9aro)</sub>
>
> > **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Mar 17, 2026, 04:15 UTC
> >
> > From the description it would be divide and conquer... composing the transformation is like multiplication, so you can square (apply) the square to get the result of it done 4 times (so you can get to big numbers in O(lg n)).  And the improved version applies the base again to that to make the nickel, and then takes the product of two nickels to make a dime.    Having "decimalized the currency", answers on powers of ten are now easier to build that with just powers of 2, saving some compositions.
> >
> > What you're talking about is using the subcycles to shorten things.  Completely separating the permuting from the relabeling.  Which is very cool.  
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rv60kc/2017_day_16_in_review_permutation_promenade/oavj519/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oavj519)</sub>
>
> > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 17, 2026, 10:58 UTC
> >
> > Composing a solution for exponentiation by squaring takes O(log m) steps where m is the size of the goal, no matter the size of any cycles. Your solution of finding the LCM of two independent cycles takes O(a+b) steps of linear compositions to check if you have found the cycles of length a and b yet. Your input giving a=15 and b=12 takes fewer composes (27) than my exponentiation which took 36 steps (and where each step is a double-compose, so really 72 arrays visited during part 2) - but now I'm curious as to what cycle lengths other inputs have, to see if finding the cycle is ever slower than blind exponentiation. But I did find it easy to track the two arrays packed as 64-bit quantities - 4 bits per slot number over 16 slots.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rv60kc/2017_day_16_in_review_permutation_promenade/oawr5jl/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oawr5jl)</sub>
> >
> > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 17, 2026, 11:27 UTC
> > >
> > > The example program (with 5 slots) has a cycle of 8 for `s+x` and 2 for `p`. Group theory may have other notions we can use. For example, on our full input, any sequence of just `s` will have a cycle of 16 or one of its factors, it requires `x` to get longer cycles. But I am not strong enough in group theory to have an intuition as to whether `s+x` is enough to get all 16! permutations (more than 10 billion - so a theoretical worst-case input would not cycle by the limit we care about), or is instead constrained enough to guarantee that all inputs still have a relatively small cycle.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rv60kc/2017_day_16_in_review_permutation_promenade/oawuzp3/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oawuzp3)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 17, 2026, 15:10 UTC
> > >
> > > > track the two arrays packed as 64-bit quantities - 4 bits per slot number over 16 slots, one for s+x and one for p.
> > >
> > > Yes, I did that too, but it was still somewhat awkward to swap nibbles and to find them to join the s+x and p results. I used this for both exchange moves on the s+x state and partner moves on the p state:
> > >
> > >     // Swap nibbles at 2 different positions (0..15) where pos1 < pos2
> > >     static uint64_t xchg(const uint64_t x, const int pos1, const int pos2)
> > >     {
> > >         const int shift = (pos2 - pos1) << 2;  // x4: from nibbles to bits
> > >         const uint64_t val1 = (x & sel[pos1]) << shift;
> > >         const uint64_t val2 = (x & sel[pos2]) >> shift;
> > >         const uint64_t base = x & clr[pos1] & clr[pos2];
> > >         return base | val1 | val2;
> > >     }
> > >
> > > where `sel` and `clr` are predefined masks. This structure for the p state means I still had to look up nibble positions to join the states:
> > >
> > >     // Nibble index (0..15) of nibble value (0..15)
> > >     static uint64_t nibpos(uint64_t x, const uint64_t val)
> > >     {
> > >         uint64_t nib = 0;
> > >         for (; (x & 15) != val; x >>= 4, nib++);
> > >         return nib;
> > >     }
> > >     // Make complete dance from "spin+exchange" state (perm) and "partner" state (swap)
> > >     static uint64_t dance(uint64_t perm, const uint64_t swap)
> > >     {
> > >         uint64_t x = 0;
> > >         for (int i = 0; i < 16; i++, perm >>= 4)
> > >             x |= nibpos(swap, perm & 15) << (i << 2);
> > >         return x;
> > >     }
> > >
> > > Of course this `dance()` is only called twice so the time it takes is insignificant compared to the `xchg()` function. Runs in 253 µs on an Apple M4, 696 µs on a Raspberry Pi 5. Source code with compilation and measurement instructions, also takes input via pipe/redirection: https://github.com/ednl/adventofcode/blob/main/2017/16alt.c
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rv60kc/2017_day_16_in_review_permutation_promenade/oaxyjqd/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oaxyjqd)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 17, 2026, 13:02 UTC

Eric [admitted](https://www.reddit.com/r/adventofcode/comments/7k572l/comment/drbp3fi/?utm_source=share&utm_medium=web3x&utm_name=web3xcss&utm_term=1&utm_content=share_button) we nearly got a much easier part 2 of 1 million (rather than 1 billion) iterations.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rv60kc/2017_day_16_in_review_permutation_promenade/oax9rkg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oax9rkg)</sub>
