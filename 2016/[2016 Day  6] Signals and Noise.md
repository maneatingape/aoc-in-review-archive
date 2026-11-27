# \[2016 Day 6\] In Review (Signals and Noise)

`Other`

For day 6, we find that North Pole has a protocol of using repetition codes to get messages through when being partially jammed.

This puzzle is a nice combination of previous ones.  Like day 4, we want to collect counts of letters, but like day 3, this time we want to collect by columns and not rows.  The sort is simpler... there's no tie breaking needed this time.  It's not given in the spec of the question, but the actual input has 24 * 26 lines, and all letters occur 24 times, except the most and least common, which occur 25 and 23 times respectively (when the problem description said "slightly less likely", it turns out it really meant that).  I used that fact for my initial dc solution (I later wrote the general check).   For Smalltalk, I just used `sortedByCount` on the Bags and took `first` and `last`, and for Perl, I sorted the list of keys and used the deque nature of lists with `shift` and `pop`.  For Ruby I just used the wrap-around array indexing (0 and -1).  I have noticed that I did Ruby solutions for most of 2016... in other years I only use it occasionally.  Probably because it has a lot of similarity to both Smalltalk and Perl.

Overall, a simple problem that's a good review of the first week (it originally ran on a Tuesday... a good day for a light problem).

⇧ **1** ⇩ (67% upvoted) · 💬 **5** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1qx8kyu/2016_day_6_in_review_signals_and_noise/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1qx8kyu>

---

**💬 Comments** (5 archived) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Feb 6, 2026, 09:37 UTC

My input has 22x26 lines and the min/max are 21 and 23. I understand why: it's very easy to generate shuffled inputs where you replace one letter per set with another to get the -1/+1.

I don't see how you can use that fact to get the solution in a shorter, smarter, or faster way. Either way you have to count them all and determine the min/max. I used a 2D array `hist[8][26]` to count every letter in every position. No need to sort, just two nested loops over the coordinates to get the min and max for every position.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qx8kyu/2016_day_6_in_review_signals_and_noise/o3vi9ca/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o3vi9ca)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Feb 6, 2026, 11:22 UTC
>
> If you could guarantee ahead of time that all of the non-min/max characters occurred an even number of times and the min/max characters occurred an odd number of times, then you could XOR down the whole list in addition to doing the character counts. You'd end up with a value that's the XOR of the min & max characters which you could then use in a pre-computed look-up table to point to the only two character counts that need comparing per column.
>
> Totally pointless to do in terms of algorithmic efficiency since it's still linear, but maybe a fun little diversion if you imagine a world where you're trying to minimise comparisons.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qx8kyu/2016_day_6_in_review_signals_and_noise/o3vtw46/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o3vtw46)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Feb 6, 2026, 15:58 UTC
>
> Well, now that I know that input length is a variable, I'll have something to fix.
>
> As for it making things simpler.  There's a reason I used it for the initial dc solution.  dc is simple macro language desk calculator with no 2D arrays.  Just being able to look for a single known value makes the output loop much simpler.  When I'm building the histogram, I'm putting the different columns in sections of a 1D array at 128 * col + val.  For output I can just do this:
>
>     
>     [d C8% an] sP           # print ascii(top % 128)
>     0                       # i=0
>     [
>         d;h 25=P            # print if histogram[i] == 25
>         1+ dB52>L           # i++ loop while i < 1152
>     ] dsLx
>
> Just single loop over the whole thing and output chr( i % 128 ) anytime the table[i] equals a value.  Different sections, gaps... we don't care, it's ordered, we just need to compress it down.  Notice also, that column 0 doesn't actually exist but we run through it anyways (it was shorter and easier to track column via the stack size when building the table).  Also use of hexadecimal digits in decimal numbers to save two easy strokes.  Much simpler than tracking the max/min for each column.  
>
> It still works well if the target value is constant on the columns and calculable from the size of the input.  You just need to do that little extra work.  
>
> I suppose a branchless way to do both at the same time, would be to run through the entire array, and append the i % 128 values (shifting by 256) to values in an output array at the index of histogram[i].  The value at 0 and the average would get massive (but dc is bignum native)... but I could just grab output[avg+1] and output[avg-1] and do `a` to convert them to strings.  That's the one bit of string processing that dc can do.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qx8kyu/2016_day_6_in_review_signals_and_noise/o3x5oo2/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o3x5oo2)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 6, 2026, 13:02 UTC
>
> It actually DOES make [my m4 solution faster](https://repo.or.cz/aoc_eblake.git/commitdiff/b16109120de39a18321f36f00ff1324a4f92e822).  It is fewer invocations of the eval() macro to pre-compute what the expected min/max frequencies are, and then for each column do a mere string compare to find which of the 26 frequency array entries match the expected values, than it is to do 25 eval() macros per column to see if letters 'b'-'z' perform differently than 'a' while adjusting a dynamic tracking variable accordingly.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qx8kyu/2016_day_6_in_review_signals_and_noise/o3w7xh1/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o3w7xh1)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Feb 6, 2026, 15:04 UTC
> >
> > To be clear, I didn't doubt that it was faster, I was asking how.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qx8kyu/2016_day_6_in_review_signals_and_noise/o3wunec/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o3wunec)</sub>
