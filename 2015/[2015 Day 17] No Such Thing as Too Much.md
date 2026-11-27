# \[2015 Day #15\] In Review (No Such Thing as Too Much)

`Other`

My first thoughts is that 150 liters of eggnog doesn't seem like that much for the entire North Pole.  It's a lot for one person for the year, I doubt I had got anywhere near that even in the year when the store had left over Eggnog ice cream into summer (it's like Rum Raisin, but with Cinnamon-Nutmeg instead of Raisins).  Which is probably why it hasn't been in the store any year since... I seemed to be the only person chipping away at a freezer full of it.

In any case, the problem is a knapsack problem... that feels very "change making".  And with making change, you typically want to consider things in sorted order.  And that applies here... you get easy pruning when you can just stop because the sum is too large, knowing that any later sum will be larger yet.  For part 2, if you're taking the current minimum in a global, that provides another pruning mechanism.

This recursion is one that involves leaf counting (although sometimes we wander into branches with no leaves... you can look at those as late prunings)... the tree is one with sums of 150 in the leaves, and we want a count of them.  This is a very common pattern with recursion... leaves return 1, and you sum the results on the way up (thus counting them).  A simple and small problem like this allows learning this without needed to employ things like memoization to avoid recounting billions of leaves.

And so we see another problem that provides good learning opportunities for beginners.  Pruning and leaf counting are useful tools, and can be applied to many AoC problems.

⇧ **2** ⇩ (75% upvoted) · 💬 **5** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1qf5y8h/2015_day_15_in_review_no_such_thing_as_too_much/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1qf5y8h>

---

**💬 Comments** (10 archived; Reddit counted 5) · Sort by: **Top**

---

**[u/Boojum](https://www.reddit.com/user/Boojum/)** · Jan 17, 2026, 10:55 UTC

My solution just used Python's `itertools.combinations` (in an outer loop over increasing lengths) and checked if the combination summed to 150.  Hyperfine tells me that my scrip for Part 1 runs in about 109.8 ms, so brute-forcing it this way is no problem.

Interestingly, this problem must be one of the few times where my solution's Part 2 runtime is quicker than my Part 1 runtime.

Also, I think that Part 2 may hold the record for the *smallest* puzzle answer in AoC history, at least for my input.  The puzzle answer for me was **`4`**.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qf5y8h/2015_day_15_in_review_no_such_thing_as_too_much/o034h9n/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o034h9n)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jan 19, 2026, 05:45 UTC
>
> Yep... when I analyzed the size of the solutions.  Part 2 of this one was the smallest... at 17 (just over 4-bits).
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qf5y8h/2015_day_15_in_review_no_such_thing_as_too_much/o0fhipt/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o0fhipt)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 18, 2026, 22:31 UTC

Looking at my git history, my initial m4 solution merely crawled all 2\^20 combinations, taking 90 seconds. I then implemented pruning by sorting the list (hmm - I used an O(n\^2) bubble sort) and trying progressively larger combinations but cutting off when exceeding 150; that reduced work to 619k probes and 50 seconds. I then added another optimization to build groups bottom-up and memoize the sizes of the smaller groups, which was enough to drop things to under 2000 summations and under 150ms (and my notes mentioned doing it because the same technique also sped up 2015 day 24).  Probably room for further optimization (such as a radix sort rather than bubble sort of the original list), but I stopped when this puzzle no longer dominated my cumulative runtime.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qf5y8h/2015_day_15_in_review_no_such_thing_as_too_much/o0ddc41/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o0ddc41)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 19, 2026, 18:46 UTC
>
> Today, I tried a different approach using dynamic programming.  I created a 2-D array of 151\*21 entries (enough to cover every sum from 0-150, as well as each group size from 0 to my 20 inputs), initialized a\[0\]\[0\] to 1, then over the course of all 20 containers, I iterated from 150 downto value, populating a\[sum\]\[cnt+1\]+=a\[sum-value\]\[cnt\] (minor optimization: since cnt is smaller than 32, you can also track 151 bitmaps for which cnt values are even worth looking at, rather than blindly doing all 21 += per a\[sum\]).  Fewer than 3000 additions to build up the entire table of how many ways a given sum can be reached from a given group size.  From there, part 2 is the first non-zero a\[150\]\[x\], and part 1 is the sum of all a\[150\]\[x\].  And this solution doesn't even care if the input container values are not sorted.  This approach got me below 100ms in m4.
>
> Unfortunately, this approach does not quite apply to day 24 (where you need to know which weights are part of a minimum group, rather than just how many distinct ways there are to reach the minimum group); but that's a discussion for day 24 ;)
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qf5y8h/2015_day_15_in_review_no_such_thing_as_too_much/o0ivgt8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o0ivgt8)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jan 20, 2026, 22:39 UTC

Even though I have all the stars, it turned out that I had lost my original Perl source code for day17. Afair (many years ago!) I solved it with some form of recursive and/or memoizing approach?

Today that gave me the impetus to write a new recursive solution in Rust. Without taking advantage of any duplicated container sizes, my code ran in 47 us, so not too shabby. I would not be surprised to learn that it is solvable with SIMD and/or multithreading approaches: One thread per starting (smallest) container size should be easy to implement...

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qf5y8h/2015_day_15_in_review_no_such_thing_as_too_much/o0r3o92/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o0r3o92)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jan 21, 2026, 11:32 UTC
>
> After a good night's sleep I decided to break out unsafe{} so that I could have global, non-mutex protected  variables (list of container sizes and number of combinations found for the shortest solution) in my single-threaded version. This is effectively how I would have solved it in C 20 years ago!
>
> It made every recursive call smaller since it did not have to pass along those globals, the runtime dropped to 26.6 us so almost twice as fast as yesterday. :-)
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qf5y8h/2015_day_15_in_review_no_such_thing_as_too_much/o0u6ees/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o0u6ees)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jan 17, 2026, 09:47 UTC

Day 17. And I'm not sure if people really (can!) use the exact phrase to search for posts but officially the # shouldn't be there.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qf5y8h/2015_day_15_in_review_no_such_thing_as_too_much/o02x6ut/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o02x6ut)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jan 17, 2026, 09:52 UTC

Wouldn't the goal of a recursive function be to try all combinations? (with pruning). So wouldn't a straight "combinations" function be a lot simpler and faster. Maybe not faster if the pruning isn't as effective.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qf5y8h/2015_day_15_in_review_no_such_thing_as_too_much/o02xp6b/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o02xp6b)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jan 17, 2026, 11:18 UTC
>
> It returns instantly (.1s) after hitting enter.  The pruning isn't even really that exciting... it's still just .8s without it, that's a momentary pause after hitting enter.  Even if was a worse pruning situation, I still have memoization to employ.  I don't often go for maximizing time or space efficiency in AoC.  I'd rather have a nice looking, short and elegant solution to look at later.  Rather than one that's bummed out to the max and hairy because of tweaks.
>
> The code was tiny already and I didn't have to think about anything (it's the most basic of recursive templates).  It was truly programmer efficient for me.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qf5y8h/2015_day_15_in_review_no_such_thing_as_too_much/o036ygo/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o036ygo)</sub>

---

**[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Jan 17, 2026, 14:21 UTC

For my input some of the weight values were repeated, so it was possible to save some time by using the nck values instead of recursing for the same weight (which would duplicate states)

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qf5y8h/2015_day_15_in_review_no_such_thing_as_too_much/o03x8rt/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o03x8rt)</sub>
