# \[2015 Day 25\] In Review (Let It Snow)

`Other`

And so we finally get back to weather machine that started all of this.  And its final weapon is instruction manual copy protection.  Which we don't have and can't get.  To be honest, 20 minutes on hold now seems tame.  Most of the time they offer callbacks now because it will probably be hours.

The copy protection in question is a LCG (Linear Congruential Generator) type PRNG on a grid with a particular order.  LCGs aren't great, but if you just had that scrap from the manual without the engineer giving the ordering and the constants, it would be very hard to reverse engineer even assuming you did know an LCG was involved.

So this is a problem in two parts, and the first bit is to find the number of the cell in the ordering.  We get a chart, and the top row is triangular numbers (the sum of natural numbers from 1 to n).  If you don't know them AoC is going to teach them to you, because they come up again and again.  It's only natural here, because the ordering is counting up counting up diagonals, making a big triangle.

And so this provides an approach for getting the index from the (row, column) coordinate we're given... if we can get the next triangular number after it, we can subtract down the diagonal (via number of rows) to the value we want.  To get the triangular number, I took the fact that summing row+col will produce an table of diagonals like the triangle.  How are they related?  I didn't really think about it.  We have a table, I picked a nice value like 19, the sum of row+col was 7, and reading up the diagonal I saw the target was 21, and said 7 * (6/2), I want `n(n-1)/2` for my triangular.  And in doing this was I avoiding a potential error (normally triangular numbers are `n(n+1)/2`, but we want the one before that... I didn't have to worry about that, or if adding the two numbers meant I had to go back 2).  Then I looked at 21-19 = 2, so I need to turn row 3 into 2, so subtract 1... a fencepost avoided!  I could have thought in the abstract and possibly screwed up either part by Murphy's Law... but by using the specific value I avoided having to fret.  I'd have wanted to test a couple cases after anyways, why not start there when we have a nice table given to us.  All part of laziness being a programmer virtue.

The second part of the calculation is doing the LCG... we're given the initial seed (clearly not prime), the multiplier (prime), and the modulus (prime).  There's no offset, so it's doing power-mod with these values.  Something which even `dc` (which lacks so much) has an operator for... making dc actually a great choice for this one.  But you can also roll a simple and efficient powmod if needed using divide-and-conquer with recursion.  Although, doing 10s of millions of multiplications and divisions isn't going to be overly painful for people that just want to do O(n) iteration.  And I suppose if you're doing that, you could also just walk the path, running the LCG, instead of calculating the index.  The scrap given in the input would be useful for testing that.

And so we come to the end of the first year.  And it's very good for a first year.  It's got some, to be expected, rough spots... but it clearly has a goal of making most puzzles being accessible, and they largely are (and there have to be some puzzles with a bit more teeth in any year).  Many have angles of attack that can eventually lead to an inefficient solution for beginners.  And brute forcing is often an option that makes things take only slightly longer... making better solutions optional.  

I probably used recursion more on problems in this year than any other, but it wasn't really a requirement, just a powerful tool.  And a good number of problems in this year are good opportunities for someone to learn it.

We can also see that later years cover the same things as in this year, but in more refined and complex ways.  That's to be expected... this year doesn't have the benefit of public feedback that later years have.  

Often when people ask for a place to start, I suggest 2020, thinking that 2015 was overly rough.  But looking back now, I don't think it really is that bad and is an okay place to start.  It does have some gems in it... Look-and-Say, Some Assembly Required, Medicine for Rudolph, and this last one easily stand out and stand up to puzzles from other years for me.  It's also filled with things from recreational mathematics and computer science which is always good.  Overall, a very good first outing.

⇧ **5** ⇩ (78% upvoted) · 💬 **5** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1qmbke9/2015_day_25_in_review_let_it_snow/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1qmbke9>

---

**💬 Comments** (20 archived; Reddit counted 5) · Sort by: **Top**

---

**[u/identity\_function](https://www.reddit.com/user/identity_function/)** · Jan 25, 2026, 09:26 UTC

> initial * base.modPow(exponent, modulo) % modulo

mod pow is your friend

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qmbke9/2015_day_25_in_review_let_it_snow/o1laa6n/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o1laa6n)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jan 25, 2026, 10:50 UTC
>
> Yeah, it's nice when you have it (like in dc).  But it's one of the things I really don't mind missing, because a divide-and-conquer is quick and easy to write and does the job well.  I did that for my Smalltalk solution where I didn't have it.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qmbke9/2015_day_25_in_review_let_it_snow/o1ljqm2/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o1ljqm2)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Jan 25, 2026, 09:41 UTC
>
> Not everyone programs in Python.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qmbke9/2015_day_25_in_review_let_it_snow/o1lbzn6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o1lbzn6)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 25, 2026, 19:40 UTC

