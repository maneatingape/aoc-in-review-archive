# \[2018 Day 7\] In Review (The Sum of Its Parts)

`Other`

And so we arrive in [1018](https://en.wikipedia.org/wiki/1018).  Where we find ourselves helping the elves assemble the sleight (and conveniently enough, now have a translator for Ancient Nordic Elvish).

The input is a list of sentences, conveniently enough the only parts we want are single capital letters... also the only single letter words.  I naturally grabbed a line and turned it into a regex for that self-commenting approach, but it's been kept simple to get what you need from the line without regex.

And so basically we have a DAG (Directed Acyclic Graph) and want to do a topological sort.  Of course, DAGs typically describe a partial sort, and allow for many different valid answers, so we need a secondary rule (alphabetical) in order for the answer to be unique.  It also means that piping the input (minus the words) through `tsort` will give you a valid ordering for building, but its unlikely to be the answer.  Topological sorts have a number of ways to do them, but it's easy to roll something (DFS recursion or even just iterative scanning for the first letter with prerequisites complete) that will do this job instantly.  It's a common and interesting problem (toposorts are a common part of algorithms involving DAGs), but not a complicated thing to do.

Part 2, the tie breaking is done a little differently.  It's nice that the test case actually shows that it uses a different build order, because now we need to consider different build times and worker availability.  And so I just did a simple simulation on ticks... it's programmer efficient, as it's simple to get right the first time.  And it runs instantly, because the job is short with few parts and few workers.

⇧ **1** ⇩ (67% upvoted) · 💬 **1** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1serylg/2018_day_7_in_review_the_sum_of_its_parts/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1serylg>

---

**💬 Comments** (1 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 8, 2026, 10:54 UTC

Reading my git history, I got a 9x speedup (400ms down to 45ms in m4) on part 2 by changing the simulation to jump ahead to the next available completion time, rather than directly emulating one second per iteration.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1serylg/2018_day_7_in_review_the_sum_of_its_parts/oez0h18/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oez0h18)</sub>
