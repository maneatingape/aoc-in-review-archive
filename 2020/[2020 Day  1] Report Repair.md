# \[2020 Day 1\] In Review (Report Repair)

`Other`

For 2020, we decide to take a vacation after saving Christmas five years running.  And 2020 was a pretty rough year all round, and this AoC did take things noticeably easier on us.  I know a number of people who regularly end up dropping out in the middle that made it to the end of this one.  Although, they skipped day 20 (which isn't so much hard, as a lot more work than most others in this year).

The map for this one is notable because, after the first 8 days, there's a mixed section where we go down-up-down (looping on the map) before finally getting another run at the bottom.  It's harder to follow on the finished map than when doing the problems, where I could just follow the line to the end to get the next problem.  Another fun thing about this year is that all the names are alliterative... except for the "Combo Breaker".

Anyways, we need 50 gold coins called "stars" in the currency of our destination.  And to start, the Elves are going to catch us on the way out to fix the expense report.  A simple day 1 problem involving working with a list of numbers.

The list is 200 numbers, all less than 2020, and unique (and nothing less than 200 in mine).  We need to first find the pair that adds up to 2020, and then the triple that does (which is why there's definitely not going to be a 0 in any list).  Easily brute forced if you want, but it's easy to just keep a table of what's seen... if the complement is there, you've got your answer.  For part 2, I mapped the sum of pairs to their multiplied value.   That way when a third one looks for the compliment, it can see it exists with the key and then multiply the value by itself for the answer.

As usual, I did day 1 in dc... it's nice to have input that dc can understand directly:

    dc -e'[?d1r:ad2020r-d;a0=L]dsLx*p' <input

    dc -e'[?d0[rd3Rd1+r;i3Rd3Rd3R*_3R+:ad;i0<I]dsIx:id2020r-;ad0=L]dsLx*p' <input

Originally, these weren't using `?` for input or the `R` operator.  Part 2 involved a bunch of messing with registers, mostly to do stack operations 3-deep (which are such a common thing... you duplicate the top of the stack to have a copy to do an operation and now the other number you wanted to work with is 3rd).  You can see in part 2, there's a `d3R d3R` which is a common idiom I call `ABBA` because it copies the top two items on the stack (and that's the shape you get... if you want `AABB` that's `Sad Lad`).  Then there's a `* _3R+ :a`, which multiplies 1 pair, tucks it, adds the second, and then sets the array. 

I was surprised to find that these still work with with the newer GNU dc 1.5.2... the change in `?` behaviour only causes things to be spammy here.  The newer version feels it necessary to output all the values it reads.  

Another thing to note about these is that they assume there's a solution and that it's unique... that if there are two pairs of numbers that sum to the same thing and multiply to different values, they will not be part of the solution.  This is a classic example of "meta-puzzling".  Technically it's something you should handle, but it can be ignored because this is a puzzle with a unique answer.

⇧ **5** ⇩ (86% upvoted) · 💬 **8** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1ttm3n7/2020_day_1_in_review_report_repair/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1ttm3n7>

---

**💬 Comments** (10 archived; Reddit counted 8) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 1, 2026, 12:54 UTC

Oh, and welcome back for another year in a month. I think you're absolutely right in your first characterisation: probably easier overall, and day 20 is a lot of work. Exactly the one star I left because I just didn't feel like it.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ttm3n7/2020_day_1_in_review_report_repair/op4bbvr/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_op4bbvr)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jun 1, 2026, 16:18 UTC
>
> I didn't have any recollection of Day 20 being a large amount of work, but looking at the LoC in my repo I can see it's definitely up there!
>
> |File|Lines|
> |:-|:-|
> |.\\AoC2025\\Puzzle10.cpp|1141|
> |.\\AoC2021\\Puzzle23.cpp|508|
> |.\\AoC2024\\Puzzle24.cpp|470|
> |.\\AoC2020\\Puzzle20.cpp|459|
> |...|...|
>
> It probably doesn't stick out in my mind because it was quite a high proportion of scut work rather than the days that take me ages because I'm finding them challenging.
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ttm3n7/2020_day_1_in_review_report_repair/op5i6uv/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_op5i6uv)</sub>
>
> > **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jun 4, 2026, 05:17 UTC
> >
> > As I said, it's a lot of work relative to the others in 2020.  In some years, this would fit in and be more like a break day.  But here, part 1, I grabbed the edge validations and got the corners by cheesing it (looking of the ones with 2 matching edges).  
> >
> > So I had nothing really for part 2, but was expecting to write a flip and rotate (all that's needed for a dihedral group) and do the puzzle.  But then the puzzle wants to apply those same transformations on the full map while doing 2D pattern matching with transparency.   So it felt suddenly like having to do 2 or 3 days of puzzles at once, compared to the puzzles that came before and after.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ttm3n7/2020_day_1_in_review_report_repair/opnmqzm/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opnmqzm)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 2, 2026, 08:16 UTC
> >
> > Yes, that was the thing I think: tedious work doing inventory of all possibilities.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ttm3n7/2020_day_1_in_review_report_repair/opa2qx2/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opa2qx2)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 1, 2026, 10:11 UTC

