# \[2017 Day 5\] In Review (A Maze of Twisty Trampolines, All Alike)

`Other`

Today we help the CPU out of a mess of jump instructions (with side effects).

The problem is pretty basic.  After jumping we change the value.  And that's pretty much what there is for a beginner learn here: there's an issue of the order of things.  You need to make sure that you're not doing something wrong... like jumping by the modified value or modifying the after location.  But it's second nature for anyone with experience at programming.

Part two adds the complication that values above 2 get reduced.  The general form of the input is that there's a trend to bigger and bigger negative numbers as you go along.  No negative is big enough to go off the beginning, so it's ultimately about working to jumping off the end.  The bigger negatives keep tossing you back, while getting smaller, and things eventually even out into toggling 2s and 3s.  Eventually, you work through things and you clear the 3rd last to a 3 and jump off the end (or the 2nd last, but intuition tells me that's much less common... my end state still had a good chunk of the negatives at the ultimate, the penultimate, and the preantepenultimate positions still uncleared).  The settling onto two toggle values presents a source of chaos.  It'd be easy to quickly estimate things... a big negative tosses you back 1 less step every time, so there's like a triangular thing, but the return is essentially 2.5 steps at a time along a path that's going to be shifting around.  So it averages out for an estimate in the long run, but the exact value... for that, I can only think of just hammering it out with brute force to make sure.  So that's what I did.

That only leaves the area of doing little bits of code bumming to improve the run time until it's acceptable.  Even without doing that, the old hardware with a simple loop in Perl was about 11s.  I had done this right from the start:

    my @list = map {int} <>;

But that was mostly on principle.  This is there to convince Perl from the start to think of these as only numbers.  But the calculations will do that pretty much after the first access of a location, so it saves a tiny bit 1074 times (the length of my input).  Not really a factor, and could be removed.  But for some problems, sticking in an `int` or a `0+` at a key point to tell Perl to not do things like maintain it as a string makes a noticeable difference.  Just not here.

Initially I had the while loop checking both ends.  But if I make the assumption that I don't need to check if the `ip < 0`, and remove that... 2.5 seconds off (22.7%).  That's says everything... the loop is so short and tight that a single little comparison is huge.  And so, I also decided to remove the status line printing:

    print ::stderr $count, "\r"  if ($count % 10000000 == 0);

I/O is expensive which is why the condition is there, to have it only happen rarely (otherwise it would dominate by far).  But the I/O is so insignificant here compared to the comparison.  So removing it gains us another 2.5 seconds.  Now it runs in 6 seconds on old hardware.  That's acceptable.  I'd code it in C if I really wanted more.

So I did have some additional fun with the problem.  Although, I am still curious if there is a way to wrangle that chaos to get an answer without brute force.  But it's not necessary.

⇧ **0** ⇩ (50% upvoted) · 💬 **7** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1rlb9g6/2017_day_5_in_review_a_maze_of_twisty_trampolines/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1rlb9g6>

---

**💬 Comments** (7 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 5, 2026, 11:54 UTC

One interesting approach that helped my runtime in my m4 solution - instead of storing a relative offset at every instruction (the way the input file presents it) I stored an absolute offset. In languages that represent numbers as strings, it is less effort to compute an increment of the next destination to use when an instruction is revisited than it is to compute an increment of the relative distance followed by a sum of the relative distance and current location.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rlb9g6/2017_day_5_in_review_a_maze_of_twisty_trampolines/o8rke8j/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o8rke8j)</sub>

---

**[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Mar 5, 2026, 08:20 UTC

For part two, since all numbers eventually become 2 or 3s, they can be resprented in binary (0 for 2, 1 for 3). Pre-calculating the jumps for blocks 16 wide, in a lookup table with 64K * 3 (for each of the possible entry points) speeds things up.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rlb9g6/2017_day_5_in_review_a_maze_of_twisty_trampolines/o8qwk8k/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o8qwk8k)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 5, 2026, 11:41 UTC
>
> Implementing this technique in m4 brought my runtime from 65s to 15s. Skipping by 5-8 jumps per iteration of the bulk processor was definitely worth the added complexity to memorize and track bulk visits. In my code, pre-populating a table of 64k patterns for entry offsets 0-2 while not storing any cache for offsets 3-15 took 3 seconds, while spending a bit more storage to just lazily memoize table lookups from any offset was less overall work, even if many of the higher offset entries were never reused later.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rlb9g6/2017_day_5_in_review_a_maze_of_twisty_trampolines/o8rird1/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o8rird1)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Mar 5, 2026, 09:46 UTC
>
> Yeah, tables could speed things up.  It wouldn't help my `dc` solution at all though... it'd probably make it much slower.  The only reason it runs in 1:40 instead of 4 minutes is because I hacked my copy of dc a bit.  It's the many accesses to an array of size 1000 that's the reason for that.  A huge lookup table will not help... you might get an order of magnitude less calls, but the weight of them will go up much more than that.
>
> Although, in testing this now, I've discovered that the latest dc has completely messed up `?`.  There was a reason I avoided it for over a decade (making my life miserable with passing input in as a file and having to add sentinels to mark lines)... it was one of the least standardized parts and in many systems it was completely broken.  GNU seemed to be stable with a version that sensible and useful... it was nice, it was allowing the parsing of input line by line.  It was beautiful, I started allowing it in my AoC solutions a few years ago (after initially not because of portability fears).  It's joined the broken dc club now... now it's going to be more important than ever to stress the dc version.  I'm glad I have my own version and version of dc-1.4.1 to test with... because /bin/dc is garbage right now.  (Sorry for the rant... I had to vent somewhere).
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rlb9g6/2017_day_5_in_review_a_maze_of_twisty_trampolines/o8r5nn5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o8r5nn5)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 5, 2026, 13:18 UTC

Another trick - you mention that none of the initial offsets jump before the beginning, and offsets only increase, so you don't have to bounds check the beginning. I took it one step further - the puzzle ends when jumping one past the last instruction (never any larger offset, since none of the initial offsets are larger than 3, and the last two jumps start negative). For a faster part 2, I turned my emulator into a six-instruction VM - jump negative, jump 0, jump 1, jump 2, jump 3, and halt, then appended one halt after the input file. Each instruction can then special case its own behavior, including rewriting which instruction to run the next time that address is visited. With fewer conditionals (now implicit by which instruction is being visited rather than explicit on every instruction), the code runs faster, and I no longer had to spend time on any bounds checking.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rlb9g6/2017_day_5_in_review_a_maze_of_twisty_trampolines/o8rwv9l/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o8rwv9l)</sub>

---

**[u/ray10k](https://www.reddit.com/user/ray10k/)** · Mar 5, 2026, 11:26 UTC

That title gave me a brief flashback to the maze section of the Synacor challenge. Little pat on his own back I guess.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rlb9g6/2017_day_5_in_review_a_maze_of_twisty_trampolines/o8rgx9j/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o8rgx9j)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 5, 2026, 12:25 UTC
>
> Maybe, but more likely both this and Synacor are paying homage to the older ADVENT colossal cave text game that first introduced the phrase into computer lore. https://en.wikipedia.org/wiki/Colossal_Cave_Adventure
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rlb9g6/2017_day_5_in_review_a_maze_of_twisty_trampolines/o8roocr/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o8roocr)</sub>
