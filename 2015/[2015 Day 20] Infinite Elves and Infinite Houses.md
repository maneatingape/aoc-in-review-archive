# \[2015 Day 20\] In Review (Infinite Elves and Infinite Houses)

`Other`

Today we find out that sometimes regular Elves are delivering your presents, and some houses get ridiculous numbers of them.  Of course, Santa also sent them down an infinite street, so those ones aren't coming back.  The new batch of Elves has learned the lesson though.

This one is one where people with some number theory are going to look at that sample table and immediately notice that the sequence is sum of divisors (x10).  Something that you could also pick up from the rules (which I don't think I even read before noticing the pattern).   When you see that, you get options.  Like:

    use ntheory 'divisor_sum';

Which gets a solution really fast, because the backend is some C-code library implementing some really good way to calculate it.

Or you can look up a way to calculate the function... there's a bunch, like one that uses the prime factors, and Euler also had a recursive function for them.  There's also the potential to use lower bounds to jump ahead a bunch safely, as early houses can't possibly ever qualify.  So you can play around a lot, once you know what's up.

Or you could brute force the rules without noticing much... there's a clear and simple to see upper bound on houses (the house that gets enough presents just from the Elf that starts there).  Brute forcing is simple and will be  much faster for part 2, because the amount of work per Elf is constant and the early ones prune quickly, and the later ones even faster.

In fact, I did brute force for part 2.  I played around with trying to separate and subtract out the excess... it was buggy, and it was slowing things down anyways.  And I didn't feel like working further on it.  So I went for simple, knowing that it was probably going to be fast enough because the work/Elf was limited to a constant.  Sometimes you just need to know when to back out and take a different road so you can just have something that works.

I didn't do a lot of pure math in University.  And it was a long time ago.  But I'll still spot a sequence like this (or triangular numbers) when it occurs.  Otherwise I'll hit up the OEIS.  A good tool for people to know... if you didn't spot the pattern, typing it in at oeis.org would tell you what it was (even if you didn't ignore the zeros... 10*sigma(n) is listed as well, and will point you to looking up the original).  The main entry presents multiple ways to calculate it, various properties (like bounds), relationships to other sequences, and other information.  Making it a good resource even if you do spot what it is.  At the very least it can help give you things to search for more.

It's always good to have a puzzle that involves some math and can teach a bit.  Or remind you of things that you've forgotten.

⇧ **4** ⇩ (67% upvoted) · 💬 **5** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1qhshpe/2015_day_20_in_review_infinite_elves_and_infinite/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1qhshpe>

---

**💬 Comments** (7 archived; Reddit counted 5) · Sort by: **Top**

---

**[u/nnmrts](https://www.reddit.com/user/nnmrts/)** · Jan 20, 2026, 09:16 UTC

Yup, same for me, typed in the pattern in OEIS and started reading up on divisor sums and their upper bounds and all that. I have to admit that I had to use ChatGPT to understand how to get lower bound for the house number from all of that though, including writing the comments for these so I could later understand them. Here are my lower bounds for part 1 and 2:

    /**
     * Initial estimate for the lowest house number that could plausibly reach
     * the required number of presents.
     *
     * This is derived from the asymptotic upper bound
     *
     * σ(n) ≈ e^γ * n * log log n
     *
     * inverted to solve approximately for n, assuming
     *
     * presentsPerElf * σ(n) ≥ minimumNumberOfPresents.
     *
     * We intentionally use 1 / sqrt(3) as a stand-in for the Euler–Mascheroni
     * constant γ (`pseudoEulerGamma`), which slightly undershoots the estimate on
     * purpose. Any remaining gap is resolved by the subsequent linear scan.
     *
     * The result is a mathematically motivated starting point that avoids
     * beginning at house 1 while guaranteeing correctness.
     */
    let houseNumber = Math.max(
    	1,
    	Math.floor(
    		Math.exp(-pseudoEulerGamma) *
    		(
    			(minimumNumberOfPresents / presentsPerElf) /
    			Math.log(Math.log(minimumNumberOfPresents / presentsPerElf))
    		)
    	)
    );

    /**
     * Each elf delivers presents to at most `maximumHousesPerElf` houses.
     * This means a house `n` only receives contributions from divisors `d` such that
     * `n / d <= maximumHousesPerElf`. The total number of presents is therefore
     * bounded above by:
     *
     * presents(n) <= presentsPerElf * n * H_{maximumHousesPerElf}
     *
     * where H_k is the k-th harmonic number.
     *
     * By inverting this upper bound, we obtain a guaranteed lower starting point:
     *
     * n >= minimumNumberOfPresents / (presentsPerElf * H_{maximumHousesPerElf})
     *
     * This estimate intentionally undershoots the true solution and is refined by
     * the linear scan that follows, ensuring correctness while avoiding a naive
     * start at house 1.
     */
    let houseNumber = Math.floor(
    	minimumNumberOfPresents /
    	(presentsPerElf * getHarmonicNumber(maximumHousesPerElf))
    );

<sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qhshpe/2015_day_20_in_review_infinite_elves_and_infinite/o0mzoxs/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o0mzoxs)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 20, 2026, 22:02 UTC
>
> Even without floating point, these bounds are not too hard to convert to somewhat-sane integer approximations.  exp(-1/sqrt(3)) is about 0.561, and ln(ln(x)) is no greater than 2.87 for all x < 50 million (based on the megathread, all the input values I saw mentioned \[\*\] were in the range of 30-40 million - any outliers from a reasonably small input range could have caused massively more or less brute force work depending on which input you were randomly assigned).  So today, using those approximations, I coded up 'input/100\*561/287' using only integer math to get a better starting point than my previous hard-coded choice of 360360.
>
> \[\*\] the megathread was capped long before the current insistence on not revealing your inputs, so I don't feel bad scraping it
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qhshpe/2015_day_20_in_review_infinite_elves_and_infinite/o0qwam2/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o0qwam2)</sub>
>
> > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Mar 13, 2026, 17:53 UTC
> >
> > I *think* we can improve on that lower bound for Part 1. Looking at the original Robin's inequality from [wikipedia](https://en.wikipedia.org/wiki/Divisor_function#Growth_rate) and [wolfram](https://mathworld.wolfram.com/RobinsTheorem.html) it's:
> >
> >     sigma(n) < exp(0.57721...) * n * log(log(n))
> >
> > where n is the house number. It looks like the ChatGPT approximation above has accidentally swapped the present count inside the log log.
> >
> > From my very brief reading it looks like the inverse doesn't have a closed form, so I've ended up finding a lower limit with a binary search. It only takes \~21 steps for the range of puzzle inputs (30M-40M) so it's possibly worth it if it can save enough checks.
> >
> > Both of your approximations still work because difference in the log log result isn't huge, even with the wrong input, and they both produce underestimates so they're not incorrect in any meaningful way.
> >
> > I've thrown together [some terrible C++ code](https://topaz.github.io/paste/#XQAAAQDhDAAAAAAAAAAyG8sQqfelFtCouhWSjeolThIMmzZHdCkzqRWW79ud6orNeJ8Ka2/7+fZWddIcfPQzLHIP9f0LG0bAzcQHgREHP2fQ+zcxxUjczha2Sgdy2Dwkr7wkiYAkKtcgwBo5zP0M2WSN87BsKH901EhjunBz3AU8ypdqW7cs9vpX6HAmhPDIKpsHd+Ra1hgN2VmouZmkRgVMt4dzLB/p/uDdBH0FHpI8RTCNUW9XNStrMN6dJoLYHJB5vZkb8gwrNGum3CR5XYYPC+KneP7yA4cBQoi0Mzz1l+0l90a8wA3ErvR0VkqBfReuYj6dSUS7NLgJZAvL8EmBFogciFkYxi7LD0UzJb1k/Nh5ru8wkEo+gpWKtMHI9rYuXZ8OYYosaYoGnZCudZ/veYJKjp1o+CUMYWtJEmFxU4RUmBijiv9/PKc16c5DQNPb1rcUj5vhu2H6CbkqoQ5pRhNAREuiPP1Ap6Q0WEwRuV/mm8kFfTj6pEYAZkuR8FRbbSCbl3sYPWfmL8LHE4fkdHKBG43lBuxwMnZfv8PBTajTCeSvTGE5my3EXgw904HWqsunapokM/UKptIqtc7O8I+oTZlLqZ1Dpp4IiE/bmrLytTcFylL4vV+zavX+wMGkOAW2JSQi74y0DgWHf80JimdlNPqQADVIqEtV1y0igDH8OM5FwZcUJpKE2Vub92MpYaLWjFr3xlfXv1BBNPDgU59qeec/af58LmxEVlLspYxV7yBaYPTKfbVD3sjQi7az4CcOiSCxe+zMGmq8WO3nHgUa9u8T+4qeJmBJ+IwHWSmhiB2+OFLELvokTOmAN+GJpyEMKFoMb8CicFEMA8FYZ020iFw1kyZsxUIMcgJDQEGwNwO45qoF3PXX1nsEPEoRC82SODjHhL23rB1WFsi3QY72JAOQW32K1HnWgGurow3RosL26ly+Tu60YLF+Wtm35VBN7rtlkeCQHpKgGhAl1rm0hwH+J2QeFnmwavSB7A2Tr4C8krpxRGqz14+dK9MsKBrdrYPNySwHc8u4m1bNPhCRs4u8RBGaFXNiPxW8OaBm5H4skwYUWntuKohFttwfbFCH66MuqlbimNtSI98wIGfEzFIH1kUQtZJCv91zzGCghXj55tmBJ4EkXnXsZEGjBf9HWkwyIGMYawFc1jNEsfsREgaTrWYccIJnCrl5VTK7QKptbkRrIsrpQfXvjTu5lFV1bB3GR2UcWfqm41YTDC+4OGlpZRDdcX1eq/SoGbFbB230eOHeND1K35O0xmvK0RFo/dNB/o25kA==) to explore the full \~30M-40M puzzle input space and the WhippetApproximation result is noticeably closer both on average and in the worst case.
> >
> > My results suggest that we can get within \~65k on average and \~100k worst-case with WhippetApproximation compared to \~135k on average and \~175k worst-case with BlakeApproximation. But please do double check my results though, I might have mis-implemented your approximations!
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qhshpe/2015_day_20_in_review_infinite_elves_and_infinite/oa9ib0y/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oa9ib0y)</sub>

