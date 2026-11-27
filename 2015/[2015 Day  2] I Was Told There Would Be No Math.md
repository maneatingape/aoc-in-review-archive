# \[2015 day 2\] In Review

`Other`

Today we're tasked with helping the elves calculate how much paper and ribbon to order.  We also find out that the elves have a secret way to tie bows (which they'll never tell).

Input is numbers, but delimited by `x`s.  Most programming languages have some way to split/tokenize on a set character making that easy.

However, I find it useful to have a bit of code in your starter template that just finds all numbers in a line and throws them into an array... completely ignoring whatever whatever is between them.  This means that you've got loaded data to play with immediately.  But it trusts the input and doesn't express in the code much about what the input is.  You can always write something fancier later in cleanup.  Reversing the flow... you get to do the interesting bits right away, and the parsing later (when you have time).

The actual calculations are simple things... we've got rectangular prisms and we want areas, volumes, and perimeters.  Basic elementary school stuff.

There is one wrinkle to make things more interesting... both parts require knowing what the two smallest dimensions are (smallest face and smallest perimeter).  The easy (programmer efficient) way to do this is to just call sort... and it's futureproof for when 4D hyper-yachts get introduced.  But, staying in the 3D world, an interesting thing to note is that we don't need to know the order of the two smallest... or to put another way, what we need is to "bubble" the largest out.  That's right, this is a puzzle where we can think about Bubble Sort.  Because we only need one pass, which is two compares on three items... and we can easily just code those.  For those of us that do puzzles in more esoteric languages without sort built in, this is the sort of thing is useful.

Overall, a good day 2 puzzle.  It builds on basic tools that day 1 didn't cover: reading numbers, working with them, and accumulating results.  Helping to get beginners up to speed on things that are common in many puzzles.

Quick reminder:  This series is about discussion the old problems and looking back at them.  Not about presenting tutorials or solutions, there are other places for those.

⇧ **4** ⇩ (70% upvoted) · 💬 **6** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1q1ppes/2015_day_2_in_review/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1q1ppes>

---

**💬 Comments** (9 archived; Reddit counted 6) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 6, 2026, 17:16 UTC

>That's right, this is a puzzle where we can think about Bubble Sort.

Yep - I did the puzzle in m4, which lacks a native sort, and indeed got [faster performance](https://repo.or.cz/aoc_eblake.git/commitdiff/cbb94fcceb3a90ec391e81d747fdf0f95f090d7d) by adding a bubble sort when compared to my original solution.  Always fun when something you normally avoid due to big-O turns out to the right tool due to the small problem size.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q1ppes/2015_day_2_in_review/ny1fd7p/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ny1fd7p)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jan 7, 2026, 00:30 UTC
>
> Yeah, Bubble Sort has it's uses.  When we first learned Quick Sort in class, the teacher told us that, out in the wild, you're going see some implementations of this where Bubble Sort is applied when the lists get very small... because they found it got better performance that way.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q1ppes/2015_day_2_in_review/ny3zjbm/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ny3zjbm)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jan 7, 2026, 16:54 UTC

I re-opened my old Rust solution and simplified the calculations a bit by combining common factor multiplications, as well as doing the bubble style swaps to find the longest side: The result was that it ran in 67.7us.

To beat this I would have to write a much faster parser, maybe even taking advantage of the fact that in my input no package side needs 3 digits, which makes sense: Wrapping a 100+ foot package would require a \_lot\_ of wrapping paper. :-)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q1ppes/2015_day_2_in_review/ny88jbo/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ny88jbo)</sub>

---

**[u/0x14f](https://www.reddit.com/user/0x14f/)** · Jan 2, 2026, 09:10 UTC

\> This series is about discussion the old problems and looking back at them.

Do we need that ?

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q1ppes/2015_day_2_in_review/nx85m4j/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nx85m4j)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jan 2, 2026, 15:15 UTC
>
> Need?  We don't really need anything.  It's just been so long with so many problems that I feel like going through them to remind myself of what's there (lots of puzzles aren't too rememberable) and and give me an opportunity to look through what I did.  Maybe clean up some of my code, and see if there's any TODOs.
>
> And, I like doing puzzles, but also talking about puzzles and doing puzzles.
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q1ppes/2015_day_2_in_review/nx9j7st/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nx9j7st)</sub>
>
> > **[u/0x14f](https://www.reddit.com/user/0x14f/)** · Jan 2, 2026, 15:38 UTC
> >
> > Fair enough :)
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q1ppes/2015_day_2_in_review/nx9nuig/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nx9nuig)</sub>

> **[u/Marthurio](https://www.reddit.com/user/Marthurio/)** · Jan 2, 2026, 17:59 UTC
>
> I find this series quite enjoyable! I'm looking forward to the episodes about the MD5 puzzle and the one that I think has something to do with organic chemistry.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q1ppes/2015_day_2_in_review/nxahxfn/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nxahxfn)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jan 2, 2026, 08:18 UTC

Oh well, that's me told off. Bye.

<sub>⇧ **0** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q1ppes/2015_day_2_in_review/nx805dn/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nx805dn)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jan 2, 2026, 15:27 UTC
>
> Don't feel that way.  The reminder isn't aimed at anyone.  If you want to talk about algorithms and approaches that's fine (as is linking to solutions that you're talking about... I mentioned that in the first post).  
>
> I just wanted to make it clear (for anyone that didn't read the first big post) that I don't intend this to compete with megathreads and tutorials which have their own place and flairs.  People shouldn't come here expecting that information.  I'm not flairing it as such and don't intend to provide full details on everything myself.  These early problems are so simple, that discussing them is practically tutorializing them because there's not much there to talk about.  Later on, I'm goiing to get more glossy.  I don't intend to write big tutorials for the big problems... if I do, are want to post some old solutions, I'll be doing that separately.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q1ppes/2015_day_2_in_review/nx9ljq8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nx9ljq8)</sub>
