# \[2016 Day 15\] In Review (Timing is Everything)

`Other`

Today we find an interactive sculpture that we can play for fun and prizes.  It's made of spinning disks at different heights and we can try to drop a spherical capsule so that it falls through the holes in them and comes out the bottom.

The input is nicer than it needs to be.  All the discs are ordered (and 1 below each other) and all the positions are from time=0.  So if you're grabbing the numbers on a line to parse (the input is sentences without keywords), the first and the third one can be completely ignored if you want.  

The ultimate problem is a system of modular equations.  You want to arrive at each disk when `time + disc[pos] + disc[depth] ≡ 0 mod disc[size]`, where time is the variable to solve.  And since all the sizes are prime (and thus pairwise coprime) we know that there must a solution thanks to the Chinese Remainder Theorem.

And the CRT has a nice constructive proof using values you can get from the Extended Euclidean Algorithm for gcd.  I remember learning it in class decades ago, but I don't remember the details.  It's also available in many libraries... but then I'd have to look it up and figure out how that works.  All of which is too much trouble for me, because I'm happy using CRT to just to assert that the solution exists and then sieve the answer.

Because sieving is going to be fast enough.  It'd be hard for it not to be with the limit on the size of the answers and the fact that multiplication makes it scale quickly.

The sieving works like this:

    $time = 0;
    $factor = 1;
    foreach my $d (@disc) {
        $time += $factor  while (($time + $d->{depth} + $d->{pos}) % $d->{size} != 0);
        $factor *= $d->{size};
    }

Since the sizes are all prime, the factor can just be multiplied to get the lcm.  And by moving along at that size, you maintain all the previous solved equations.  Basically, if you want things to stay the same mod 3 and mod 5, just keep adding 15s... until you hit what you want mod 7, you can keep all three by adding 105s.  So simple it makes even doing this sort of problem in dc be nice and short and fast.  And so you don't really need to know a lot about modular arithmetic to understand and solve this... just an intuitive feel for the cyclical nature.  And presented as it is here, its a problem that can help develop that for beginners.

⇧ **1** ⇩ (57% upvoted) · 💬 **4** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1r59nh7/2016_day_15_in_review_timing_is_everything/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1r59nh7>

---

**💬 Comments** (9 archived; Reddit counted 4) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 15, 2026, 13:06 UTC

When I first solved this in 2017 in C, I just brute force every integer until one got past all the slots - and it still completed in milliseconds. Then when I revisited it in 2021 to solve in m4, I lifted my copy-and-paste CRT solver from another year's solution, complete with modular multiplication derived from the Wikipedia description, and was quite pleased that my m4 solution ran faster than the C solution. But it wasn't until this week that I explored solving by sieving - and the solution was faster still because iterating through the various discs (for example, checking at most 11 values for the disc with 11 positions) was less work than breaking out a sequence of bit-at-a-time computations for modular multiplication. The moral: just because an algorithm lets you solve large numbers efficiently, it doesn't mean you have to use it on small numbers.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r59nh7/2016_day_15_in_review_timing_is_everything/o5i26ny/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o5i26ny)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Feb 15, 2026, 14:45 UTC

I went full modular arithmetic and then it solves in less than a microsecond... I also don't have the exact computation ready because I never use these things in every day (business) programming but that is just the reason for me to dive into it and refresh.

    // Bézout coefficients of two numbers a,b
    // Ref.: https://en.wikipedia.org/wiki/Chinese_remainder_theorem#Computation
    //       https://en.wikipedia.org/wiki/Extended_Euclidean_algorithm#Pseudocode
    static Bezout bezout(const int64_t a, const int64_t b)
    {
        int64_t q, tmp;
        int64_t r0 = a, r = b;
        int64_t s0 = 1, s = 0;
        int64_t t0 = 0, t = 1;

        while (r) {
            q = r0 / r;
            tmp = r0 - q * r; r0 = r; r = tmp;
            tmp = s0 - q * s; s0 = s; s = tmp;
            tmp = t0 - q * t; t0 = t; t = tmp;
        }
        return (Bezout){s0, t0};
    }
    // Reduce two congruence pairs of the same variable to one
    // Ref.: https://en.wikipedia.org/wiki/Chinese_remainder_theorem#Existence_(constructive_proof)
    static void reduce(int64_t *const a1, int64_t *const n1, const int64_t a2, const int64_t n2)
    {
        Bezout bz = bezout(*n1, n2);  // Bézout coefficients of two moduli n1,n2
        int64_t n = *n1 * n2;  // new modulus
        int64_t a = (*a1 * bz.m2 * n2 + a2 * bz.m1 * *n1) % n;  // new remainder
        if (a < 0)  // times can't be negative
            a += n;
        *a1 = a;
        *n1 = n;
    }

Debug output:

    disc 1 size 17 pos 15  =>  (t+1+15) % 17 = 0  =>  t = -16 % 17  =>  t ≡  1 (mod 17)
    disc 2 size  3 pos  2  =>  (t+2+ 2) %  3 = 0  =>  t =  -4 %  3  =>  t ≡  2 (mod  3)
    disc 3 size 19 pos  4  =>  (t+3+ 4) % 19 = 0  =>  t =  -7 % 19  =>  t ≡ 12 (mod 19)
    disc 4 size 13 pos  2  =>  (t+4+ 2) % 13 = 0  =>  t =  -6 % 13  =>  t ≡  7 (mod 13)
    disc 5 size  7 pos  2  =>  (t+5+ 2) %  7 = 0  =>  t =  -7 %  7  =>  t ≡  0 (mod  7)
    disc 6 size  5 pos  0  =>  (t+6+ 0) %  5 = 0  =>  t =  -6 %  5  =>  t ≡  4 (mod  5)
    Part 1: t ≡ 400589 (mod 440895)
    Part 2: t ≡ 3045959 (mod 4849845)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r59nh7/2016_day_15_in_review_timing_is_everything/o5iihpk/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o5iihpk)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Feb 15, 2026, 16:37 UTC