Wow. When I first solved this in 2017 using bash, I just did brute force (18 million iterations over 2 minutes); doing modular multiplication by divide-and-conquer is SOOO much faster - my initial m4 solution in 2021 took under 15ms. It's fun realizing what techniques I've learned over the years.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qmbke9/2015_day_25_in_review_let_it_snow/o1odyap/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o1odyap)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jan 26, 2026, 04:15 UTC

Wikipedia has an implementation of modular exponentiation that seems straightforward to redo in your own favourite language if it doesn't have the modpow() function. For example, my attempt in C:

    #include <stdint.h>  // uint64_t, UINT64_C
    // Modular exponentiation: calculate remainder r = b^e mod m
    // Ref.: https://en.wikipedia.org/wiki/Modular_exponentiation
    uint32_t modpow(uint64_t base, uint64_t exponent, const uint64_t modulus)
    {
        if (modulus == 1)
            return 0;  // shortcut
        if (modulus == 0 || modulus > (UINT64_C(1) << 32))
            return -1;  // error (but also maximum unsigned value)
        uint64_t r = 1;
        base %= modulus;  // now: base <= modulus-1
        for (; exponent; exponent >>= 1) {
            if (exponent & 1)  // current LSB set?
                r = (r * base) % modulus;  // parentheses for clarity
            base = (base * base) % modulus;  // overflow if base >= 1<<32
        }
        return r;  // 0 <= r < 1<<32 because modulus <= 1<<32
    }

(doesn't allow for negative exponent which should be possible when base and modulus are relatively prime)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qmbke9/2015_day_25_in_review_let_it_snow/o1rcwjv/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o1rcwjv)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jan 26, 2026, 09:27 UTC
>
> Yeah, that's the iterative version of divide-and-conquer.  When I implement it I call recursion for half, do `half * half % modulus` and then if the exponent was odd, multiply the base in (breaking it into three for those: `half + half + 1`).  Which is exactly like calculating the binary representation of the exponent.   And this turns that around and used the binary representation directly.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qmbke9/2015_day_25_in_review_let_it_snow/o1sgqlk/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o1sgqlk)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jan 27, 2026, 13:48 UTC

When doing a lot of modulus operations, either a couple of millions if you iterate over the triangular map, or log2(millions) with modular exponentiation, the fact that the modulus is fixed is actually quite important:

When the compiler can see that, it can replace all the divmod (DIV, take remainder) operations with reciprocal multiplications which can be up to an order of magnitude faster. For a library function, it actually makes sense to check the modulus and calculate the reciprocal up front, then use that for every step of the calculation!

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qmbke9/2015_day_25_in_review_let_it_snow/o20jp7k/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o20jp7k)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jan 26, 2026, 22:14 UTC

I wrote the iterative version first, discovered that it took \~100 ms (in Rust!) and took another look at the pseudo-random generator: One multiplication and a modulus? Since I know that taking a single modulus at the end will give the same result as doing the mod after every turn, I decided to re-discover modular exponentiation.

