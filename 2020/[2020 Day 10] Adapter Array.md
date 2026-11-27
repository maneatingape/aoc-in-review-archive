# \[2020 Day 10\] In Review (Adapter Array)

`Other`

Having connected to the data port, we discover there's a massive tropical storm coming.  Which will definitely impact our plans.  But not today.  Today, our battery has died and we're trying to recharge it with our collection of joltage adaptors.

And so we have another problem who's input is just a list of numbers.  This time it's a list of small positive integers, no more than 3 apart (otherwise we would not be able to connect them all for part 1).  My input starts at 1, but anything within 3 of the ground state of 0 would be fine.

The part 1 description goes to some length to describe connecting the adaptors... which essentially involves just sorting them.  After that we want to collect the adjacent differences, and so it's not surprising to see this in my Smalltalk solution:

    jolt_gaps := Bag with: 3.
    adaptors fold: [ :curr :next | jolt_gaps add: (next - curr). next ].
    part1 := (jolt_gaps occurrencesOf: 3) * (jolt_gaps occurrencesOf: 1).

That fold is the common idiom I later created a method for called `chain:`.  Because it's not really a fold, the work is done as a side-effect... the fold is just an iterator that makes `next` the next `curr`.

Part 2 is where it gets interesting.  We've got a lot of ways to count (my answer is 48-bits... that's a lot more than a trillion).   And when it comes to counting things like this, dynamic programming often is a good way.  My initial Perl solution is recursion with memoization.  For Smalltalk, I turned that around to iterative tabulation of the values.  Building the entire table as we go.

But you don't actually need the entire table, as things quickly fall out of scope.  So you only need a window of the last three values, which you add together when there's an adaptor (giving it a relationship to the Tribonacci numbers).  That's ultimately what I did for my dc solution.  Transcoded to Perl, that becomes:

    my %adapt = (0 => 1, map {chomp; $_ => 1} <>);
    my $max = max keys %adapt;

    my @buff = (1, 0, 0);
    my $idx  = -1;
    for (my $i = $max; $i >= 0; $i--) {
        $idx = ($idx + 1) % 3;
        $buff[$idx] = ($adapt{$i}) ? sum @buff : 0;
    }

    print "Part 2: $buff[$idx]\n";

You could also do it forwards... I just ended up wanting to go backwards.

And so the problems are starting to get a bit more meaty.  Having 170 trillion combinations to count is pretty good incentive to not brute force and find something smarter.

⇧ **3** ⇩ (100% upvoted) · 💬 **14** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1u1v4x2/2020_day_10_in_review_adapter_array/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1u1v4x2>

---

**💬 Comments** (20 archived; Reddit counted 14) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 10, 2026, 10:17 UTC

With every smart optimisation applied, this might be my shortest runtime of all the puzzles of all the years. Even on a Raspberry Pi (albeit a Pi5) [it's sub-microsecond](https://github.com/ednl/adventofcode/blob/main/2020/10.c). Or maybe there were a few puzzles who had a direct analytical solution without reading/parsing any input, that would be faster still. But by then the timing gets silly.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u1v4x2/2020_day_10_in_review_adapter_array/oqt69ki/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqt69ki)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jun 10, 2026, 10:56 UTC
>
> I think my original solution to 2023 day 06 is probably my shortest runtime ever 😄 :
>
>         void Puzzle06_A(const char*)
>         {
>             // Worked out in Excel
>             int64_t answer = **redacted**;
>         
>             printf("Puzzle06_A: %" PRId64 "\n", answer);
>         }
>         
>         void Puzzle06_B(const char*)
>         {
>             // Worked out in Excel
>             int64_t answer = **redacted**;
>         
>             printf("Puzzle06_B: %" PRId64 "\n", answer);
>         }
>
> I did eventually go back and solve it properly when putting together my all-solutions repo, but I cursed myself for leaving such an unhelpful comment about *how* I solved it!
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u1v4x2/2020_day_10_in_review_adapter_array/oqtbl4t/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqtbl4t)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 10, 2026, 11:33 UTC

Here's my (entire) C89 solution, in 149 bytes. (Yes, compiler warnings are overrated)

    n[200],i,o,t,r,j;main(long c){while(~scanf("%d",&i))n[i]=*n=c=1;while(j<=200)n[j++]?!n[j]?o+=r,c*=r["11247"]%8,r=!++t:r++:0;printf("%d %ld",o*t,c);}

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u1v4x2/2020_day_10_in_review_adapter_array/oqth3be/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqth3be)</sub>

