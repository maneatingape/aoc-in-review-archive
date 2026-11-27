# \[2019 Day 16\] In Review (Flawed Frequency Transmission)

`Other`

And so we arrive at The Planet That Must Not Be Named.  Really.  We're "3/4ths of the way through the gas giants", the name is not mentioned once.  Poor Uranus, you get a lot of flak for being boring and even AoC's visit to you doesn't involve anything specific about you other than your distance.  So we essentially get a deep space problem but without using Intcode.

And so we get a number sequence/transform problem based on waves and FFTs.  Part 1 is small and simple enough to do.  And I did it in dc even.  Looking at that code, it's a bit of mess, but its actually using tricks I used in my math library to keep registers clean (like having "return" macros).  Which complicates things for no real benefit here.  Registers are being abused all over, because this was at a time when I was avoiding the non-standard `R` (the large rotate), so stack control was overly limited.

I remember doing this because I had the cute idea of building a little macro state machine to cycle the pattern:

    # State machine, lAx to init, lNx to move to next state
    [  1 sm [lBx]sN ] sA
    [  0 sm [lCx]sN ] sB
    [ _1 sm [lDx]sN ] sC
    [  0 sm [lAx]sN ] sD

It's not intended to be great or amazing... just to encode this one idea I had.

Part 2 is the classic scale up with a trick.  And when doing part 1 it wasn't lost on me while looking at the examples that the lower halves of the calculation were very simple and filled with zeros.  It took a little while to catch on to the fact that part 2 was asking for a section in the last 90% (essentially inside the last line of those size 8 examples).  Deep inside the triangular matrix part where you can just use cumulative sum.  It makes for short code, and a quick submission once you catch on to that.

But, that didn't feel quite right.  So, I followed up by employing what I'd done before for Chronal Charge... prefix sums.  Although, from the back so technically it should be called suffix sums.  Prefix sums are just a way to pre-calculate values so you can get any sum of a range really fast (table[bigEnd] - table[smallEnd]).  And the more ranges you want the better it is to build... and we want tonnes if we want to be able to get near to the front.  And so I did a C version, it allocates buffers for the signal and suffix array, and calculates the suffix array, and proceeds to do the calculation.  Repeat a hundred times.  It does things really fast, unless you want an offset in the first 1000.  Then it starts to grind a bit, because the number of ranges you need to sum increases like 1/x curve as you get closer to the front.

It was only afterwards, reading on Reddit, that I found out other ways involving Lucas' Theorem, CRT, and binomial coefficients.  I do have a TODO in the directory telling me to probably do such a thing, but I never have.  So I really can't talk to much about how that goes.  I have a solution that does things in the first half, but is painful if you want things right at the front.  It's more than an input needs.

This one felt pretty intense for a Monday problem.  It has a trick to maker it easy, but you need to find that trick.  But it is day 16.

⇧ **3** ⇩ (100% upvoted) · 💬 **2** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1terjol/2019_day_16_in_review_flawed_frequency/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1terjol>

---

**💬 Comments** (5 archived; Reddit counted 2) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 16, 2026, 16:16 UTC

https://www.reddit.com/r/adventofcode/comments/ebb8w6/2019_day_16_part_three_a_fanfiction_by_askalski/ has a crazy extrapolation of the problem that depends on the binomial coefficients and Lucas' theorem speedups. My git history shows I attempted that solution in m4, but only after heavily transcoding from other's solutions (ie not something I figured out the solution myself)

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1terjol/2019_day_16_in_review_flawed_frequency/om5jq9c/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_om5jq9c)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 28, 2026, 20:15 UTC
>
> I played around with my "part 3" solution in m4, and reduced it from taking over 5 minutes to now completing in 45 seconds.  In part 2, you can exploit the cyclic nature of C(99+k,k)%2 every 128 values of k, and C(99+k,k)%5 every 125 values of k, as well as the cycle of 650 bytes of your input, with an end result of inspecting just 2652 coefficients per output digit. But the part 3 challenge intentionally has too many phases to reach a cycle, so the fastest approach I know still ends up having to compute over 1 million combinations per output digit. But, after realizing that C(287029238941+k,k)%2 is going to be the same as C(0x469c9d+k,k)%2 for any k < 6290000, and a similar cutoff for the %5 computation, that means I can compute the combinations using just 32-bit math instead of needing my 64-bit math overhead.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1terjol/2019_day_16_in_review_flawed_frequency/oofufsf/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oofufsf)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · May 17, 2026, 09:02 UTC

I'm not sure if this came from the megathread or I figured it out myself (I would say unlikely because I don't immediately understand why it works now...) but this is a very simple way to get part 2 without Lucas' Theorem or Chinese Remainder Theorem. It is like Pascal's Triangle or your suffix sums. Runs in 69 ms on my computer. In C:

    // Storage space from offset onwards to 10000 * length of input
    const int size = N * M - offset;  // 6500000 - 5977567 = 522433 (must be <= SIZE)

    // Initialise vector with input, from offset
    // Can't use memcpy because char->int (int is faster)
    {
        int i = 0;
        for (int j = offset % N; j < N; ++i, ++j)  // 5977567 % 650 = 167
            vec[i] = input[j];
        while (i < size)
            for (int j = 0; j < N; ++i, ++j)
                vec[i] = input[j];
    }

    // 100 Repeated phases
    for (int phase = 0; phase < P; ++phase)
        // Reverse to avoid O(N!)
        for (int i = size - 2; i >= 0; --i)
            // Each element is the sum for the next one
            vec[i] = mod10[vec[i] + vec[i + 1]];

    for (int i = 0; i < 8; ++i)
        putchar('0' + vec[i]);  // solution to part 2

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1terjol/2019_day_16_in_review_flawed_frequency/om9xjgl/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_om9xjgl)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · May 19, 2026, 08:24 UTC
>
> That's pretty much my cumulative sum solution.  The suffix sums expand the idea so it can go into the first half... it actually runs slower on the actual input than the initial solution because there's two passes (I could special case it, but the point of that solution is to give it small offsets).  The cumulative sum table is pass one.  Pass two is calculating the sum of all the necessary ranges... which for offsets in the second half is just one range of the entire sum (it's calculating the same value, from the value, so it's essentially copying).  The suffix table doesn't really benefit until you get a lot of ranges you need the sums of.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1terjol/2019_day_16_in_review_flawed_frequency/ommuo54/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ommuo54)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · May 20, 2026, 21:03 UTC

I don't understand my Rust code!

I will have to reread the puzzle text if I'm going to figure it out, but it really looks like a brute force approach:

157ms total time which is almost three orders of magnitude more than [u/maneatingape](https://www.reddit.com/user/maneatingape/) :-(

The only slightly suspicious part is where I'm in part2 is replicating the input pattern 10k times, but I guess that's part of the problem specification? ... Yeah it is.

I will have to ponder this a bit more to figure out ways to make it significantly faster, without looking at any hints...

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1terjol/2019_day_16_in_review_flawed_frequency/omxrw96/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_omxrw96)</sub>
