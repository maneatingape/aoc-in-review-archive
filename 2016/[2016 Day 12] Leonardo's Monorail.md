# \[2016 Day 12\] In Review (Leonardo's Monorail)

`Other`

And so we reach the top of the first building and discover a garden of tiger lilies (which in this part of town... the local University has lots of them, because they somewhat match the school colours).  At this point we discover that the EBHQ is multiple buildings connected by monorail.  But we need to get the monorail systems up and running to use it.  Fortunately, we have that new computer to run assembunny code on to get the password we need.

And so we get the first assembly problem of the year.  And so I did what I normally do... I made a hash table of op-codes to subroutines.  And the Perl version takes a little more time to brute force Part 2, but it's still only 45s.  But, of course, when given code, I want to look at it.  And a good first step in reverse engineering is to spot the main loop (biggest backwards jnz after a dec) and run it again, outputting the registers at that point.  Which quickly provided the key to what the bulk of the calculation was... Fibonacci numbers (explaining why it's Leonardo's Monorail).

It's not the exact answer, so we look at the code for the details.  And we see the usual pattern, there's a calculation at the top that determines the seed (the Fibonacci number to calculate), then the Fibonacci section, and finally it adds little sum of a multiple of two small primes.

And knowing that, what I did for the Smalltalk version to make it fast (not that it was overly slow... just over a minute for part 2), was to build the machine, but break at the Fibonacci section... calculate that natively and then restart the machine on the bit after to finish the sum.  Because the Fibonacci section is where all the time is taken, and so that reduces things to under a half second.  And it's the other sections that will be different for different inputs, it's like we're just replacing a fixed piece of code with a "fib" op-code.  I find that a more satisfying solution than transcoding the entire thing... it'd be very easy to just grab the 4 numbers you need from the input and just do the thing while ignoring the rest.

In fact, this machine was simple enough that I also built one in dc.  The input needed a small script to make it understandable.  And to make it fit the problem, I made it like machine code (what else would the numbers version of assembly be?).  Each line becomes a 3-byte long number in hexadecimal coding.  So, I made an array of macros, and a loop to run them.  It takes 10s for part 1, and about 6m to brute force part 2.  But doing a transcode version like with my Smalltalk solution... that runs faster than the Smalltalk solution.

As I've said before, I always like these.  And this puzzle occurred on a Monday after a weekend of several heavier problems.  So it's a good day for a problem where people could just do a simple VM and get their answer with a little waiting and not think more about things if they didn't want to.  It is the first of three assembunny problems in 2016, so it also serves to get people to have a working machine to start with for those later problems.

⇧ **2** ⇩ (63% upvoted) · 💬 **4** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1r2nd0a/2016_day_12_in_review_leonardos_monorail/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1r2nd0a>

---

**💬 Comments** (4 archived) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Feb 12, 2026, 08:52 UTC

> sum of a multiple of two small primes

Generally, just two small numbers between about 10 and 20, I think. One of them wasn't prime in my input.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r2nd0a/2016_day_12_in_review_leonardos_monorail/o4y9dlf/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o4y9dlf)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 12, 2026, 11:49 UTC

Neither of my constants after the Fibonnaci computation were prime. But I think everyone got the same two Fibonacci numbers. Rather than adding a peephole "fib" on the largest loop, I only added a peephole to condense each of the three jnz -2 loops into a += addition, but even that smaller optimization was enough to cut runtime from 2 minutes to 20ms. And that peephole got reused in later assembunny puzzles.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r2nd0a/2016_day_12_in_review_leonardos_monorail/o4ysfs6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o4ysfs6)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Feb 12, 2026, 15:01 UTC
>
> Addition?  We're talking bunnies.  For the later problem I followed the Easter Egg comment and fixed assembunny by giving it multiplication.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r2nd0a/2016_day_12_in_review_leonardos_monorail/o4zo85v/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o4zo85v)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Feb 13, 2026, 08:27 UTC

I hadn't bothered to reverse-engineer the input because my implementation ran in milliseconds anyway (maybe tens of ms? I don't think I really measured it). But now I replaced the Fibonacci part with a native function, left the rest the same, and the calculation+output for parts 1+2 run in a few microseconds (2 on an Apple M4, 3 on an M1, 7.5 on a Raspberry Pi 5).

Turns out the iterative version was *slightly* faster for these small numbers. But now we're in territory where printing two integers takes significant time compared to the calculation...

    // n'th Fibonacci number from iteration
    static int fib(int n)
    {
        int a = 0, b = 1;
        for (; n > 1; n -= 2) {
            a += b;
            b += a;
        }
        return n ? b : a;
    }

    // n'th Fibonacci number from golden ratio approximation
    static int fib(const int n)
    {
        return (int)round(pow(PHI, n) / SQRT5);
    }

From a puzzle review standpoint, I thought it was remarkable that this time the description "can hold any integer" was NOT a warning to use 64-bit numbers. Or maybe it was for misdirection.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r2nd0a/2016_day_12_in_review_leonardos_monorail/o54r4si/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o54r4si)</sub>
