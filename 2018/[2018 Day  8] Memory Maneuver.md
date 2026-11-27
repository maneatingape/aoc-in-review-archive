# \[2018 Day 8\] In Review (Memory Maneuver)

`Other`

Today we're working on the DRM for our wrist device's navigation system.  And so we get a puzzle involving the reading of a "binary" format file.

Although, it's not really binary, as we get it as a string of numbers from 0 to 11.  The file format is a recursive structure with headers, children, and data.  I used to do file format support at a company, and have written a lot of binary file parsers.  So initially for this one, I fell back on that and did a full read in with verification into a tree with structures with labelled fields.  And then did additional recursive passes over that for each of the parts.

In cleaning things up, I refactored it, with a single recursive pass over the file for reading and summing, merging everything together.  It's not robust like the original, but it's a lot easier to see exactly what's being done.  That's typically what I prefer in AoC solutions now.

Some interesting things I found in my input file:

* 10 and 11 are only used for metadata sizes, which range from 2 to 11 (so you're guaranteed 2 items for your sum... which is good for folds)
* the number of children ranges from 0 to 7, but no node has exactly 2 (it seems to want to be an anti-binary tree)
* there are the same number of nodes with 0 and 1 children in my input
* the metadata is made up of digits from 1 to 9 (so you only have to worry about the index being too large for part 2, as there are no 0s... 0 is only ever used for number of children in the header)

⇧ **2** ⇩ (100% upvoted) · 💬 **1** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1sfkvyd/2018_day_8_in_review_memory_maneuver/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1sfkvyd>

---

**💬 Comments** (4 archived; Reddit counted 1) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 8, 2026, 14:26 UTC

I think this is another good one to look at as an exercise to do without recursive function calls. "Any recursive algorithm can be written iteratively" is one of the things you're likely to hear on a CompSci course and it's something I've taken for granted for decades without question. But until I recently spent the time taking some of the AoC puzzles that have a relatively natural recursive representation and re-writing them as while loops with an explicit stack, I didn't quite appreciate how much of a gap there can be between theory and practice here, and how much interesting nuance there is.

One of the biggest "oh, of course!" moments that was fully hammered home is that with a recursive call you're doing way more than just storing variables on the stack. Each recursive call also encodes both a place to resume execution from, and also a return value. You get neither of those for free when converting a recursive function call into a loop with a stack, so it then becomes an exercise in how to capture both of those concepts neatly in the code.

The pattern I've ended up re-using a fair few times on the 2015 and 2016 puzzles is to encode a state enum in the evaluation frame pushed onto the stack so that you can use a switch statement to lay the code out sequentially in sort-of the same order as the recursive function.

If you haven't tried it before, I'd recommend it, it's a great exercise in looking at things with fresh eyes.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sfkvyd/2018_day_8_in_review_memory_maneuver/of02762/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_of02762)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Apr 10, 2026, 08:48 UTC

Looking at my Rust code, it was quite short & sweet: Just two separate recursive functions for the two parts. Merging them would probably be more efficient but the current code is very readable.

... checking [u/maneatingape](https://www.reddit.com/user/maneatingape/) time: 24 us!

OK, so I'm leaving a \_lot\_ of performance on the table here since he is more than 5x faster. :-)

I will have to try to improve this before I can look at any code, I'll start with the generic parse::&lt;u8>() that collects a vec!

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sfkvyd/2018_day_8_in_review_memory_maneuver/ofchh9z/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ofchh9z)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Apr 10, 2026, 09:22 UTC
>
> I didn't find it too bad to put them together:
>
>     my $part1 = $datasum;  # sum of our data AND our childrens data
>     my $part2 = $datasum;  # sum of the children listed in data OR sum of data if no children
>
>     if (@children) {
>         $part1 += sum map {$_->[0]} @children;
>         $part2  = sum map {$_ <= @children and $children[$_ - 1][1]} @metadata;
>     }
>
>     return ([$part1, $part2]);
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sfkvyd/2018_day_8_in_review_memory_maneuver/ofcl5sd/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ofcl5sd)</sub>

> **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Apr 10, 2026, 09:40 UTC
>
> Thanks for reminding me to take a look at this solution...made a minor refactor using `get()` that cleans things up a bit and reduces the benchmark jitter.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sfkvyd/2018_day_8_in_review_memory_maneuver/ofcn6vv/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ofcn6vv)</sub>
