# \[2017 Day 23\] In Review (Coprocessor Conflagration)

`Other`

Today we run into a process using up all the CPU with a program in a variant of Duet from day 18 (which doesn't have a `hcf` opcode, as far as we know).

And naturally, I took that to mean copying the part 1 from day 18 and making the changes as "some of the instructions are different".  Although, it did seem strange that two of them didn't seem to be different at all... and it's only now, years later, that I realize that these are the only instructions in input code for day 23.  So maybe we were supposed to take that as these being all this variant supports?  Because then things might make a bit more sense.

As the input code calculates the number of composite integers in a range.  For part 1 that's just one value, so instead it asks for the number of multiplies.  And oddly enough, the answer is (n-2)<sup>2</sup> , where n is the number we're checking (which is set in the first instruction).

This is because the method used is:

    - flag = 1
    - for d = 2 to num - 1
        - for e = 2 to num - 1
            - if (d * e == b) then flag = 0
        - next e
    - next d
    - h++ if (flag == 0)

In my input, for part 2, this is done for 1001 values (skipping by 17s), starting above 100,000.  So if you want to brute force this with the VM, you need to ask yourself: How fast can I do 100 trillion instructions?

My solution, seeing that I was assuming that this still had the old Duet opcodes, was to re-write the input.  That mean that running my Perl part 2 had to be on `input-optimized`, and never `input`... and so, as part of this code review, I have added the ability to add a skip directive in my answer key for my test harness so that it automatically does that.

Still, I thought it would be nice to have the script do the job with the actual input, and so I hacked this to modify the input:

    # Replace unoptimized prime test with a better one:
    splice( @input, firstidx {$_ eq 'set f 1'} @input );
    push( @input, split( /\n/, <<END
    set f 1
    set d 2
    set g b
    mod g d
    jnz g 3
    set f 0
    jnz 1 7
    add d 1
    set g d
    mul g g
    sub g b
    jgz g 2
    jnz 1 -10
    jnz f 2
    add h 1
    set g b
    sub g c
    jnz g 2
    jnz 1 3
    add b 17
    jnz 1 -20
    END
    ));

There's the better version I wrote.  It used the `mod` opcode from the original Duet, so it needs only one loop, and it only runs it until `d * d - b > 0`... it also breaks once it hits a factor.  It takes less than 400,000 instructions, which is quick for a VM even in an interpreted language.

As usual, I love these assembly problems.

⇧ **2** ⇩ (75% upvoted) · 💬 **13** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1s1a3qe/2017_day_23_in_review_coprocessor_conflagration/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1s1a3qe>

---

**💬 Comments** (13 archived) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Mar 23, 2026, 11:17 UTC

When I get round to re-doing this one I'm tempted to have a go at using the [Miller–Rabin primality test](https://en.wikipedia.org/wiki/Miller%E2%80%93Rabin_primality_test). With only 3 bases needed to cover the whole 32-bit range it looks like it should perform well on numbers that are primes, as you'd expect, but it's not clear to me whether it's a win in practice on numbers that are 'trivially' composite (i.e. numbers where you'll find a factor within half a dozen or so naive checks).

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1s1a3qe/2017_day_23_in_review_coprocessor_conflagration/obzxx32/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_obzxx32)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 23, 2026, 12:00 UTC
>
> From the wiki: "if n < 1,373,653, it is enough to test a = 2 and 3", so 2 bases instead of 3 is enough for this problem's range. You already have to do the trivial check for odd before Miller-Rabin makes sense, so the question is whether 500 rounds of modmul on 2 bases beats 500 rounds of sqrt(n) sieving. But it's an intriguing enough question that I  might try it, if only to get the answer where the only divisions needed are by shifting right (by powers of 2) rather than hardware division.
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1s1a3qe/2017_day_23_in_review_coprocessor_conflagration/oc043k8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oc043k8)</sub>
>
> > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 23, 2026, 19:08 UTC
> >
> > I slightly misunderstood the algorithm on my first read of the wiki - each iteration of modmul is indeed doing division by the odd number being tested (and not by the base a, which would have been easier) - although it IS possible to use Montgomery multiplication to do those divisions by powers of 2 instead of by an odd number, at the cost of even more complex bookkeeping.  For numbers in the 100,000 range, these are 17 bit numbers where n-1 will have one or more factors of 2.  So you start by computing n-1=2<sup>s</sup>d, then for each choice of a, compute x=a\^d mod n (the fastest way to do this is exponentiation by squaring - 16 divisions by n if d has 16 bits), followed by up to s iterations of y=x\^2 mod n (up to one more division per iteration); that works out to at most 17 divisions per base tested (possibly fewer, since you can short-circuit the y=x\^2 steps in some cases where it is obvious you have a composite, or where no further squaring will change the probable prime result).  If we assume the best possible case, where all composites can short-circuit with just 16 divisions, and around 80 of the 500 odd numbers are prime, that's 420\*16 + 80\*34 \~= 9.5k divisions.  
> >   
> > Meanwhile, in tracing my code, despite my sieve just visiting two odd numbers out of every set of 6 (after filtering out numbers divisible by 2 or 3) still racked up 13.5k divisions with a denominator 5 or larger (326 divisions to prove 105751 is prime, but many of the other odd numbers sieve out early).  So it's already looking like Miller-Rabin might win on performing fewer overall divisions; the question remains whether the conditionals to write the more complex testing will matter on which approach takes less wall clock time.  
> >   
> > For more of a worked example, my first odd number was 105717, where n-1 factors into s=2 d=26429. In python notation, starting with a=2: x=pow(2,26429,105717)=52835 (26429 is 15 bits so this involves 15 divisions); y1=pow(52835,2,105717)=79840, y2=pow(79840,2,105717)=7651, and I have finally proven it composite without needing to test a=3 (total of 17 divisions performed). Next up is 105751, which factors into s=1 d=52875.  x=pow(2,52875,105751)=1 (exponent of 16 bits requires 16 divisions, but the result is enough to short-circuit computation of y=x\^2 mod n and assume prime, although we need more bases to confirm); then x=pow(3,52875,105751)=105750=n-1 (again enough to short-circuit y=x\^2; and we have now covered the required minimum bases, so 105751 is prime) - taking 32 divisions.  But I have not yet finished my code to run the entire range.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1s1a3qe/2017_day_23_in_review_coprocessor_conflagration/oc2iufb/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oc2iufb)</sub>
> >
> > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 23, 2026, 20:54 UTC
> > >
> > > Verdict: implementing it in Rust was a bust. [https://github.com/maneatingape/advent-of-code-rust/pull/61](https://github.com/maneatingape/advent-of-code-rust/pull/61) My input file dropped from 13440 to 10894 divisions overall, but the overhead of computing modular multiplication (which has a conditional on every bit of the iteration) cause more missed branch predictions than sticking with a straight sieve.  Furthermore, it requires 64-bit math (multiplying two 17-bit numbers before computing the modulus); whereas sieving gets by with 32-bit math.  Performance dropped from 30us to 84us on my machine.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1s1a3qe/2017_day_23_in_review_coprocessor_conflagration/oc35lax/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oc35lax)</sub>
> > >
> > > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Mar 23, 2026, 21:29 UTC
> > > >
> > > > That's a shame, but good work though, always useful to have a proper real-world test!
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1s1a3qe/2017_day_23_in_review_coprocessor_conflagration/oc3csob/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oc3csob)</sub>
> >
> > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Mar 23, 2026, 20:26 UTC
> > >
> > > I threw together some [terrible C++ code](https://topaz.github.io/paste/#XQAAAQBuJAAAAAAAAAARmknGRw8TogB3Oxzri2QTFyHNmsUnNAs5ppPJGQ05wmSr6mC9KmsZaJ0FdQiW3a45zutDfa9Dkx6tJkIXu64ZUEWUlvldVbmB8+X0l+N0nAfqNOJcgbGVM5mPFLnSRSoKuU8i2qVMt0TykHR7ETBmhNjNJa/BuSdqEkz6rnv/HewzxQvMXwBrpA8V4nGsqGO+0L98Z0dZnHBMHy4R7/rJvC0ni1v/waoTubU2hnma57Mx541ws4gaJZVDyyi4uNKgJKjq1QQFagkm61SmsUnFOkgO4jiIw/fSyhCFl/t29g63+m+SiEVUxOX/vKvUaE845QSocuaT/2SJt5w+deYAHRPJIdkS2Duto0cTWF8tYHSZlLQKd3faBXY2f20B2PWsQ+gVB0zG87uIYzYfXwXZmcFTrxympuZ5MqKBsN9IFPJoDs3tuWdSSBYg6bVLQ1k1yloYgrj1W2ZLZwYX/me3W1FqEb1tZiUmaD6bdJ1mHSmtgDFoaTqk+NoFESQw7k57iFYe5VXDfnxUNCvS6PsXDQnNNldt1Xd1lEcZtjEztGxOtkefv/uP/FA9T+xlKqD3nkQFWv4b4tuVEOr6MIQubUIXWexy/Y8PyqP99gjuC+BBU3TSdYsCcFYTecHIG4XTGJ4SHQNca40IbhpKNkRGumK6OE7k1AtbANLxWl36wH4XH89Yuhcb258iC9qeB7HLLEyEF/j/IjibrVDPnQ0jVOSZy/ALUYw6ie3sEpAN3jRWMdPCO6JSNScmLeLDGmlJiKFcuVdHD1/9M3s0A75bYIKxETVlSsS3zyum3STDIJlEA6CJY4WwhtumXHCVsBCLxebJ21LwoXg04LYF5TtJgOl8cXXt/JHSDjWc9tx44rsuXp6oUPF1pRmIjqxNCEnfoC2vklhNOdtgLzK6LzUZaMHskij+uVLswBxEMR2GPEjeuZV7ehaX4Abbh/kbqZBR2SHLYlOTh2AjPfyFN5zj4P5oOGeNqQzVPQDbltiD+X646I0zMRnKebzMy2Znh3Hd01cNnlCeg+wVKj4xul6WfyOKGY0DA8MVtJQPozZAGbnyifeVdaXw68LQCIivQGpEKTvKzbH4ySGoUTh4bd5fCrjWyzgi9rvg8jQYENjGcP+g16Wxqcv57lKIeCZfibI66pCjiht4WfM4xQsrzGXhnJRKTqj1D+4Ly/SUQV4yL3rQ4d5xZ9/t9aOVbzqlHy3iALYips18pGkeK8ypcOZegfz487xFTUIW69j9+01FipYVXWNXCiKnlaGJi5vaTKx6swgXlrVTDBvUTc4gM10U8auWmrbpzBJeIkyTeFM5Hw+4Ia/8fOsB9yIVBnFyesaesghMCjmD9tFhBBN9psPmuU9PnWptn9v2YXKE28Lk2DJhvV3WjmQSwttbdGCM9XnjUYQ+KcKm6OZOrL1H4yN2WBZqaFSQWQNiajtDs835uEspvrz88w2F/L3C26gsotTmqdK9vCCqX82rPfOEEsbB6wvclj52bRVrVr6PZaCXlk1jv/9R72nSAx+Sit7XioBtZCSx0zUi+HtQ3j9JdoYSn/we1lZ+LbGYZEDbkBaGUkLVw54zUf5KY4RdtaQJtoX6Eex3C6xIGd2OY4tTIHCAAI+eMj2Mdf+xymCM5RNpSKs2MVXbUVz7DDWXouRn1f+tVMm8) to see how effective extra layers of sieving and chunking is and the number of mods required for the primes remains stubbornly high. You get a huge win eliminating even numbers, a small win eliminating multiples of three and then basically fractional gains eliminating multiples of five and above. 80 divisions to prove 105751 is prime when performing the tests in chunks of 2\*3\*5 but the memory requirements for the offset table are going to grow very quickly.
> > >
> > > Let us know how you get on with it!
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1s1a3qe/2017_day_23_in_review_coprocessor_conflagration/oc2zlh7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oc2zlh7)</sub>
> > >
> > > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 23, 2026, 21:14 UTC
> > > >
> > > > It's going to always be faster to check a\*a>b than a > sqrt(b).  But for incrementing the counters, either operation works.
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1s1a3qe/2017_day_23_in_review_coprocessor_conflagration/oc39rx9/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oc39rx9)</sub>
> > > >
> > > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 24, 2026, 02:28 UTC
> > > > >
> > > > > It depends on how nifty your CPU math routines are and how many prime factors you check before taking the sqrt. With my Apple M4 CPU from 2024, the sqrt version is faster, at least up to 10 primes (I didn't test more) where the times are 11.7 µs vs. 13.9 µs.
> > > > >
> > > > >     const int magic = 65;
> > > > >     const int step = 17;
> > > > >     const int start = magic * 100 + 100000;
> > > > >     const int stop = start + 17000;
> > > > >     int composite = 0;
> > > > >     for (int n = start; n <= stop; n += step) {
> > > > >         for (int i = 0; i < P; ++i)
> > > > >             if (n % prime[i] == 0) {
> > > > >                 composite++;
> > > > >                 goto next;
> > > > >             }
> > > > >     #ifdef SQRT
> > > > >         const int r = floor(sqrt(n));
> > > > >         for (int d = prime[P - 1] + 2; d <= r; d += 2)
> > > > >     #else
> > > > >         for (int d = prime[P - 1] + 2; d * d <= n; d += 2)
> > > > >     #endif
> > > > >             if (n % d == 0) {
> > > > >                 composite++;
> > > > >                 break;
> > > > >             }
> > > > >     next:;
> > > > >     }
> > > > >     printf("%d\n", composite);  // 917
> > > > >
> > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1s1a3qe/2017_day_23_in_review_coprocessor_conflagration/oc4vur6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oc4vur6)</sub>
> > > > >
> > > > > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 24, 2026, 10:20 UTC
> > > > > >
> > > > > > Interesting - the difference is whether you compute the bound once or are computing d * d on each iteration. A single integer multiply should beat a floating point square root, but repeating a distinct multiply on each iteration of the hot loop compared to one sqrt hoisted up front is a different comparison. I wonder - can you get more speed by further hoisting the decision out of the outer loop? That is, compute the square root of stop (here, 351) and use that on all 1001 iterations (even though it overshoots sqrt(start) by 25 - that's still fewer wasted checks per prime that gets that far in the sieve since not all of those 25 values are candidates for division, and composites don't see the difference).
> > > > > >
> > > > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1s1a3qe/2017_day_23_in_review_coprocessor_conflagration/oc6fgqk/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oc6fgqk)</sub>
> > > > > >
> > > > > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 24, 2026, 10:41 UTC
> > > > > > >
> > > > > > > > one sqrt hoisted up front is a different comparison
> > > > > > >
> > > > > > > Ah right, I thought that was what you meant, because that was also in DCW's paste. Of course, I would never put a function in a loop bound unless it's unavoidable.
> > > > > > >
> > > > > > > For my numbers, using one sqrt(stop) is *slightly* slower: was 11.7 µs (this time I only got 11.8) vs. 12.1 µs.
> > > > > > >
> > > > > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1s1a3qe/2017_day_23_in_review_coprocessor_conflagration/oc6i018/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oc6i018)</sub>
> > > > > >
> > > > > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 24, 2026, 11:53 UTC
> > > > > > >
> > > > > > > I also tried this; no significant difference from `d * d <= n`
> > > > > > >
> > > > > > >     const int f0 = prime[P - 1] + 2;
> > > > > > >     int sq = f0 * f0;
> > > > > > >     int df = (f0 + 1) << 2;
> > > > > > >     for (int factor = f0; sq <= n; factor += 2, sq += df, df += 8)
> > > > > > >
> > > > > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1s1a3qe/2017_day_23_in_review_coprocessor_conflagration/oc6rwfu/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oc6rwfu)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Mar 23, 2026, 08:03 UTC

