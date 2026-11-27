# \[2018 Day 24\] In Review (Immune System Simulator 20XX)

`Other`

Having rescued the reindeer from the cave, we're now tasked with again doing reindeer medicine.  Although this time it's a turn based battle simulation.

Clearly this is the return of RPG simulation from 2015 (as hinted in the title).  But this does have some similarity to day 15 here as well, with the goblin fight.  But there it was more of a roguelike thing with a 2D map.  Which adds a lot of chaos with movement changing relative positions.  Here that's removed and it's just an abstract battle between armies.  It's still done in turns with phases.  And paying attention to all the rules and understanding them is very important, because a mistake is still going to be a pain to track down.  So you want to get things right the first time.  I can see that careful approach in my code, as there are comments describing each step (sometimes each line).  A sign that I took notes, laid it out like pseudocode, turned them into comments, and the filled in the blanks.

The input is in the format of English sentences to parse.  I did my usual thing of grabbing a line and turning it into a regex to grab the key parts.  There is one important quirk, in that not all the armies have a section on weaknesses and immunities.  But that section is complicated in itself, so I captured it with `hit points (.+)?with an attack`... if that gets defined, then I take that and do a separate parse on it.

And the parts are very much like the earlier fight simulation... the first part you find out how bad you're losing and the second part is finding out the minimum you need to boost things to win.  Which meant for part 2, wrapping the simulation up in a function I could call.  And although the test case requires a boost of 1570... my input only needed 28.  So it's not surprising that I never did anything more fancy than just trying values starting at 1 until I succeeded.  Even the 1570 iterations for part 1 is really fast.  It's not a simulation that takes long to run.  If it was and the numbers were bigger, then maybe I'd have moved on to doing at least a binary search.  It's just that they were so cheap I never bothered.

⇧ **1** ⇩ (67% upvoted) · 💬 **5** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1sucyll/2018_day_24_in_review_immune_system_simulator_20xx/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1sucyll>

---

**💬 Comments** (5 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 24, 2026, 11:38 UTC

This one has runtimes that are rather dependant on the input.  I shaved a bit of time on my part 2 answer by skipping low boosts and only starting from boosts that came within a ratio of 2 for even being plausible - https://github.com/maneatingape/advent-of-code-rust/pull/58 captures that sentiment in Rust.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sucyll/2018_day_24_in_review_immune_system_simulator_20xx/ohztxs1/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohztxs1)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Apr 25, 2026, 11:14 UTC
>
> A boost of 42 still wouldn't too bad... it might have made be consider doing something better.  But the fact that you have an example of a non-monotonic input is much more concerning.  If I had that file, I'd probably just go back to scanning one-by-one.  
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sucyll/2018_day_24_in_review_immune_system_simulator_20xx/oi6h661/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oi6h661)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Apr 24, 2026, 20:22 UTC

My Rust code here was possibly the first time I used the regex crate, which is kind of strange since I started by solving almost all the puzzles in Perl!

I simplified the parsing a bit by having separate regex'es for the army, immune and weak parts, the rest was just following the rules as laid down.

For part2 I simply doubled the boost (from the 1 start)  until it was high enough, then a binary search between that value and the previous. With my part2 result being over 4000 that required 11 or 12 doublings then almost as many halvings to lock down the answer.

Doing as [u/e\_blake](https://www.reddit.com/user/e_blake/) and start at something like 256 would need maximum 8 rounds of the answer was below, while saving 8 rounds for my actual input.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sucyll/2018_day_24_in_review_immune_system_simulator_20xx/oi2ukm5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oi2ukm5)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 25, 2026, 00:02 UTC
>
> A binary search doesn't always work. The rules of combat mean some effective levels result in a draw rather than either side winning, and even if you only look at non-draw results, the resulting score does not change monotonically (because the change in levels sometimes changes the attack ordering)
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sucyll/2018_day_24_in_review_immune_system_simulator_20xx/oi3zauc/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oi3zauc)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Apr 25, 2026, 05:17 UTC
> >
> > Thanks, I never noticed the second of those possibilities, assuming it would work like the other recent RPG style puzzle. I'll revert my code to keep it general!
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sucyll/2018_day_24_in_review_immune_system_simulator_20xx/oi5cvk3/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oi5cvk3)</sub>