It took me a couple of tries to get the logic correct, but it still took less time than I spent writing the parser for the input text. While doing all this I found that if I extracted the parsing and only timed the actual calculation, it took consistently less than 100 ns. With parsing included I still had to run 1000 iterations to get repeatable timings, it currently takes 267 ns on my Acer laptop, of which the parsing has to be a very significant part...

Yes, it was! I replaced line.split\_whitespace() and word.parse::&lt;usize> with a function which simply scans the input bytes, collects all the strings of digits it finds as numbers and then return the first two.

This dropped the runtime to 110-111 ns, extremely repeatable. :-)

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qmbke9/2015_day_25_in_review_let_it_snow/o1wli7n/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o1wli7n)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Jan 27, 2026, 03:26 UTC
>
> I got it down to 417 ns by using a custom scanf() and printf() to parse and print numbers. Which is a value I saw once, more often it's 500 or 458 ns. This is on a 4.4 GHz Apple M4 CPU, internal timer in the program, does not include reading from disk/pipe, does include parsing the row/col numbers. Is your x86-64 CPU THAT much faster with multiplying and modulo?!
>
> My program in C: https://github.com/ednl/adventofcode/blob/main/2015/25.c I don't have Rust installed and know nothing about it, so it would be super if you could try compiling mine. You also need https://github.com/ednl/adventofcode/blob/main/startstoptimer.h and https://github.com/ednl/adventofcode/blob/main/startstoptimer.c which should be in one directory up from the main source, or change the include and compile commands accordingly. Compile, run, timing instructions are in the file. Requires a C compiler with standard libraries and, how I wrote it, a Bash shell for the timing command.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qmbke9/2015_day_25_in_review_let_it_snow/o1y96he/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o1y96he)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jan 27, 2026, 14:10 UTC
> >
> > [u/ednl](https://www.reddit.com/user/ednl/) IMHO you cheated a bit in one location, when you defined constants for where both of the numbers are located. I agree that the first will be fixed for all inputs, but it is not known that they are both 4-digit numbers. I actually scan the input line from the start in order to find all input numbers, could save \~10 ns by jumping directly to the first, but not really serious.
> >
> >  Your binary to ascii conversion is NOT optimal, but more importantly, I always stop the timer before printing out the result, i.e as soon as I have calculated the answer(s).. Please try this and see how much of a difference it makes!
> >
> > For the main/actual algorithm, your code is effectively identical to mine, including the fact that the modulus is a constant, so assuming gcc or clang based compilers, they should also generate very comparable code.
> >
> > My oldish (2023) Acer TravelMate has a base 2.688 GHz frequency (13th Gen Intel(R) Core(TM) i7-1365U, announced Jan 13 2023), can boost up to 5.2 (or 3.9) GHz for a short while, so on average it should be a bit slower than yours. I could try to run your code in WSL2, it is obviously not compatible with windows!
> >
> > Anyway, since you are on a perf-compatible platform, please use that to check exactly where your time is going. I can only do that on Windows if I fork out for Intel vTune. :-(
> >
> > I used to have a free personal copy of vTune since the FDIV work I did, as well as when I helped them optimize their software BluRay (h264) decoder, but not any longer.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qmbke9/2015_day_25_in_review_let_it_snow/o20o1pm/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o20o1pm)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jan 27, 2026, 14:22 UTC
> > >
> > > Yeah dude, it's not cheating, it's solving MY input. Please tell me what an optimal number to ascii conversion is. This one is a lot faster than printf.
> > >
> > > Anyway the main difference is that ARM does not have a modulo instruction. I edited that in but maybe you were still typing so you didn't see it.
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qmbke9/2015_day_25_in_review_let_it_snow/o20qcbv/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o20qcbv)</sub>
> > >
> > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jan 27, 2026, 14:48 UTC
> > > >
> > > > That's the key here, please show the asm code you generate!
> > > >
> > > > As long as the compiler can see that the modulus is a constant, there should be zero calls to a DIV replacement, all modern compilers can do this with reciprocal muls. (This approach was invented in the 1970'ies (or 80'ies?) by a couple of DEC engineers, I re-invented it independently a few years later.)
> > > >
> > > > I did invent the optimal way to convert (large) binary numbers to ascii back in the early 1990'ies, taking 30-50 clock cycles for a 10-digit number which used to take 40 clock cycles per digit, so 400+ cycles!
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qmbke9/2015_day_25_in_review_let_it_snow/o20vn9x/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o20vn9x)</sub>
> > >
> > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jan 27, 2026, 15:23 UTC
> > > >
> > > > [u/ednl](https://www.reddit.com/user/ednl/) Re. not cheating:
> > > >
> > > > I borrowed your trick by skipping ahead past the initial fixed text (80 bytes), then after finding the end of the row number, I again skipped past the "column" text. This dropped the runtime to a very consistent 53ns: This means taking 53000 ns to run 1000 iterations of the part1 code.
> > > >
> > > > I am still not timing the binary to ascii conversion of the result or the console output!
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qmbke9/2015_day_25_in_review_let_it_snow/o213025/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o213025)</sub>
> > > >
> > > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jan 27, 2026, 16:11 UTC
> > > > >
> > > > > Ah, look: THAT'S the main difference: you repeat your algorithm inside the program. I start & stop the program each time (but the timer is internal). When I time like you and also don't output the result,  so with a for-loop 1 million times around parsing + exponentiation, I get 64 ns.
> > > > >
> > > > > This is all very silly.
> > > > >
> > > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qmbke9/2015_day_25_in_review_let_it_snow/o21dpkm/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o21dpkm)</sub>
> > > > >
> > > > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jan 27, 2026, 18:10 UTC
> > > > > >
> > > > > > Very silly indeed. :-)
> > > > > >
> > > > > > I actually run 1000 timing loops, each them run 1000  iterations of the core algorithm.
> > > > > >
> > > > > > From your 64 vs my 53 ns, the only thing we can conclude is that Apple-m4 and 2023 Intel are more or less equal running these particular instructions, i.e integer multiplication and well-predicted branch patterns.
> > > > > >
> > > > > > I used #\[inline(never)\] on the main processing function, this avoids inlining and was enough to avoid compiling away the 1000 iteration timing loop.
> > > > > >
> > > > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qmbke9/2015_day_25_in_review_let_it_snow/o225bws/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o225bws)</sub>
> > > > > >
> > > > > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jan 28, 2026, 11:20 UTC
> > > > > > >
> > > > > > > Evidently, getting the CPU to keep running at the highest frequency takes some effort. I changed it again to precisely what you do: an internal loop of 1000x the whole program (parse with jumps + algo) and repeat that many times from the shell for a minimal reading.
> > > > > > >
> > > > > > > WITH result output it's 350 ns per loop, same but the result variable is volatile: 326 ns. Without timing the result output: 55 ns, same but result variable is volatile: 37 ns (output does occur after the timing loop and is still good).
> > > > > > >
> > > > > > > I have no idea why marking that one variable volatile has such a big impact. It probably means it's kept in a register for the whole program, but I would have expected that from an optimising compiler even without the volatile qualifier. Same difference on a Raspberry Pi 5 with gcc: 487 ns (with output, volatile), 505 ns (with output, normal), 216 ns (no output, volatile), 240 ns (no output, normal). Compiler optimisations for both clang and gcc: `-O3 -march=native -mtune=native`.
> > > > > > >
> > > > > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qmbke9/2015_day_25_in_review_let_it_snow/o2721rd/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o2721rd)</sub>
> > > > > > >
> > > > > > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jan 29, 2026, 10:24 UTC
> > > > > > > >
> > > > > > > > I could not get Godbolt to compile and output asm with apple-m4 as the target cpu, can you please try that and  show the modexp code generated?
> > > > > > > >
> > > > > > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qmbke9/2015_day_25_in_review_let_it_snow/o2dy6mu/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o2dy6mu)</sub>
> > > > > > > >
> > > > > > > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jan 29, 2026, 11:41 UTC
> > > > > > > > >
> > > > > > > > > On Godbolt, I use clang 17 (which is the version of Apple clang on my machine) for aarch64 (which is the closest match to an M-series CPU)
> > > > > > > > >
> > > > > > > > > Normal: https://godbolt.org/z/b4zcaG6aq
> > > > > > > > >
> > > > > > > > > Volatile: https://godbolt.org/z/e8Gv1Mz3r
> > > > > > > > >
> > > > > > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qmbke9/2015_day_25_in_review_let_it_snow/o2e7egj/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o2e7egj)</sub>
> > > > > > > > >
> > > > > > > > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jan 29, 2026, 16:18 UTC
> > > > > > > > > >
> > > > > > > > > > Thanks you! This is very interesting, arm actually uses udiv instead of a reciprocal mul, this must mean that they have optimized udiv quite a bit and/or that the NxN->2N mul operation is significantly slower, maybe because you have to do both a mul and a mulh to gain access to the top half of the result?
> > > > > > > > > >
> > > > > > > > > > The problem with this idea is that the numbers used here, all below u32 in size, means that you can do everything with a 64x64->64 MUL followed by a shift right. :-;
> > > > > > > > > >
> > > > > > > > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qmbke9/2015_day_25_in_review_let_it_snow/o2fmzvg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o2fmzvg)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jan 27, 2026, 14:36 UTC
> >
> > I've checked the asm code generated on a modern x64 cpu, using Godbolt:
> >
> >     #[inline(never)]
> >     pub fn process(n:usize, ex:usize) -> usize
> >     {
> >         let mut ex = ex;
> >         let mut mult = 252533;
> >         let mut res = 20151125;
> >         while ex != 0 {
> >             if ex & 1 != 0 {
> >                 res = res * mult % 33554393;
> >             }
> >             mult = (mult * mult) % 33554393;
> >             ex >>= 1;
> >         }
> >         n * res % 33554393
> >     }
> >     
> >     This generated the following code, with the core located btween .LBB0_4 and .LBB0_5:
> >     
> >     example::process::h0babd02bd3f9c81a:
> >             movabs  r8, 21440501661725
> >             mov     eax, 20151125
> >             test    rsi, rsi
> >             je      .LBB0_5
> >             mov     ecx, 252533
> >             movabs  r9, -9223361316603944945
> >             jmp     .LBB0_2
> >     .LBB0_4:
> >             imul    rcx, rcx
> >             mov     rdx, rcx
> >             mulx    rdx, rdx, r9
> >             shr     rdx, 24
> >             imul    rdx, rdx, 33554393
> >             sub     rcx, rdx
> >             mov     rdx, rsi
> >             shr     rdx
> >             cmp     rsi, 2
> >             mov     rsi, rdx
> >             jb      .LBB0_5
> >     .LBB0_2:
> >             test    sil, 1
> >             je      .LBB0_4
> >             imul    rax, rcx
> >             mov     rdx, rax
> >             mulx    rdx, rdx, r8
> >             mov     r10, rax
> >             sub     r10, rdx
> >             shr     r10
> >             add     r10, rdx
> >             shr     r10, 24
> >             imul    rdx, r10, 33554393
> >             sub     rax, rdx
> >             jmp     .LBB0_4
> >     .LBB0_5:
> >             imul    rax, rdi
> >             mov     rdx, rax
> >             mulx    rcx, rcx, r8
> >             sub     rdx, rcx
> >             shr     rdx
> >             add     rdx, rcx
> >             shr     rdx, 24
> >             imul    rcx, rdx, 33554393
> >             sub     rax, rcx
> >             ret
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qmbke9/2015_day_25_in_review_let_it_snow/o20t8t5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o20t8t5)</sub>
