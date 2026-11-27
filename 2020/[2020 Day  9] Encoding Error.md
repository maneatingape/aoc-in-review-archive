# \[2020 Day 9\] In Review (Encoding Error)

`Other`

Having settled into the flight, we decide to MacGyver the data port on the screen on the seat in front us, complete with the use of paperclips.  In no way does this get us tackled by an Air Marshall.

And so we begin to hack its XMAS encryption.  For part 1, we want to find the first value after the preamble that's not a sum of two of the previous 25 values.  For part 2, we use that answer directly... we want to find a contiguous set of at least length 2 (to skip the trivial case) that sums to it.

Input is a list of a thousand numbers positive integers, that are not quite sorted and very loosely increasing.  As expected from the nature of part 1 (later values are sums of earlier ones).  The range is large, for my input there's 1 near the beginning and the numbers near the end are 47-bit.  Some of the numbers are repeated (20 numbers in my input, all less than 100).

For my initial Perl solution, I quickly brute forced part 1.  I didn't brute force for part 2, I just intuitively went with a sliding window:

    my $s = $list[0];

    while ($s != $part1) {
        $s += $list[++$j]  if ($s < $part1);
        $s -= $list[$i++]  if ($s > $part1);
    }

It worked, but I didn't have 100% confidence in it's accuracy, and I decided to go to bed early, and proved it the next day.  The basic idea is that we have window and both ends only can slide forwards, never back.  So if you take a window at some state, moving the lower index decreases the sum, and moving the upper value increases the sum.  And so if the sum isn't at the target value you move the appropriate end.  I was a little concerned about potential edge case where a solution could get missed because things weren't monotone increasing.  But the actual key is that there are no negatives... if there was, then our invariants could break (removing an element could make things bigger, or adding an element could make this smaller).  With that invariant secured, you can make an inductive proof that the window will work.  Although, my code does assume that the order will make it so that the answer for part 2 occurs before part 1.

For my Smalltalk solution, I decided to be a bit more efficient with part 1 than raw brute force.  The idea was a bit similar to the window idea.  I kept a list of sums of of the pairs... but as a table.  I initialize it with:

    (self atAll: (1 to: winSize - 1)) doWithIndex: [ :i :idx |
        sumTable add: ((self atAll: (idx + 1 to: winSize)) collect: [:j | i + j]).
    ].