Ah interesting. I previously used this well known solution to the Two Sum Problem:

1. sort the list
2. start with the first and last element (i=0, j=N-1)
3. while the sum is too small: i=i+1, while the sum is too large: j=j-1
4. stop when i=j or sum is found.

But I knew I was doing way too much work in part 2 by starting from the extremes each time while advancing a third index k from 0, even with i=k+1. I struggled to keep track of an upper bound for j efficiently. Also it seemed like there wouldn't be much more to speed up anyway because it already ran in 2.something microseconds.

But building a simple static 'seen' array did the trick! It avoids the nlogn sort by building a sorted list from that seen array, and skips a lot of work in the still nominally quadratic part 2. It does require another bit of meta-puzzle info namely that the seen array has fewer than 2020 elements. Now runs in 0.85 µs on an Apple M4 or 2.58 µs on a Raspberry Pi 5. Both with 1000 internal loops, without reading from disk, see https://github.com/ednl/adventofcode/blob/main/2020/01.c

My smallest number was 111, by the way. Part 2 in C:

    for (int i = 0; i < N - 2; ++i) {
        const int res1 = SUM - data[i];
        for (int j = i + 1; j < N - 1; ++j) {
            const int res2 = res1 - data[j];
            if (res2 < data[j + 1])  // impossible from here?
                break;  // next i
            if (seen[res2]) {
                printf("%d\n", data[i] * data[j] * res2);
                goto done;  // break(2)
            }
        }
    }
    done:;

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ttm3n7/2020_day_1_in_review_report_repair/op3mlde/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_op3mlde)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 1, 2026, 11:04 UTC

Quite fun to see the year start on a problem that is NP-hard in the general case, but merely quadratic on this particular reduced case. My git history showed that I initially whipped out the O(n<sup>3</sup>) naive pass for the star, then later used radix sorting and hashtable lookups to cut runtime from 3 seconds to 50 ms with just O(n<sup>2</sup>) work.

2020 was the first year where my initial language of choice was m4, so I only have a few days where I wrote a C solution, more because I was trying to demonstrate golfed C than because of getting stuck in m4. And I succeeded at getting my 50th star on Dec 26th with 25 m4 solutions (after taking the 25th off to be with family). Still, this year has a couple of CPU burners that 2019 did not have. At present, I can solve all 25 days of 2019 back-to-back in under 20 seconds, while 2020 takes over 2 minutes.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ttm3n7/2020_day_1_in_review_report_repair/op3tlp5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_op3tlp5)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jun 1, 2026, 16:04 UTC

I'm always in two minds whether to assume a certain range of input numbers or not on the early days. I'm happy to do it for the later days, where you often need to make assumptions about the possible set of valid inputs to get a solution in a reasonable time, but I find myself shying away from hard-coding array sizes and suchlike in the early days.

It does make me think that for my non-memory-constrained repo I need to write a more general "seen number container" which wraps up both a fixed size array for numbers under a certain limit (say, \~1024 or so) and then N hash sets for numbers above that. Probably one per power of two or something.

That would let me avoid baking in assumptions while still getting a performance boost on small ranges.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ttm3n7/2020_day_1_in_review_report_repair/op5f1tz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_op5f1tz)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 2, 2026, 09:18 UTC

Summer of 2020 I joined Cognite after losing my previous job due to Covid (customers who were good in early March told us in May that they could not pay).

December 2020 was the first time I did AoC competitively since Cognite has an internal leaderboard. Looking back it seems like nearly all my solutions this year were in pure Perl.

For day 1 I just used a %seen hash to remember previous numbers, testing each new one if $seen{2020-$n} existed. This made part1 effectively O(n) since hash lookups are more or less the same speed as regular arrays in Perl.

Part2 iterated over the (keys %seen) array in order to create all pair sums, along with the remaining distance to a 3-sum of 2020. Could also have used a plain O(n\^2) double loop in order to create the %pairsum hash.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ttm3n7/2020_day_1_in_review_report_repair/opa9ww7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opa9ww7)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 2, 2026, 09:55 UTC

Regarding the day20 discussion, that one was, by far, my slowest solve that year. I needed 5 hours more than day 19 and 21 which were my other outliers, but I'm sure we'll get back to those in a few weeks time! 😄

Since all three day were very slow, I suspect that family considerations meant that I had to prioritize other activities, like cross country skiing in the mountains of Telemark where we always celebrate Christmas/New Year.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ttm3n7/2020_day_1_in_review_report_repair/opaeao2/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opaeao2)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 26, 2026, 14:45 UTC

>nothing less than 200 in mine)

I found an input file with a low point of 71 (so much for my optimization of only looking for 3- and 4-digit numbers).

But I DID manage to [speed up maneatingape's repository](https://github.com/maneatingape/advent-of-code-rust/pull/89), by exploiting i < j < k and iterating over j in the outer loop (over the sparse array created by the radix sort of part 1) before i as the inner loop (over the dense array created while crawling j).

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ttm3n7/2020_day_1_in_review_report_repair/otxw9ot/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_otxw9ot)</sub>
