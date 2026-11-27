# \[2020 Day 13\] In Review (Shuttle Search)

`Other`

Having landed in a nearby port, we find there's no ships that head to our destination from there.  And so we need to catch a shuttle bus to the airport to continue.

The buses conveniently all have ID numbers representing their frequency in minutes (all prime), and have been perfectly on time since time 0 in the past when they departed at once.  And so we have a problem involving basic modular arithmetic.

First task is to just find the next bus after a given timestamp.  And the trick is basically to get the adjustment correct.  Normally when you think that you want the amount of time of a cycle past a point you just take that mod, but that gets you the wrong half:

         |<---time % cycle--->|<-target-->|
         |--------------------|-----------|
    cycle start             time        cycle end

That's how I visualized it.

Part 2 gets rid of the starting time, and brings the `x`s in the input.  And so we get into Chinese Remainder Theorem.  Which I basically just use to assert a solution exists (everything's prime) and then proceed to sieve the answer.

But before then, we do need to think about and work out the system of modular equations.  And the example is convenient for just spot checking that you've got it right.  For my Smalltalk solution I built the table with (`\\` is mod in Smalltalk):

    table doWithIndex: [ :bus :idx |
        (bus notNil) ifTrue: [ equations add: bus -> ((bus - idx + 1) \\ bus) ].
    ].

Because Smalltalk has base-1 indexing, which is why it's so nice to have a good example to compare to, to make sure that shift is correct.  In Perl it was just:

    $table{ $buses[$i] } = ($buses[$i] - $i) % $buses[$i];

In Smalltalk, I'm also abusing Associations (built with the `->` operator), and I aliases `key` and `value` for them to `modulus` and `target`, just to make the sieve code clear (expressing it as a fold):

    part2 := equations fold: [:acc :curr |
                 [(acc target \\ curr modulus) ~= curr target] whileTrue: [
                     acc target: (acc target + acc modulus).
                 ].

                 acc modulus: (acc modulus * curr modulus).
             ].

As I've said before, sieves are going to be really fast anyways (so you don't need to know CRTs just intuitively understand cycles).  Because if the modulus is small, you hit your targets fast, and if it's very big you quickly run out of room to fit the answer.  My answer is 50-bits, which takes about 400 iterations.  If you had to do a lot of these, it could add up, but for one case, that's nothing.

⇧ **3** ⇩ (100% upvoted) · 💬 **5** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1u4jm0n/2020_day_13_in_review_shuttle_search/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1u4jm0n>

---

**💬 Comments** (5 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 13, 2026, 11:00 UTC

This day is a bit more involved than 2016 day 15, even though both can be solved in the same ways. In my m4 solution, the Chinese Remainder Theorem solution is faster for this day, while sieving was faster in 2016.

It looks like all of the inputs include at least two bases with numbers over 400. No matter whether you sieve the small numbers first or last, sieving requires several hundred divisions by a remainder larger than 32 bits (which I have to emulate in m4 with my own bigint library), taking 180ms for my code. But CRT allows you to separate the bus numbers into two coprime groups both less than 32 bits, solve those groups using only 32-bit math, and then combine the two using only multiplication and addition as your only 64-bit math, solving in under 50ms.

I checked whether this was true in Rust too. it turns out CRT was faster than sieving, but sieving was simpler and beat the 1us cutoff, so maneatingape decided not to use [my patch](https://github.com/maneatingape/advent-of-code-rust/pull/82).

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u4jm0n/2020_day_13_in_review_shuttle_search/ore9jv8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ore9jv8)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 13, 2026, 19:10 UTC
>
> That's impressive!
>
> I solved this one yesterday since I have lost most of my original (Perl) 2020 solutions. I also got 400+ iterations while looking for successive mod zero times. My runtime was also sub-1 microsec:
>
>     // Fastest run Surface: 1.297 us
>     //                Acer: 0.818 us
>
> What I did consider was to use floating point math to directly get an approximate answer, then check it.
>
> I also wanted to look at manual reciprocal mul replacements for the modulo operations: None of the divisors are very large, my max was 509, and the final answer had 14 digits, so simply calculating something like
>
>    reciprocal = (((1<<32) as f64 \* (1<<32) as f64 + divisor as f64 - 1) / divisor as f64) as u64;
>
> would give a reciprocal that could be used like this
>
>   (lo\_, hi) = target.widening\_mul(reciprocal);
>
>   if hi\*divisor == target {found the current result)
>
> I.e this requires a single division operation in order to calculate the reciprocal, then each modulus check can be handled with two muls instead of a single div.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u4jm0n/2020_day_13_in_review_shuttle_search/orgrij6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_orgrij6)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 13, 2026, 19:02 UTC

[The other day](https://www.reddit.com/r/adventofcode/comments/1u1v4x2/2020_day_10_in_review_adapter_array/oqt69ki/) I said that was maybe my shortest runtime, but I had only done today in Python. [My new C version with sieve](https://github.com/ednl/adventofcode/blob/main/2020/13.c) runs in a stupid 183 ns on Apple M4, however on Raspberry Pi 5 it is slower than day 10: 1.30 µs. The puny CPU of the Pi is not so good at div/mod, I guess.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u4jm0n/2020_day_13_in_review_shuttle_search/orgpwko/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_orgpwko)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 13, 2026, 20:35 UTC
>
> I've checked the M4 instruction time/latency tables, it has a stupidly fast divisor! It is in fact faster than a pair of unsigned MULs so even when you have a constant divisor, Clang does not generate the classic reciprocal mul + back-multiplication+subtract since the naive DIV (and keep the remainder) is faster!
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u4jm0n/2020_day_13_in_review_shuttle_search/orh7xdj/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_orh7xdj)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 14, 2026, 06:02 UTC
> >
> > Oh wow. Good info.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u4jm0n/2020_day_13_in_review_shuttle_search/orjuowy/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_orjuowy)</sub>
