# \[2018 Day 1\] In Review (Chronal Calibration)

`Other`

In 2018 we go were any series of speculative fiction eventually goes... time travel.  History is being changed and we need to fix 50 anomalies for stars.  Every 5 days, we get sent back about 500 years, with a puzzle with an alliterative name involving "Chronal".  The ASCII art is just a collection of ASCII art of Christmas things, which will appear in puzzles.

Day 1 finds us calibrating our time travel device.  The input is a bunch of numbers one per line, with unary + or - on all of them.  And for part 1, we just want the sum.  Nice and simple starting puzzle.  And naturally, I used the command line:

    echo 0 `sed -e 'y/+-/ _/;s/$/+/' <input` p | dc

The +s and -s aren't really our friends... dc uses `_` for unary minus.  Of course, we don't need to use dc, that's just me being me.  It's much simpler to use bc with its infix notation where the +s and -s are your friends... although you need a 0 in front (because bc doesn't do unary plus, so if the first number is positive (like in my input), it won't like it).  So something like this is fine:

    echo 0 `cat input` | bc

Perl, of course, doesn't have a problem with unary plus (although it is a no-op, it is a syntactically useful one), so we can just eval the input:

    perl -00pe '$_=eval' <input

And although I did "do" dc to start, it really wasn't dc code... so I did that too:

    tr '+-' ' _' <input | dc -f- -e'[+z1<M]dsMxp'

Still needed to translate the pesky characters.  Of interest here that I avoided using `?` with dc... using `-f-` to read the input.  This is because dc isn't really standardized and `?` often was horrible.  This was the first year I did live, and so the first problem I did.  And it'd be a while before I'd start using `?` consistently in AoC solutions... having then chosen to stick to GNU dc 1.4.1, which had a great working `?`, that allowed parsing without needing to add sentinels and stuff.  Alas, GNU dc 1.5.2 has undone that... a lot of my AoC dc solutions will not work on that version.  But these early ones will. 

Part 2 is loop detection, where we continue the sum over multiple runs through the list until we hit same value twice (takes about 140 times for my input).  I took the time to golf down my dc for that solution a bit:

    tr '+-' ' _' <input | dc -f- -e'zsn[z1-:fz0<L]dsLx7d^[q]sq0[d;f3Rd1r:h+d;h1=qr1+ln%lMx]dsMx7d^-p'

I still left it with reading the input via `-f-` (and so it is compatible with v1.5.2).  But there were other things that I wasn't doing at the time.  I initially avoided the `R` operator because it wasn't standard (it was in the GNU code, commented out, for a long time... it's now uncommented, but you can't expect other `dc`s to do it).  I've changed this code to use it... without it, you don't have the ability to rotate more than the top two items on the stack.  This leads to a lot of having to use registers.  