---

**[u/miran1](https://www.reddit.com/user/miran1/)** · Jun 10, 2026, 15:20 UTC

Another one of [my one-linery Python solutions](https://github.com/narimiran/AdventOfCode2020/tree/master/python):

    combos = [1, 1, 2, 4, 7, 13, 24, 44]

    adapters = sorted(int(n) for n in open("inputs/10.txt").readlines())

    differences = [b-a for a, b in zip([0]+adapters, adapters+[adapters[-1]+3])]

    print(reduce(mul, (len(list(g)) for _, g in groupby(sorted(differences)))))
    print(reduce(mul, (combos[len(list(g))] for k, g in groupby(differences) if k == 1)))

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u1v4x2/2020_day_10_in_review_adapter_array/oquq9rj/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oquq9rj)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 10, 2026, 11:54 UTC

My observation: it appears that every input file has only gaps of 1 or 3, no gaps of 2. But it is easy enough to write a solution that works even if there are gaps of 2. An O(n) radix sort is more efficient in this puzzle than an O(n log n) library sort.  My original m4 solution used 64-bit multiplication of Tribonacci numbers times the number of consecutive 1 gaps; but when revisiting the problem, I got slightly faster results by using only 64-bit adds by building up higher numbers from the three previous slots.  Either way, my solution completes in under 15ms.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u1v4x2/2020_day_10_in_review_adapter_array/oqtkfwo/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqtkfwo)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 10, 2026, 12:01 UTC
>
> What I did is count the adapters (actually: gaps = adapters + 1) and determine the max jolts (+3 for the end device) while parsing and yes, assume no gaps of 2, after which it's an easy sum:
>
>     // Assume no gaps of length 2:
>     //   x + 3y = M (maxjolts)
>     //   x +  y = N (gaps)
>     //       2y = (M-N)
>     //        y = (M-N)/2
>     //   x      = N - y
>     const int gap3 = (maxjolts - gaps) >> 1;
>     printf("Part 1: %d\n", (gaps - gap3) * gap3);
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u1v4x2/2020_day_10_in_review_adapter_array/oqtllgi/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqtllgi)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 11, 2026, 06:49 UTC
> >
> > That's very sneaky indeed!👍
> > As you note it can only work when there are no 2-gaps, but given that, you don't even need to parse and radix sort the numbers, just count them while finding the max, right?
> >
> >
> > For part2 we only really need the lengths of all the 1-gap runs: Each 3-gap acts as a multiplication spot when reducing the number of permutations for each 1-run to the final product.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u1v4x2/2020_day_10_in_review_adapter_array/oqzm8z5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqzm8z5)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 11, 2026, 08:19 UTC
> > >
> > > > you don't even need to parse and radix sort the numbers, just count them while finding the max, right?
> > >
> > > Yes. I check them in a bool array while counting and keeping track of max.
> > >
> > > Haven't tried skipping the max test and doing it after the parsing by checking the array from the end. That could be a speedup but depends on the size of the array. My max was 180, I saw another input with 160, so I set it to 200.
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u1v4x2/2020_day_10_in_review_adapter_array/oqzwnqu/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqzwnqu)</sub>
> > >
> > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 11, 2026, 11:48 UTC
> > > >
> > > > In general, any find min/max across an array of n numbers will find O(log(n)) new values. This means that the branch around the relevant code is almost perfectly predicted and cost less than a cycle on average.
> > > > Compiling to a conditonal move has a fixed two-cycle latency cost but as long this is not on the critical recurrence path it can also be nearly free.
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u1v4x2/2020_day_10_in_review_adapter_array/or0ngp9/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_or0ngp9)</sub>
> > >
> > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 11, 2026, 11:50 UTC
> > > >
> > > > It might be faster to use SWAR to check quickly for the highest value?
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u1v4x2/2020_day_10_in_review_adapter_array/or0nthm/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_or0nthm)</sub>
> > > >
> > > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 11, 2026, 12:14 UTC
> > > > >
> > > > > Yes, probably. One obvious change is to use a bitfield of 3 or 4 u64 to check off the numbers instead of a bool array. That will facilitate to find the max quickly. But would be fussier with all the bit indexing in C17. So I didn't do that since it already runs in 0.48 µs on an M4. In that regard, Maneatingape's policy of keeping 1 µs as the minimum reported runtime seems reasonable.
> > > > >
> > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u1v4x2/2020_day_10_in_review_adapter_array/or0rr3t/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_or0rr3t)</sub>
> > > > >
> > > > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 12, 2026, 14:15 UTC
> > > > > >
> > > > > > Using the ideas we developed for a previous GoL puzzle, we could encode each line (my input is 92x91) as four u64, alternating bits in two u64 vars.
> > > > > >
> > > > > > One bitmap would be 0/1 for free/taken chair, while the other would encode missing/available, using missing/free for an external one-bit border and missing/taken for the missing chair positions.
> > > > > >
> > > > > > This would handle part1 \_very\_ quickly indeed, but for part2 something more is needed: What about special-casing all chairs with at least one '.' neighbor? Out of about 8400 chairs, my input has 1335 '.' missing positions, so I could handle the neighbors of those with manual code but that might still be too slow...
> > > > > >
> > > > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u1v4x2/2020_day_10_in_review_adapter_array/or8fcwk/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_or8fcwk)</sub>
> > > > > >
> > > > > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 12, 2026, 14:36 UTC
> > > > > > >
> > > > > > > Oopsie: wrong day!
> > > > > > >
> > > > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u1v4x2/2020_day_10_in_review_adapter_array/or8k9ho/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_or8k9ho)</sub>
> > > > > > >
> > > > > > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 12, 2026, 20:23 UTC
> > > > > > > >
> > > > > > > > Thanks!
> > > > > > > >
> > > > > > > > Mea Culpa, this was definitely intended for day11 instead of 10!
> > > > > > > >
> > > > > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u1v4x2/2020_day_10_in_review_adapter_array/orap3lv/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_orap3lv)</sub>
> > > > >
> > > > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 12, 2026, 15:10 UTC
> > > > > >
> > > > > > More stats: There are 8372 total chair positions, about 7000 are not empty, and of all those 3900 has at least one non-local neighbor which means that you need to handle them in some non-bitmap way, right?
> > > > > >
> > > > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u1v4x2/2020_day_10_in_review_adapter_array/or8rv26/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_or8rv26)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 10, 2026, 22:05 UTC