The assembly problems are the puzzle archetype where the definition of 'solution' goes into a little bit of a grey area for me. The way I take them is that the challenge of the puzzle is to read and understand exactly what the VM is doing, and once you've done that it's fair game however you want to get the answer - although I am impressed when people find peephole optimisations or other ways to rewrite the input so that you're still running a VM.

For this one I wrote a function to find composite numbers using the search criteria and the code only uses the input to pull out the constants. A bit closer to 'cheating' than I normally like for my own definitions, but I think it's still in the spirit of the puzzle.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1s1a3qe/2017_day_23_in_review_coprocessor_conflagration/obzcb9e/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_obzcb9e)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 23, 2026, 10:34 UTC

In 2017, I was new enough to AoC that I didn't start by trying to dissemble the code, but instead just tried to brute force a solution in C. Obviously failing - this one really does take too long if you don't optimize the program. I did have tracepoints in my code that printed register contents when h changed, and ran for enough minutes to see it increment several times with numbers that were multiples of 17. At which point I obviously read the input a bit closer to learn how much longer it would run and documented the shell one-liner I used to get the star. I think I still let the C program run to completion hours later, just because.

    $ for i in \`seq 105700 17 122700\`; do factor $i; done | grep ' [^ ]* ' | wc -l

In 2021 when solving this puzzle in m4, I was already used to the idea of needing a peephole optimization, so I special-cased a mul on register e to skip ahead with registers adjusted to the correct answer in O(log n) work rather than O(n<sup>2</sup>). Not quite as ambitious as your approach of actually writing that algorithm in the VM assembly language.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1s1a3qe/2017_day_23_in_review_coprocessor_conflagration/obzscv9/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_obzscv9)</sub>