---

**[u/wjholden](https://www.reddit.com/user/wjholden/)** · Jan 20, 2026, 10:06 UTC

Checking OEIS for patterns is a great tip, I should try to remember to do this myself more often. The only time I remember successfully doing this myself was in 2017 day 3, which had a spiral that you could find on [OEIS](https://oeis.org/A054552).

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qhshpe/2015_day_20_in_review_infinite_elves_and_infinite/o0n4y3w/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o0n4y3w)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 20, 2026, 11:35 UTC

My optimizations came from finding the Wikipedia page on Highly Abundant numbers (the number theory term for a number whose sum of divisors exceeds that of all lower numbers) - which matches what we are finding (I don't remember how I originally found it, but know it stemmed from a Google search on "sum of divisors"). That page states that 360,360 is HA but the slightly larger 9! Is not - but given the size of the input, it made 360,360 a good hard-coded lower bound (m4 doesn't have Math.log and Math.exp to easily get tighter bounds). The other key insight from that page was that all HA numbers larger than 630 are divisible by 12. So instead of incrementing my search by 1, I incremented by 12 - but got a speedup MUCH larger than 12x. That's because I implemented sum of divisors by doing a prime factorization of each candidate - but it is a lot less effort to factorize a number that is 12 times smaller. That page also calls out OEIS A002093. My contemporaneous post when I discovered that trick: https://www.reddit.com/r/adventofcode/comments/me03ik/comment/gslj263/

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qhshpe/2015_day_20_in_review_infinite_elves_and_infinite/o0nf5sz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o0nf5sz)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 20, 2026, 13:00 UTC
>
> https://math.stackexchange.com/questions/466401/prove-that-if-f-n-is-highly-abundant-then-so-is-n/469199#469199 has a conjecture (but not proof) that all HA numbers > 3024 are divisible by 5. Thus, stepping by 60 instead of 12 for part 1 will likely work
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qhshpe/2015_day_20_in_review_infinite_elves_and_infinite/o0nr1zf/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o0nr1zf)</sub>
>
> > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 28, 2026, 13:26 UTC
> >
> > Analysis of a brute-force loop over every number up to a reasonable cutoff shows that between house numbers 540540 and 1201200 exclusive, all possible part1 and part2 solutions will be multiples of 2520.  In fact, if you are okay with the idea, you COULD just list the hard-coded set of numbers in between those two endpoints that solve part1 (26 such numbers) and part2 (44 such numbers) by pre-computing them via brute force; and then your actual solution would just be a binary search lookup into your table of hard-coded pre-computed possibilities.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qhshpe/2015_day_20_in_review_infinite_elves_and_infinite/o27ktqw/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o27ktqw)</sub>