Basically building the pair sums using the standard "triangle" nested loops.  Which is the key here.  The first row contains the sums of the first item with the next 24 (I tried it as a Set, and it works fine but isn't actually faster).  And the second has the sums of the second item with the next 23.  And so on.  This means that when it comes time to shift the window, we just scrap the first row (the oldest item and all its sums), and add sum of the new item to each of the remaining lists:

    sumTable removeFirst.
    sumTable add: OrderedCollection new.

    " Update previous lines with the backwards sums with next "
    start := idx - winSize.
    (1 to: winSize - 1) do: [ :i |
        (sumTable at: i) add: ((self at: start + i) + next)
    ].

This runs plenty fast.  If it needed to be faster, a simple way would be to make the sumTable a circular buffer.  That way you're not deleting and creating containers all the time, you just need to empty the oldest.

Since this one is just numbers, I did do a dc solution for it... it is long, and it just abuses registers for everything (although it is register clean... registers are restored).  Clearly done to just have a solution in dc.  That's something to add to the TODO list as it could be a lot better.

⇧ **4** ⇩ (100% upvoted) · 💬 **13** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1u0xibx/2020_day_9_in_review_encoding_error/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1u0xibx>

---

**💬 Comments** (16 archived; Reddit counted 13) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jun 9, 2026, 08:35 UTC

A couple of interesting properties from my input that I suspect might be universal:

* Although there are duplicate numbers in the full set, there are no duplicates within a window of 25 numbers
* The full set of numbers goes into the 64-bit range, but the target number is found while you're still in the 32-bit range

I used the first property to keep a running set of the last 25 numbers alongside the in-order window in a deque, so each step in the find was just 24 look-ups. It's still a viable approach even if the first property isn't true, but the you need to ref count the number instances rather than just having an insert/erase pair.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u0xibx/2020_day_9_in_review_encoding_error/oqlrxzi/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqlrxzi)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 9, 2026, 12:16 UTC
>
> Funny experience just now: when I switched from u64 to i32 for the numbers list with the idea to stop at the first negative result (= i32 overflow), my program segfaulted on a Raspberry Pi with RPiOS (= Debian)! Of course, signed int overflow is UB but a) normally I try to consciously avoid it, and b) I guess I got sloppy from programming on MacOS where it "just works" even though it's also aarch64.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u0xibx/2020_day_9_in_review_encoding_error/oqmlah3/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqmlah3)</sub>
>
> > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jun 9, 2026, 13:01 UTC
> >
> > Might be worth checking what the compiled code is doing; could be that you've got -ftrapv or -fsanitize=undefined enabled. That would be some free extra performance on the Pi if you disabled those.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u0xibx/2020_day_9_in_review_encoding_error/oqmtkhq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqmtkhq)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 10, 2026, 07:51 UTC
> > >
> > > It's not that. A small test program with repeated multiplication ran without issue with any setting except with -fsanitize=undefined, so what you expect. My aoc program also runs fine with -O1 but segfaults with -O2 or 3. I have no idea why. Time to dive into the assembly, or accept that it's UB where evidently anything can happen.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u0xibx/2020_day_9_in_review_encoding_error/oqsp5gu/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqsp5gu)</sub>
> > >
> > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 10, 2026, 13:55 UTC
> > > >
> > > > Do you have link to the code, or even better, a godbolt with disasm?
> > > >
> > > > I'm pretty good at reading x86 asm but can handle a few other architectures as well.
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u0xibx/2020_day_9_in_review_encoding_error/oqu7ksn/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqu7ksn)</sub>
> > > >
> > > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 10, 2026, 15:31 UTC
> > > > >
> > > > > Found another important characteristic: it only happens on Debian 12.14 "Bookworm" with gcc 12.2. The current version of RPiOS is based on Debian 13.5 "Trixie" with gcc 14.2; no problem there.
> > > > >
> > > > > Minimal example: https://github.com/ednl/adventofcode/blob/main/2020/segfault.c
> > > > >
> > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u0xibx/2020_day_9_in_review_encoding_error/oqusqfm/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqusqfm)</sub>
> > > > >
> > > > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 10, 2026, 21:53 UTC
> > > > > >
> > > > > > The code did look legit, it might in fact be a gcc bug...
> > > > > >
> > > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u0xibx/2020_day_9_in_review_encoding_error/oqx6b5j/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqx6b5j)</sub>
> > > > >
> > > > > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jun 11, 2026, 22:09 UTC
> > > > > >
> > > > > > Took a little bit of unpicking and I don't think I've fully got to the bottom of it yet, but the primary difference is that gcc 12.2 has decided that since parseint should 'never' return negative then it can use cbz to test for 0 in the for loop. It looks to me like the asm is effectively doing this:
> > > > > >
> > > > > >         for (const char* c = input.data(); (Data[n] = parseint(&c)) != 0; ++n)
> > > > > >             ;
> > > > > >
> > > > > > Which ends up running over the bounds of the array.
> > > > > >
> > > > > > gcc 13.1 on godbolt (and also 12.1 when using unsigned) uses a proper >0 test of cmp 0 & ble.
> > > > > >
> > > > > > For the hell of it I asked Claude to see if it could track down the reason for the difference and it suggested the primary reason could be the move over from one range propagation system to a new system ([AndrewMacLeod/Ranger3.0 - GCC Wiki](https://gcc.gnu.org/wiki/AndrewMacLeod/Ranger3.0)), which seems to track with what we're seeing.
> > > > > >
> > > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u0xibx/2020_day_9_in_review_encoding_error/or4cfhc/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_or4cfhc)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 10, 2026, 19:56 UTC
> > >
> > > More info in a reply further below: https://www.reddit.com/r/adventofcode/comments/1u0xibx/2020_day_9_in_review_encoding_error/oqusqfm/
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u0xibx/2020_day_9_in_review_encoding_error/oqwhafw/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqwhafw)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 9, 2026, 22:14 UTC

I wrote my Rust solution yesterday, brute force part1 and classic moving window for part2.

I tried using AHashSet for part1, reducing it from 25\*13=325 tests/window position to 25, but that was significantly slower, due to constantly inserting and removing items from the set.

