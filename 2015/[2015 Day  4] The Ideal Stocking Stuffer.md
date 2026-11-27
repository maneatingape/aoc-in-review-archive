# \[2015 Day #4) In Review

`Other`

Today we find that Santa was into crypto mining in 2015 of AdventCoins for the boys and girls that asked for those (it must be hard for Santa having to deal with new and weird requests).  I hadn't remembered that detail.

Probably because there isn't much to this puzzle.  The use of MD5 puts a limitation that benefits languages with an implementation of that hash.  Otherwise, you're looking it up and coding it yourself.  I did work with MD5 code once (I remember it as not too long or complicated).  I was looking for a way to automate accessing a website, and it had a Javascript implementation of MD5.  A buggy implementation.  That I figured out what the bug was (things getting truncated).  This would be in the 90s, so it would still be considered at least somewhat cryptographic.  But it's old now, and many vulnerabilities will have been found.

I don't know if the vulnerabilities can do much to shortcut this puzzle though.  I just brute forced at the time and never looked back.

I do understand the idea behind using MD5 in these early problems.  Sometimes you want a pseudo-random stream of data for a problem.  Different languages and systems use different PRNGs.  You need to get everyone onto the same one.  Later we see puzzles that give us one to implement.  And in 2019, with Intcode, the input can include a generator for large amounts of "opaque" data, allowing for puzzles that can't be done with just a simple input.  But also providing the opportunities for solutions that reverse engineer or hack the system.  Good fun all around.

I don't hate this puzzle (I suppose it teaches beginners how to use libraries), but I liked the later approaches better.  Procedural generation can make for interesting puzzles, but it also complicates designing them.

⇧ **0** ⇩ (38% upvoted) · 💬 **0** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1q3h1la/2015_day_4_in_review/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1q3h1la>

---

**💬 Comments** (6 archived; Reddit counted 0) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 6, 2026, 17:53 UTC

>The use of MD5 puts a limitation that benefits languages with an implementation of that hash. Otherwise, you're looking it up and coding it yourself.

This. When I originally solved it in [bash](https://repo.or.cz/aoc_eblake.git/blob/HEAD:/2015/advent4.sh), the cost of forking an md5sum invocation on every iteration was noticeable, although I didn't document my runtime.  But when I solved it in m4, originally by forking out to the shell on every iteration, I recorded that it took over 20 minutes for part 1, and over 583 minutes for part 2.  I then open-coded an implementation of MD5 in m4  (in part because I wanted to reuse the same code in the two 2016 MD5 puzzles, which are even slower) by transpiling from a C version found by googling, which cut part 1 down to 5 minutes.  A big source of the pain in m4 is that EVERY math operation is being done by converting from a string in decimal into the bits for performing the math and then back into decimal for the output string, which is so much slower than other languages where numeric types are first-class citizens.  On the other hand, the fact that m4 was so slow at math on this puzzle later led me to write a patch to make [eval faster in m4](https://cgit.git.savannah.gnu.org/cgit/m4.git/commit/?h=branch-1.4&id=e3c4d07c56c0f85ef998067b59191c17c2188ab8) (nothing like improving your programming language just to improve your Advent of Code execution time!).

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q3h1la/2015_day_4_in_review/ny1nebi/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ny1nebi)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jan 7, 2026, 00:16 UTC · edited Jan 7, 2026, 02:03 UTC
>
> Yes, I've also hacked my local copies of GNU dc and Smalltalk to boost performance.  I've never released either though.  This is what open source is for.  
>
> The Smalltalk one, I went in there looking to improve its update it's ideas about memory preciousness from the turn of the century.  I didn't find much that could be done wihtout major changes (just a constant I could boost a bit here and there), but I also found a way to control things a bit that was accessable from scripts (for a tiny benefit sometimes).
>
> For dc, I went in looking after trying one solution that required a large array.  Every system had it's own dc implementation, and was happy for a dc that didn't have static sized arrays of 2000.  GNU dc went for sparse arrays... nice.  Except, the writer was really lazy and used link lists (good for the casual use dc normally gets).  I quickly turned that linked list into a skip list... an easy enough change that wasn't going to wreck things.  It made my life with using dc a lot better, but it was quick code by someone not familiar with the conventions of the project, and it's still not a really nice hash table.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q3h1la/2015_day_4_in_review/ny3wyui/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ny3wyui)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jan 7, 2026, 00:15 UTC

The main vulnerability of md5 is a collision attack. That has been shown to work in practice and has been exploited in the wild. There is a theoretical [preimage attack](https://en.wikipedia.org/wiki/Preimage_attack) vulnerability but it seems that that is still too hard to exploit in practice. I don't know if partial hash matches, which is what the puzzle asks, are easier to find. I haven't seen anyone solving this puzzle other than just trying every possibility.

I wrote my own md5 function in C from the Wikipedia example code (modified to be less general because the message is always short). Not a multi-threaded md5, but this problem lent itself well to searching from different starting points, so that's what I did, with one central `atomic_bool found = false;`. If there are 2 cores, the step size is 2 and thread 1 starts at 1, thread 2 starts at 2. Depends on your input but for me it runs in 170 ms on an Apple M4, or 533 ms on a Raspberry Pi 5.

https://github.com/ednl/adventofcode/blob/main/2015/04.c

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q3h1la/2015_day_4_in_review/ny3wm6e/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ny3wm6e)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Jan 7, 2026, 00:51 UTC
>
> I am not sure this puzzle would meet the (later?) guarantee of "solvable in less than 10 seconds on 10 year old hardware". Intel Core wasn't released until 2006 so you'd have to do it on a Pentium, or an Athlon 64!
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q3h1la/2015_day_4_in_review/ny43q3l/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ny43q3l)</sub>
>
> > **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jan 7, 2026, 01:41 UTC
> >
> > Well, I can say right now that my old hardware (that I like to test things against) is 2009 (45nm, i5).  The simple brute force in Perl there takes 5.5 seconds (Smalltalk... quick enough for part 1, for part 2 you might as well go put the kettle on and take a break, it's going to be like 6 minutes).  The current standard on the about page is now "15 seconds on 10 year-old hardware".  I remember that the computer club at University did have a dual processor Pentium around 2000.  So multithreading the search would be possible (it'd be interesting if someone still had hardware from then to actually test).  
> >
> > At University, you can have access to a lot of machines... a friend did a Monte Carlo Reversi program on an entire lab's worth of machines, no heuristics or fancy pruning, just as much parallel wandering of the game tree as he could get in a time limit, and a bit of stats.  Reversi is well suited to this because it has a definite bottom to the tree.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q3h1la/2015_day_4_in_review/ny4cuwj/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ny4cuwj)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jan 7, 2026, 07:48 UTC
> > >
> > > Oh, 15 seconds, right; I misremembered. That was probably always it, but I don't know if it was there from the beginning.
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q3h1la/2015_day_4_in_review/ny5wbqz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ny5wbqz)</sub>