>
> Yeah, that looks like the EEA... quotient, remainder, and the coefficients you want.  I'm normally happy just remembering that the regular EA is `(a,b) = (b,a) while (a %= b)`.  You could extend that to EEA with bigger vectors, but it wouldn't be as elegant.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r59nh7/2016_day_15_in_review_timing_is_everything/o5j4urc/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o5j4urc)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Feb 15, 2026, 22:25 UTC
> >
> > Computerphile had a video on Euclid's Algorithm a few weeks ago. Bézout's coefficients get a mention in passing. https://www.youtube.com/watch?v=6Y3jHHE_hbA
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r59nh7/2016_day_15_in_review_timing_is_everything/o5l2dhf/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o5l2dhf)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Feb 16, 2026, 23:12 UTC

Once again, my Perl code is effectively identical to [u/musifter](https://www.reddit.com/user/musifter/)'s shown here.

With small prime numbers, the double loop is quite fast!

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r59nh7/2016_day_15_in_review_timing_is_everything/o5rrzge/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o5rrzge)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Feb 25, 2026, 19:11 UTC

[u/e\_blake](https://www.reddit.com/user/e_blake/) [u/musifter](https://www.reddit.com/user/musifter/)

I wrote a direct translation of my perl sieve code to rust, where I solve part1, then without discarding the current state just run one more iteration with the final (size 11) disk for part2. This is nearly twice as fast as calling solve() two times. I also decided to use u32 for all the variables since they are quite small. (Dropping down to u16 or u8 would probably be slower due to the need to convert back & forth.)

In the end I had to run my process(inp:&str) function 1000 times just to get useful precision:

This took 153 us, so the real time to solve both puzzle parts was 153 ns.

I guess in [u/maneatingape](https://www.reddit.com/user/maneatingape/) 's amazing repository, any sub-us solve ends up as 1 us?

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r59nh7/2016_day_15_in_review_timing_is_everything/o7dmn8k/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o7dmn8k)</sub>

> **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Feb 25, 2026, 21:03 UTC
>
> Yup, anything sub 1µs is rounded up. Actual timings:
>
>     test year2016::day15::parse_bench ... bench:         196.92 ns/iter (+/- 5.66)
>     test year2016::day15::part1_bench ... bench:          25.28 ns/iter (+/- 1.16)
>     test year2016::day15::part2_bench ... bench:          62.65 ns/iter (+/- 0.74)
>
> Your solution is faster :)
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r59nh7/2016_day_15_in_review_timing_is_everything/o7eara7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o7eara7)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Feb 25, 2026, 22:25 UTC
> >
> > It pretty much had to be faster since I'm only doing 7/13 as many disk iterations as you do!
> >
> > (Assuming we all had the same number of disks, just in  different order and/or starting positions.)
> >
> > BTW, the % operations are by far the most expensive step, these could probably be speeded up, with no loss of generality, by creating a cache table of prime reciprocals and then use those. On a modern ARM chip integer division/modulus has however been speeded up so much that reciprocal MUL no longer is faster!
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r59nh7/2016_day_15_in_review_timing_is_everything/o7es1a1/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o7es1a1)</sub>
> >
> > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Feb 26, 2026, 09:39 UTC
> > >
> > > [u/maneatingape](https://www.reddit.com/user/maneatingape/) A final followup to the MOD using DIV vs reciprocal MUL optimization:
> > >
> > > On my Intel cpu, DIV is quite slow (maybe 20 clock cycles?), but doing it via reciprocal MULs require a MUL, SHR, back-multiplication and SUB, so close to 10 clock cycles. I realized today that if I instead calculate stepmod = step % size and then when I add this value use branchless code to select between the result and the result minus the size, then each MOD operation can take 2-3 clock cycles which is also more than twice as fast as the ARM DIV instruction, so it should be a general speedup for all of us:
> > >
> > >     for d in 0..
> > >     disks
> > >     .len() {
> > >       let disk = &
> > >     disks
> > >     [d];
> > >       (
> > >     s
> > >     ,
> > >     p
> > >     ) = (disk.size, disk.pos +
> > >     t
> > >     );
> > >
> > >     p
> > >      
> > >     %=
> > >      
> > >     s
> > >     ;
> > >       let stepmod =
> > >     step
> > >      %
> > >     s
> > >     ;
> > >       while
> > >     p
> > >      != 0 {
> > >
> > >     t
> > >      
> > >     +=
> > >      
> > >     step
> > >     ;
> > >         let pstepmod =
> > >     p
> > >      + stepmod;
> > >
> > >     p
> > >      = if pstepmod >=
> > >     s
> > >      { pstepmod -
> > >     s
> > >      } else { pstepmod };
> > >       }
> > >
> > >     step
> > >      
> > >     *=
> > >      
> > >     s
> > >     ;
> > >     }
> > >
> > > The result was a further drop to 138 ns.
> > >
> > > Note that I also tried to include the last disk in the stack, just remembering the two last t values, but this was slower since in my current code the last disk has a known constant size, so there the reciprocal MUL will be faster.
> > >
> > > I might try to clone your repo and send in a patch.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r59nh7/2016_day_15_in_review_timing_is_everything/o7hknki/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o7hknki)</sub>