This is one of my fastest as well, 673 ns on Acer 1100 ns on Surface. My code for part1 is somewhat interesting: I decided to try in-register counting instead of a 3 or 4-entry table (which I did first):

        let mut diffs: usize = 0;
        let mut prev = 0;
        for i in 1..numbers.len() {
            let curr = numbers[i];
            let diff = curr - prev - 1;
            diffs += (1 as usize) << (diff*8);
            prev = curr;
        }
        let part1 = (diffs & 255) as usize * ((diffs >> 16) + 1) as usize;

This hack did turn out to consistently be a few percent faster. 😄

One of the reasons for this is that the complicated diff += statement can overlap with the entire next iteration, so that the loop latency can get down to just two cycles!

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u1v4x2/2020_day_10_in_review_adapter_array/oqx8ll5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqx8ll5)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 11, 2026, 00:32 UTC
>
> The example omits gaps of length 2 and they also don't occur for my input or e_blake's. So if you're comfortable assuming they won't, you can calculate the answer: https://www.reddit.com/r/adventofcode/comments/1u1v4x2/2020_day_10_in_review_adapter_array/oqtllgi/
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u1v4x2/2020_day_10_in_review_adapter_array/oqxz3qw/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqxz3qw)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 12, 2026, 05:55 UTC
> >
> > I really prefer to avoid assumptions that cannot be guessed directly from the problem text, so for this problem I'll stay with a sort\_unstable() which doesn't make any assumptions about the total number count or maximum size, particularly since we're already below the 1 us limit. 😄
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u1v4x2/2020_day_10_in_review_adapter_array/or6erhh/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_or6erhh)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 12, 2026, 08:06 UTC
> > >
> > > Understandable. But just be clear: I make no assumptions to avoid sorting. Just: "lines in input <= 200" to keep the boolean array static. I determine the actual number of lines and the maximum value during parsing: https://github.com/ednl/adventofcode/blob/main/2020/10.c
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u1v4x2/2020_day_10_in_review_adapter_array/or6u8v4/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_or6u8v4)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 11, 2026, 06:35 UTC

BTW, when I first solved it in Perl I did the same thing as [u/musifter](https://www.reddit.com/user/musifter/), with a recursive memoizing direct solver.
This one was very quick to write and it still ran in milliseconds so that was fine when I was competing on the Internal Cognite leaderboard.😁

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u1v4x2/2020_day_10_in_review_adapter_array/oqzki3i/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqzki3i)</sub>
