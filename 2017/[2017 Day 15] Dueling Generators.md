# \[2017 Day 15\] In Review (Dueling Generators)

`Other`

Today we're helping judge a pair of pseudo-random number generators.  One is "malfunctioning"... but not really.

As someone who learned early on to dig around in h files and library code for answers, the magic numbers in the question were pretty familiar.  The algorithm is an LCG (linear congruential generator) and here we have the [Park-Miller one (aka minstd)](https://en.wikipedia.org/wiki/Park%E2%80%93Miller_random_number_generator).   Which one is it?  Answer:  it's both!  "A" is the initial version and "B" has a value they came up with later that performs slightly better on some benchmarks.

The key thing to remember about minstd, is that it's "minimum standard".  It does not stand up to abuse well, but it can be calculated with bit-operations quickly and will perform about as well as an LCG can.  Which isn't great.  I remember in University, a friend was writing a Hexagram generating program and asked for help.  Even before he continued I had a hunch... when he said it was only producing 2 different hexagrams, I didn't need to see output or the code to tell him the problem.  The standard PRNG for the C library on the school's machines was an awful LCG... it was one with low periodicity in the low bits.  The lowest bit alternated on a cycle of 2.  Which basically tells me that even though I don't remember the details on it, it probably had a modulus that was a power of 2.  Minstd at least uses a Mersenne prime for the mod, which results in this NOT being a problem.  You're not going to get short periods like that here, so I didn't even think of looking for those.

But there other issues... like low dimensionality (LCGs top out around 5 IIRC).  Basically, if it takes multiple random numbers to get to a section of code, things start becoming less random in that section (the code might say roll 1-8 uniformly, but only a couple of those values can happen in accutality).  Which is why you shouldn't use minstd for games or serious simulations.  And that might come into play for a problem like this where we're tying multiple rolls together for part 2, but I'm not an expert in defeating PRNGs... just someone that's had to deploy them at times and know what's solid.

And so I just brute forced this... but not in a completely basic way.  I used bit operations which helps quite a bit (if you don't know how, check the Wikipedia link above... it has a couple implementations).  Gets things down to 10s in Perl, and if you compiled it in C it's going to be much, much faster.  In fact, it wouldn't surprise me if optimizations on a C compiler would translate the mods into bit operations (certainly the 4 and 8, if not the 2<sup>31</sup> \- 1).  Giving you the boost without even having to know you got it.

⇧ **1** ⇩ (67% upvoted) · 💬 **8** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1ruahzy/2017_day_15_in_review_dueling_generators/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1ruahzy>

---

**💬 Comments** (8 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 15, 2026, 11:21 UTC

This one is a CPU burner no matter how you implement it (a minimum of 80 million computations). But at least you do not have to do any hardware divisions. Calculating %0x7fffffff can be done with just bitwise math: https://www.reddit.com/r/adventofcode/comments/7jxkiw/comment/drazokj/ shows how to do it when you can use a 64-bit temporary. Basically `u64 t = a * b; t = (t & 0x7fffffff) + (t >> 31); return (t >> 31) ? t - 0x7fffffff : t`.

Even if you don't have 64-bit math, it is possible to exploit that b is only 16 bits to compute the result in just two 32-bit multiplies and some adds and shifts, which is still faster than a hardware division. For more gory details of how this works, research Montgomery modular multiplication then read my post here https://www.reddit.com/r/adventofcode/comments/mln10b/2017_day_15m4_solution_using_signed_32bit_math/ I later optimized my m4 solution to run in 7m27s by splitting the math 16/15 instead of 15/16.

    define(`R', `R1(`($1>>15)*$2',`($1&32767)*$2')')
    define(`R1', `R2(E(`$2+(($1&65535)<<15)+($1>>16&65535)'))')
    define(`R2', `E(`($1&2147483647)+($1<0)')')

That still puts this day as the fourth slowest across all 524 stars (only 3 of the 4 md5 are slower)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ruahzy/2017_day_15_in_review_dueling_generators/oajzxo9/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oajzxo9)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 15, 2026, 11:49 UTC
>
> I was surprised in testing in Godbolt that gcc is able to rewrite %0x7fffffff into something that avoids `div` on x86 but is still slower than the Mersenne trick, and both clang and Rust still use `div`.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ruahzy/2017_day_15_in_review_dueling_generators/oak3ddl/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oak3ddl)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Mar 15, 2026, 11:50 UTC
>
> Yeah, the wiki page gives both that 64-bit version and two ways to do it with 32-bits.  One of which is to do it with 16-bit multiplies and bit shifts.  The other is Schrage's method, and it's got a whole section explaining and proving it.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ruahzy/2017_day_15_in_review_dueling_generators/oak3dwi/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oak3dwi)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 15, 2026, 12:10 UTC

One benefit of the generators used here is you can easily compute seed n+k given seed n (modular power multiplication), then kick off parallel generators after subdividing the problem into ranges.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ruahzy/2017_day_15_in_review_dueling_generators/oak60ey/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oak60ey)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 15, 2026, 12:45 UTC

My naive Python version, just straight up multiply and mod, but bitmask to test equality, runs in 10.1 SECONDS. I saved this in my repo with annotation "Code by Eric Wastl / topaz / fizbin": [paste](https://topaz.github.io/paste/#XQAAAQBGBwAAAAAAAAA0m0pnuFI8c+qagMoNTEcTIfyUW1xgFU6d32tV7mCeW4wKdnKg9I28Rka6MBN0RahzCZagHwSfmD0dUh8gxeYdKFygU0rIloMzPa/MvAsy16GMe76wPUM+t8jx9eKdZysHaKv8MYfjY12CAikYbImCM9+I1m4r5N08UwK+yxN8L3WDRjiJGvYyShj8W1LGSA4Ipz6ujoU8Gdp2wEtzseHe/hjGJjw1pBz3NQV7Y1Os+WriH4HWCo4VWeru+1sQjA5Zguhs7XOKPUg7rKRI0VYdAmazkwM34gu59EtSaM96kBlNMe427hieavqaYYSGCTO/+uRd7NYMi3f9Ky0AYD43aDJITstFzXtPA54dtsHEok1iNGQNSDKj30MMN1njTf7AEXnLa1D1Pe9fiMokFULv2E5PswEGzfPR/k3v7Ke/JRSCnv4zX5jox3lJdbY6BiAZ0uZ5MnCL9JA+AiunaimgvRK3NnVg3byhyh5o4hWxnIvDESJRsT5WembAIYJFWPtjsXQXr8hpC6K6RBZUDDV2wDvA5y8AwVUPDDBy8o3hfJ/p9AjcmBbxHfplOVECiJhaC65duJUx7JPLhvwbrQaguz8jOxsBb+0ye1ZbiQXwiSsmgOmpKsfEbidSRA62h/eft2ohERRcBE5tPRYiuiaUT7/Nm7xgs/qsz3MfkHi6JI4SsKqH3uOnFnUSlGC4xdneWVC3l4QqmyidDyzPuv5i2l9Gaxi454XFgNoiVEC3IBsAJFQ5z+7W4I9vIS5E0Ig8Ir6mV+6D+40Lz2wNPDG8lhOo3rmcZ9kE9KZBWXS8YSkR8H262UymGjeFOp77ZJK07fTN2voFdNeB5z5BtoK3hP/tvu7W) which runs in 400 MILLISECONDS (timing does not include numpy import).

The [/u/askalski](https://www.reddit.com/user/askalski/) C version with while loop as shown by [/u/BumpitySnook](https://www.reddit.com/user/BumpitySnook/) runs in [153 ms](https://github.com/ednl/adventofcode/blob/main/2017/15.c). In my testing, the while loop was a lot faster than the `?:` from [/u/e\_blake](https://www.reddit.com/user/e_blake/) . I imagine Eric's vectorised version in C would do a lot better still.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ruahzy/2017_day_15_in_review_dueling_generators/oakay3o/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oakay3o)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 15, 2026, 13:54 UTC
>
> I can't remember how [/u/topaz2078](https://www.reddit.com/user/topaz2078/) came to post a code solution, I was not here in 2017. Maybe people challenged him to prove his own "at most 10 seconds on 10 year old hardware" guidance (or what was it exactly).
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ruahzy/2017_day_15_in_review_dueling_generators/oaklwqe/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oaklwqe)</sub>

> **[u/topaz2078](https://www.reddit.com/user/topaz2078/)** `(AoC creator)` · Mar 16, 2026, 01:06 UTC
>
> I don't think that code is mine; I don't write Python and I don't know what "fizbin" is.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ruahzy/2017_day_15_in_review_dueling_generators/oao7ok8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oao7ok8)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 16, 2026, 01:17 UTC
> >
> > Ah right, sorry for misattributing. I don't remember but maybe I saved it from the paste link before I knew that you made that service, saw "topaz.github" and so I thought you wrote the code.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ruahzy/2017_day_15_in_review_dueling_generators/oao9js6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oao9js6)</sub>