I had also used `FFF` for the shift to keep the sum non-negative so I could use an array for loop detection... that value is only 1665 (because it's base-10, but with the hex digit).  Given that the last value in my input is -80k, that was probably not a good choice... I changed it to `7d^` (7<sup>7</sup> ), which is an order of magnitude larger.  I also fixed a bug I discovered when adding the example tests from the description... `+1 +1 -2` wasn't returning 0 (a match with the initial state).  My other solutions had that correct.

I also had done a Smalltalk solution (one of only a few I did in 2018).  Smalltalk also doesn't care for unary plus... so I did `line replaceAll: $+ with: $0` (leading 0s are fine).  Smalltalk also has base-1 indexing on arrays... so, the standard use of modular arithmetic to cycle around an array is a bit more complicated (I just extend Integer to have a mod with a residue on [1,n]).  Although, I could have just used a queue... take off the front, sum, re-insert on the end.

This is typically what I think of when I think of day one puzzles.  Just numbers to read in and simple operations to do.  Enough to make sure your systems are all working.  It doesn't need to be more than that.

⇧ **2** ⇩ (67% upvoted) · 💬 **5** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1s9cpdc/2018_day_1_in_review_chronal_calibration/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1s9cpdc>

---

**💬 Comments** (6 archived; Reddit counted 5) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 1, 2026, 07:10 UTC

I've been meaning to play around with Fibonacci hashing (https://probablydance.com/2018/06/16/fibonacci-hashing-the-optimization-that-the-world-forgot-or-a-better-alternative-to-integer-modulo/) for a while, so when I revisit this one later in the year I'll use that as my hash function for the 'seen' set and compare it versus the various std:set, std::unordered_set and std::hash options. In theory it's a decent option for small, densely packed integers and they come up very often in AoC.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1s9cpdc/2018_day_1_in_review_chronal_calibration/odnhczi/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_odnhczi)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 1, 2026, 12:28 UTC

There's also the shell-only solution to part 1 (no external program needed):

    echo $((`<input`))

and my golfed m4 for part 1 was really short:

    $ cat day01.golfm4
    eval(include(I))
    $ m4 -DI=input day01.golfm4

For part 2, there was a clever optimization pointed out in the megathread.  Instead of having to perform O(n\*r) additions and hash lookups (n being the number of lines in the input file, r being the number of repetitions until the first collision is found), it is possible to use the part 1 result "delta" to determine that 1 repetition of the file will sort all input lines into buckets of offset % delta.  Collisions are only possible for lines that sort into the same bucket, and the first collision of the overall file is then reduced to finding which bucket(s) have the smallest distance between two lines whose cumulative offset sort to that same bucket, and then which of those candidates occurred first in the file.  If the n lines are evenly distributed across all buckets, then the average bucket size k would be n/delta; finding the closest two items in a bucket of size k can be done with O(k log k) work, and since there are delta of these buckets, you can find the overall answer in O(delta \* n / delta log k) or O(n log k) effort.  Of course, that is the best case when the n lines distribute evenly across all buckets, whereas in practice some buckets will have more items than others.  Still, if log k is less than r, this gives an answer with less computation.  When I implemented it for my m4 solution, my runtime dropped from 1.1s to 50ms.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1s9cpdc/2018_day_1_in_review_chronal_calibration/odol75x/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_odol75x)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Apr 1, 2026, 12:40 UTC
>
> Oh ha, I just posted that (see my other reply), didn't see yours because I was still typing. I didn't use buckets, just checking every pair which isn't particularly fast of course.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1s9cpdc/2018_day_1_in_review_chronal_calibration/odona9m/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_odona9m)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Apr 2, 2026, 12:43 UTC
>
> Distribution was very evenly for my input. When disregarding negative frequencies, I was left with 980 non-negative ones plus zero to start. I got one bucket of one, 334 of two, 104 of three. No empty buckets, none more than three.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1s9cpdc/2018_day_1_in_review_chronal_calibration/odvgxyu/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_odvgxyu)</sub>
>
> > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jun 8, 2026, 13:56 UTC
> >
> > I've just started looking at this one for Pico and I'm seeing the same sort of uniform distribution. That suggests to me that, assuming no bucket can have more than 4 elements, it should be possible to do a 4 element sorting network on frequencies in each bucket. The shortest distance between a pair of frequencies should then be between adjacent elements in the sorted buckets.
> >
> > I'm going to give that a try this evening.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1s9cpdc/2018_day_1_in_review_chronal_calibration/oqg92bl/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqg92bl)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Apr 1, 2026, 12:31 UTC

There is a more space-efficient way of doing part 2. Take the remainder of every frequency in the first loop by the overall shift after one loop (= the answer to part 1). Then check every identical pair of remainders, calculate the number of steps to the biggest of those two frequencies, see which one occurs first across all pairs. There are a few assumptions:

    const int shift = freq[N];  // value shift at start of new loop (freq[0]=0)
    for (int i = 0; i < N; ++i)
        modf[i] = freq[i] % shift;  // remainder of cumulative frequency by overall shift
    // Check every pair
    // (disregards possibility of duplicate frequency on the very first loop)
    // (also disregards possibility of shift <= 0)
    int firstdup = 0, minsteps = INT_MAX;
    for (int i = 0; i < N - 1; ++i)
        for (int j = i + 1; j < N; ++j)
            if (modf[i] == modf[j]) {
                // Number of steps to reach the duplicate frequency
                // (disregards possibility of f[i] >= f[j], but this never happens for my input)
                const int steps = (freq[j] - freq[i]) / shift * N + i;
                if (steps < minsteps) {
                    minsteps = steps;    // lowest number of steps so far
                    firstdup = freq[j];  // first duplicated frequency (largest of f[i] and f[j])
                }
            }
    printf("%d\n", firstdup);

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1s9cpdc/2018_day_1_in_review_chronal_calibration/odolmcn/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_odolmcn)</sub>
