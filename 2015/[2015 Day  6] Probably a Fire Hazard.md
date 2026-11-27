# \[2015 Day #6\] In Review

`Other`

Today we find out that Santa writes his notes to you in Ancient Nordic Elvish.  Which we aren't entirely fluent in (but as someone interested in conlangs I would love to see).  Coding specs from the boss that are hard to read... when does that ever happen? *sigh*

And so we find ourselves with "a million points of light", flashing and aimed straight at the neighbours.  They're going to love it!  And we're going to enjoy the utility bill come January.

First up, the input for this one is English sentences you need to handle.  Just getting the numbers isn't enough, because you need the mode as well.  Regex captures are good for this sort of thing.  I'll actually take a line out of the input and build it into a pattern for these.  In this case: `(toggle|turn on|turn off) (\d+),(\d+) through (\d+),(\d+)` (sometimes I'll do coordinates as single captures and split them later).  This provides an input parser that nicely reflects the expected input.  Self commenting.

For this puzzle, since a million cell grid isn't very much, it's easy to just brute force things (unless we're talking C=64 again).  I did, and I expect many others did too.  We're not being forced to "do better"... it's not like it's huge and 3D.  That puzzle is years from now (Reactor Reboot).

We could do better, and so I'm making a TODO on it.  That's part of my goals with reviewing all the puzzles... to see things I didn't bother with but might like to do later (my first year was 2018, and a lot of the early years got done in parallel with it, so there are a lot of quick and dirty solutions forgotten to time).  Because, we can do this with things like combinatoric set logic on the rectangles (perhaps also a sweep line approach).  Unlike that later problem, we do have three modes ("toggle") to worry about to provide wrinkles in doing things like applying the Inclusion-Exclusion Property.  Which is just that when you're calculating unions, you need to subtract out the intersections you overcount, which results in undercounting ones on the next level that you need to add back in.  And so you get this parity deal where you need to alternate subtraction and addition.  Tricky to think about and get right (but really elegant when you do), which is why it took something like Reactor Reboot to get it out of me (the puzzle with the largest answer for me... over 50 bits).  Maybe someone else can talk about their experience doing something special with this specific problem.

So this one is moving out of the tutorial stage (other than the step up in the complexity of the input).  It is mostly giving a beginner coder something simple they can just code straight.  And it offers flexibility for experienced programmers to try other things... even if we didn't.

⇧ **2** ⇩ (67% upvoted) · 💬 **6** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1q59dry/2015_day_6_in_review/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1q59dry>

---

**💬 Comments** (6 archived) · Sort by: **Top**

---

**[u/abel\_maireg](https://www.reddit.com/user/abel_maireg/)** · Jan 6, 2026, 05:14 UTC

Amazing. I am relatively new to aoc, my first aoc is 2023. And as a matter of fact, I have been working on 2015 day-6 just hours before this post. The coincidence!

I solved using the casual brute force, but I am not satisfied with it. And I I think I have an idea how to do it in better way, I will post my solution here once I proved it right.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q59dry/2015_day_6_in_review/nxygysq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nxygysq)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jan 6, 2026, 05:24 UTC
>
> I'd love hear what you do and your thoughts on the puzzle and your experience of it (its a lot fresher for you than it is for me).  I'll just ask that you post a link to the code, rather than the code itself.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q59dry/2015_day_6_in_review/nxyibu0/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nxyibu0)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jan 6, 2026, 10:44 UTC

If you use the 1000x1000 array approach, which I did, then setting/unsetting/toggling the lights for parts 1 and 2 combined (in two separate arrays) will take about 50x as long as summing the two arrays: 1012 µs vs. 43 µs. So keeping a running sum is probably not useful for a significant speedup.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q59dry/2015_day_6_in_review/nxzib5p/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nxzib5p)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 6, 2026, 21:56 UTC

I had fun with this one.  My original implementation was indeed the brute force toggle every light (2m30s), which I then [sped up](https://repo.or.cz/aoc_eblake.git/history/HEAD:/2015/day6.m4) by several approaches.  First, by doing a radix sort, I was able to focus on instructions per line and skip work on lines that were identical to the previous line, basically reducing the problem by doing a scan-line sweep.  Then within a line, I tracked ranges of lights across the sequence of operations on that line (an operation will at most split an existing range into 3 ranges), cutting runtime to 60s.  Then I got ambitious and implemented a 2-3 Btree in m4, to improve my range tracking from O(n) to O(log n), which shaved a few more seconds.  I also found a clever trick for tracking part 1 and part 2 simultaneously:

&#8203;<details><summary>Spoiler</summary>set: if val < 0 then val-- else val=-(val+1)</details>

&#8203;<details><summary>Spoiler</summary>clear: if val != 0 then val=abs(val)-1</details>

&#8203;<details><summary>Spoiler</summary>toggle: if val < 0 then val=abs(val)+2 else val=-(val+2)</details>

&#8203;<details><summary>Spoiler</summary>In short, a light is on in part 1 if it is negative, and its level in part 2 is determined by absolute value.</details>

All told, my solution is now running in 16s, nearly 10x faster than the original brute force.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q59dry/2015_day_6_in_review/ny34yat/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ny34yat)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 6, 2026, 22:43 UTC
>
> Explaining the scan-line approach in a bit more detail, in case it helps someone.  Using the three operations in the example of part 1:
>
> Op0 (a turn-on for the range 0-999) is enabled on line 0, and disabled on line 1000
>
> Op1 (a toggle for the range 0-999) is enabled on line 0, and disabled on line 1
>
> Op2 (a turn-off for the range 499-500) is enabled on line 499, and disabled on line 501
>
> So, after tracking all 300 ops into the 600 locations where they are enabled or disabled, I can then walk from 0-1000; for the example, I see that my only interesting lines are 0 (use Op0/Op1), 1 (use Op0), 499 (use Op0/Op2), 501 (use Op0), and 1000 (finish my summations).
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q59dry/2015_day_6_in_review/ny3ep0l/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ny3ep0l)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jan 7, 2026, 02:34 UTC
>
> Yeah, that's where I kind of figured where things go when you decide that the the data is dense enough to not need worrying about rectangles and dealing with simpler things like ranges on lines.  Because then you start thinking about sweep-line tricks and take it further.
>
> Nice catch there on using the old trick of sticking a boolean value in an unused sign bit. That is really nice.
>
> And, balanced trees aren't something that I've needed much (I did work on a database system once, but my job was working on the browser not the backend).  I remember AVL and B-trees, and Red-Black.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q59dry/2015_day_6_in_review/ny4mqn1/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ny4mqn1)</sub>
