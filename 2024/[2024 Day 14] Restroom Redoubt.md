# \[2024 Day 14\] In Review (Restroom Redoubt)

`Other`

Today we're back at Easter Bunny HQ to use the bathroom.  Last time we were here we were dealing with entering codes on a keypad, but now they've upgraded to swarms of patrolling robots that we need to avoid.

The input is a list a 500 robots, with a 2D starting position and a velocity vector.  The robots will not collide and teleport to wrap around on the sides.  The room is 101x103 (a pair of twin primes).  For part 1, we're calculating a hash of the positions after "simulating" 100 seconds (naturally, there's no need to run all the seconds,  you can get the position directly with `(pos + 100*velocity) % roomsize`), which involves dividing the grid into quadrants (tossing out the axis), and multiplying the number of robots in each of the four. 

The real fun for this one is part 2.  Suspecting that these might actually be North Pole robots, we're given the task of finding the hard-coded Easter Egg: most of the robots at one point will arrange themselves to form the image of a Christmas tree.  No example is given of what that looks like or exactly means, only that it happens.  And so it's left to us to work out a heuristic or approach to find that.  Which, I remember for some people, was just calculating images for every second and dumping them in a folder and looking through the icons.

I also remember that another heuristic some people used (and got away with) was the assumption that the tree would occur at the time when no robots overlapped.  That's sort of "reading the mind of the creator" puzzle solving... it essentially assumes that the initial state was created by backtracking from the target (a safe assumption), but also that that was produced that without an overlap (one could have been set or the input generator could have been generated one randomly).  So that last bit isn't so safe, but it practice it works here.

My initial approach though was using the heuristic that an image of a Christmas tree will require a lot of the robots to be orthogonality adjacent.  So I just simulated second by second and output the grid each time the number of adjacent robots improved until I saw the tree.  Which was also the first time that more than half the robots were involved (thus "most of the robots" as described) so after submitting the answer, I just changed the check to use that.  This is a bit slow, but pretty much guaranteed.

For Smalltalk (which is considerably slower), I took advantage of having seen the tree to do a bit better, and having seen how small the image is went with variance (I remember people experimenting with all sorts of heuristics, including using the hash from part 1... and the signal of the tree tends to be very strong, and so works well with many, many things).  And after doing a solution with that, I then realized that it doesn't need to be precise, and so I loosened things a bit by going with the approximation of using a running mean (calculating and using the mean as we go... after 500 points, this ends within 2% of the actual variance).  And it was simple and faster:

    approxVariance [
        | sum var |
        sum := 0.
        var := 0.

        self keysAndValuesDo: [:i :val |
            sum := sum + val.
            var := var + (val - (sum // i)) squared.
        ].

        ^var // self size
    ]

The bigger trick was taking advantage of the prime side lengths, which guarantee that all the robots are moving in cycles of 101 on their x-coordinate and 103 on their y.  And so by just running things for 103 seconds (tracking the times of minimum variance for x and y independent of each other), we have all the information needed (for both parts):

    invMod := (dims x) raisedToInteger: (dims y - 2) modulus: (dims y).
    ('Part 2: %1' % {minX + ((invMod * (minY - minX) \\ dims y) * dims x)}) displayNl.

For the Perl version of the same approach, I decided to use libraries and actually call a Chinese Remainder implementation for once (I figure I did this mostly to have one coded for reference somewhere):

    say "Part 2: ", cr_combine( mod($minX, $DIM[X]), mod($minY, $DIM[Y]) )->residue;

Of course, the exploration into a variance approximation was in preparation for a dc solution.  And I did do that, but then considered, after seeing how strong the signal was, just using a constant mean of 50.  Which produces an error of 49% on one of the critical iterations, but the signal is so strong you'd need more than 100% error to lose it (and the rest all come within 2%):

    tr -- '-p=v,' '_ ' <input | dc -f- -e'[1[rld+lm%d51-d*3Rdd4Rrlvx+rlVx1+dlm!<I]dsIx+s.]sR[s.d]sN[d[d3Rdlvx3Rlvx<Nr1-d0<L]dsLx+]sF[A3dsm+sd[;v]sv[:v]sVrlRxA1dsm+sd[;w]sv[:w]sVlRxz0<M]dsMxA1lFx[;v]svA3lFxd3Rr-A1+51*A1%A3*+p'

Part 1 was also pretty fun to do in dc:

    tr -- '-p=v,' '_ ' <input | dc -f- -e'[lydd*v/lxdd*v/2*3r-+d;q1+r:q]sQ[A3+A0*3R+A3%51-rA1+A0*3R+A1%50-dsxrdsy*0!=Qz0<M]dsMx6;q4;q*2;q*0;q*p'

The trick in here to quarter things is that I calculate the positions on the residues of [-50,50] and [-51,51].  So if `x*y == 0` that's on an axis and should be ignored.  Then I get the signs of the values (`dd*v/`, safe because we know it's non-zero), and use this simple hash to track them:

    2*3r- +                     # index = 3 - sign(x) * 2 + sign(y) => {0, 2, 4, 6}
    d;q 1+ r:q                  # q[index]++

This is one of the most memorable problems in this year.  There is so much freedom given on what you can do for part 2.

⇧ **3** ⇩ (100% upvoted) · 💬 **10** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1x5jfsv/2024_day_14_in_review_restroom_redoubt/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1x5jfsv>

---

**💬 Comments** (10 archived) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 14, 2026, 12:15 UTC

If you don't have a Chinese Remainder library, this is the manual way. Once you have the `tx` for minimal variance of x values on the interval `t=[0,X)` and same for `ty` on `t=[0,Y)`, you know that:

    t = tx (mod X) => t = tx + k * X
    t = ty (mod Y)
    => t = tx + k * X = ty (mod Y)
    => k = invX * (ty - tx) (mod Y)
    => t = tx + (invX * (ty - tx) (mod Y)) * X

where invX (mod Y) = pow(101,-1,103) = 51, because `101 * 51 = 5151 = 1 (mod 103)`, so the time `t` you want is

    t = tx + (51 * (ty - tx + 103) % 103) * 101

where the +103 is to preempt negative ty-tx. And here's [how to calculate the modular multiplicative inverse](https://github.com/ednl/adventofcode/blob/main/modmulinv.c) if you don't have a 3-way pow() function:

    // Modular multiplicative inverse
    // https://en.wikipedia.org/wiki/Extended_Euclidean_algorithm#Modular_integers
    static bool inverse(const int64_t a, const int64_t m,
        int64_t *const restrict gcd, int64_t *const restrict inv)
    {
        int64_t t = 0, tnew = 1;
        int64_t r = m, rnew = a;
        while (rnew) {
            const int64_t q = r / rnew;
            int64_t tmp = t - q * tnew; t = tnew; tnew = tmp;
                    tmp = r - q * rnew; r = rnew; rnew = tmp;
        }
        *gcd = r;
        *inv = t < 0 ? t + m : t;
        return r == 1;
    }

With pre-calculating the inverse and optimised parsing for known-good input, that gives me a runtime of 17.4 µs on M4, 25 µs on M1, 107 µs on Pi5. https://github.com/ednl/adventofcode/blob/main/2024/14.c

Theory explanation also seen at https://www.reddit.com/r/adventofcode/comments/1he0asr/2024_day_14_part_2_why_have_fun_with_image/ by [/u/i\_have\_no\_biscuits](https://www.reddit.com/user/i_have_no_biscuits/)

<sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x5jfsv/2024_day_14_in_review_restroom_redoubt/pgobdf3/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pgobdf3)</sub>