Writing a custom Vec&lt;u64> parser reduced my runtime from 15 to 7 us.

As a final step I compared with [u/maneatingape](https://www.reddit.com/user/maneatingape/) and it was almost but not quite equivalent, running cargo bench year2020::day09 returned 8 us on my machine, but that is definitely just an artifact of the different measurement setups.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u0xibx/2020_day_9_in_review_encoding_error/oqq7md9/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqq7md9)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 9, 2026, 08:57 UTC

The upper triangle circular buffer wasn't faster for me compared to brute-force/naive, at least not this way (see below, in C). Total runtime went from 11.7 µs to 16.2 µs. Maybe if I switched to u32, more would fit in the cache? But that's another meta-puzzle assumption.

    #define PRE 25
    static uint64_t pair[PRE][PRE];
    static bool valid(const int k)
    {
        for (int i = 0; i < PRE - 1; ++i)
            for (int j = i + 1; j < PRE; ++j)
                if (pair[i][j] == data[k])
                    return true;
        return false;
    }
    // [snip: fill triangle for first run]
    int k = PRE, upd = 0;
    while (valid(k)) {
        const int64_t diff = data[k] - data[k - PRE];
        for (int i = 0; i < upd; ++i)
            pair[i][upd] += diff;  // update col
        for (int j = upd + 1; j < PRE; ++j)
            pair[upd][j] += diff;  // update row
        if (++upd == PRE)
            upd = 0;
        k++;
    }
    printf("Part 1: %"PRIu64"\n", data[k]);

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u0xibx/2020_day_9_in_review_encoding_error/oqlue5k/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqlue5k)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 9, 2026, 12:03 UTC

Part 1 is the same algorithm as day 1 part 1: for m inputs and window size n, you can do O(m\*n<sup>2</sup>) brute force (up to 300 pairings per next integer in the list) and still get an answer fast enough since n is relatively small. Or you can have O(m\*n) effort in a couple of ways. At most 25 comparisons between one integer in the window having its counterpart also in the set of 25 being tracked, then advancing to the next int updates the set (O(n) check but O(1) advance), or tracking a rolling set of candidate sums (O(1) check but O(n) advance). Either way, part 2 is faster, O(1) per advance. And since m >> n, the day feels like O(m) regardless of how you solve part 1.

My m4 solution did not pull in my 64-bit math library, so it looks like every input(?) reaches the problem value in part1 with just 32-bit math. My solution also discarded the rest of the input after part 1 was found. I think it might be possible to design an input where two numbers after the broken input but before 24 more numbers total might be possible (the overall sequence can have steps down, but after 25 numbers no value can be less than the minimum of the previous 25) - but in all likelihood, our actual inputs all have a consecutive range of 3 or more integers summing to the target so that we get to search for the min and max of that range (rather than just first and last elements of the sliding window).

Did I miss the writeups for days 2 and 8?

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u0xibx/2020_day_9_in_review_encoding_error/oqmj5n1/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqmj5n1)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 9, 2026, 12:20 UTC
>
> > Did I miss the writeups for days 2 and 8?
>
> They are there. Sort by new to see them all: https://www.reddit.com/r/adventofcode/new/
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u0xibx/2020_day_9_in_review_encoding_error/oqmm4vq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqmm4vq)</sub>
>
> > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 9, 2026, 13:17 UTC
> >
> > I've been doing that. And I still can't see them. I wonder why reddit is filtering them from me
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u0xibx/2020_day_9_in_review_encoding_error/oqmwq5d/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqmwq5d)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 9, 2026, 16:00 UTC
> > >
> > > And like so?
> > >
> > > https://www.reddit.com/r/adventofcode/comments/1tujcdm/2020_day_2_in_review_password_philosophy/
> > >
> > > https://www.reddit.com/r/adventofcode/comments/1u00i97/2020_day_8_in_review_handheld_halting/
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u0xibx/2020_day_9_in_review_encoding_error/oqnwr3b/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqnwr3b)</sub>
> > >
> > > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 10, 2026, 01:21 UTC
> > > >
> > > > Weird that those links work (thanks!) but I can't still find them in any other manner than those links.
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u0xibx/2020_day_9_in_review_encoding_error/oqr57tv/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqr57tv)</sub>