> **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Oct 14, 2026, 20:08 UTC
>
> This is neat. It's worth calling out that by making the value of the modulus (101 or 103) `const`, the compiler can [work its magic](https://iifx.dev/en/articles/460534206/the-compiler-s-secret-generating-magic-multipliers-for-constant-modulo), speeding up the calculation by about 3x.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x5jfsv/2024_day_14_in_review_restroom_redoubt/pgrdr32/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pgrdr32)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 14, 2026, 20:49 UTC
> >
> > Thanks. I have them as defines or const, right? One time as function parameter which *is* `const` but I know the compiler can't optimise that the same way. C++ or C23 might be better at picking up what's really constant but e.g. you can't use `constexpr` for function parameters. That's why I thought about just repeating the code: once with `X` and once with `Y`. But in the end I decided that was too silly.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x5jfsv/2024_day_14_in_review_restroom_redoubt/pgrnqer/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pgrnqer)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Oct 14, 2026, 22:42 UTC
>
> The real manual way is to just sieve, as I've done many times before.  But for this one (because it's only 2 equations, so I guess it felt silly to sieve), I worked out the equation like you did, but used Fermat's Little Theorem for the invMod, for the Smalltalk solution (because that's an easy thing to remember... a<sup>p</sup> = a, a<sup>p-1</sup> = 1, so a<sup>p-2</sup> = a<sup>-1</sup> ).  For the dc, since the invMod is of the dimensions of the grid, I just precalculated it, although it would be easy to do because dc has a expmod operator (`dc -e"101 101 103 |p"`, which is just 51).
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x5jfsv/2024_day_14_in_review_restroom_redoubt/pgscg0z/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pgscg0z)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Oct 14, 2026, 11:29 UTC

Part 2 was hard, in that I wanted to solve it myself before viewing any megathread or visualization posts, but did not know what I was looking for. My first guess was that the tree would be centered and thus reusing the part 1 hash until left=right - but the three frames out of 10403 with that property in my input were not it. Also, thanks to the background noise, attempting to find a frame with the first 5 lines blank was not successful. Then I hit on a working assumption - if most of the bots are in a tree shape, say 400 out of 500, and that shape is roughly triangular with a base parallel to the x-axis (whether hollow or filled), then at least 15 bots should be sequential on the base of the tree. And if I store the grid packed in bytes, then no matter what bit alignment that run of 15 bits starts on, at least one byte of my packed grid would be 0xff. And sure enough, with 42 seconds of runtime, the first frame I hit with a value of 0xff in the packed grid was my answer (ie. my initial algorithm runtime was input-dependent, because I stopped at the first rather than running all 10403 frames).

At that point, with the image in hand, I enjoyed the visualizations and the megathread observations about CRT used on per-axis patterns. I quickly recoded to run just 103 iterations, where for each row and column, I computed the truncated integer mean of all bots in that frame, then summed the squared delta of each bot from that mean. It's not quite the true statistics variance since I did not use floating point and did not divide the sum of squares by the population size, but it is accurate enough to make it blatantly obvious which frame produces the smallest pseudo-variance in bith x and y directions. At which point combining those two remainders into the common frame among 10403 was cheap, and my total runtime dropped to 480ms. And that runtime is now consistent no matter how early or late in the 10403 frames that the two cycles align.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x5jfsv/2024_day_14_in_review_restroom_redoubt/pgo3l48/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pgo3l48)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Oct 14, 2026, 09:12 UTC

Oh boy, this was a bit of a journey!

**Attempt #1**

Since this puzzle is a callback to [2018 day 10](https://adventofcode.com/2018/day/10) my first thought was to take exactly the same approach and look for the frame with the minimal bounding box. Turns out the (literal) background noise stops this from working, but at least it was quick to try out.

**Attempt #2**

The ol' mk 1 eyeball! I got the image animating on screen and played it through at 10x speed, hitting stop on the debugger when it visually clustered. I then progressively narrowed the start and stop of the playback window and decreased the speed until I found the frame which had triggered my "that looks like it's nearly something".

As it turns out, there are *loads* of frames with visual clustering which aren't the final image. I didn't realise at the time but from the maths you've covered, those frames are the ones which hit the minimal variance in one axis but not the other.

**Solution #1**

I took a random guess at what the tree image might look like and decided that it might be a stick-figure type image of a Christmas tree, so I started off a search looking for frames which had at least 5 robots in a straight line. Despite the incorrect guess about what the tree would look like this still actually worked so I had an answer, albeit with some very slow code.

**Solution #2**

For my last revisit of this one, forearmed with more knowledge of what the tree should look like, I came up with a "clumpiness" heuristic which works quite well. I bucket the grid into 4x4 squares, adding one for every robot which lands in that square. The final score is the sum of the bucket counts multiplied by the number of robots in that bucket (e.g. 3 buckets with 16 robots in contributes 3x16 to the score, 4 buckets with 2 robots in contribute 4x2 to the score). Filled-in shapes score higher by having a high number of solid 4x4 squares.

For my next re-visit I think I'll go with the per-axis variance scoring, otherwise I'll be waiting a long time for the Pico runtime!

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x5jfsv/2024_day_14_in_review_restroom_redoubt/pgnkvbj/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pgnkvbj)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 14, 2026, 09:22 UTC

 That's an amazing trick! Doing X and Y independently to find out when things line up, I really wish that I had thought of that.

My first solve of part2 took me over 45 minutes while I tried to locate a cycle when almost nothing happened near the top left and right corners, assuming that the image was actually spruce tree shaped. The frame around the image messed that up, but I found it when I looked for vertical lines with many consecutive points.

Having found it I determined that this was the first time with zero collisions, so my Rust code uses that but then has to run for over 4K iterations (out of the 101\*103 max). I've optimized that code a \_lot\_, not just the parsing but also details like making all velocity vectors positive by adding 101 or 103 for negative inputs.

This way the modulus calculations can use unsigned operations which saves a cycle or two when doing the reciprocal mul trick.

It still needs 2.5 ms, so I knew there had to be something really fundamental that I had missed. Thanks again!

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x5jfsv/2024_day_14_in_review_restroom_redoubt/pgnm4ev/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pgnm4ev)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 14, 2026, 15:59 UTC
>
> I implemented a standard minimum variance calculation by first updating all robots while calculating the sum, then divide to get the mean and finally another iteration for the sum of squared deltas.
>
> This version runs very repeatably in 51 us, I calculate the actual iteration by incrementing the xmin and ymin iterations numbers until they line up, this is just over 60 loops for my input so quite quick.
>
>         loop {
>             if xvar_min_index == yvar_min_index {break;}
>             if xvar_min_index < yvar_min_index {xvar_min_index += 101;}
>             else {yvar_min_index += 103;}
>         }
>         let part1 = quad.iter().product();
>         let part2 = xvar_min_index;
>
> I do the part1 calculation inline by checking for iteration 100 and fill in the quad array only then.  
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x5jfsv/2024_day_14_in_review_restroom_redoubt/pgpocni/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pgpocni)</sub>
>
> > **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Oct 14, 2026, 22:26 UTC
> >
> > For brevity, the CRT can replace the loop with `(5253 * xvar_min_index + 5151 * yvar_min_index) % 10403`
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x5jfsv/2024_day_14_in_review_restroom_redoubt/pgs95zh/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pgs95zh)</sub>
> >
> > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 15, 2026, 07:25 UTC
> > >
> > > Thanks! That should be a us or two faster!
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x5jfsv/2024_day_14_in_review_restroom_redoubt/pgur8ku/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pgur8ku)</sub>
