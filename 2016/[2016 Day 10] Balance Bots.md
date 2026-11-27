# \[2016 Day 10\] In Review (Balance Bots)

`Other`

Today we wander into a microchip factory.  Why does the Easter Bunny need a microchip factory?  And did I remember to take the junk mail in case I needed a diversion for the upper half of the room robots?

I look at this as just an implementation problems.  It's a simple enough task, where it's mostly just making decisions on how to model things and doing the job.

We've got robots that can carry two-chips, have a rule for where to put the low- and high-value ones (values are primes and unique), and some output bins.  Most of the time, a robot is going to need both chips in hand to know which is low and high (which is the same time we need to check for part one).  So we should start with distributing chips from those robots, and expect everything to cascade from there. 

And so I went with a simple job queue for my initial Perl solution.  When reading things in, you hand out the chips to robots, and if a robot gets two, it queues up.  The queue distributes the chips, which might cause other robots to get two chips and queue themselves.  Repeat until done.  In the case of the input, all the chips end up in output bins and they only have one chip each (it's given that bins 0, 1, 2 only end up with one in the description... so its not too much a stretch to assume that implies for all of them).  It's a simple model that works for many things, and fits well here.

How you represent the rules, bots, and outputs is another decision.  The rules are easy enough, they're just a pair of destinations.  But how you choose to represent the destinations is the question?  If you have structures, you can have a field to separate bots from outputs.  Or, if you don't (or don't want to), you could something like mark the output rules with negative numbers, so the rule is just a pair of numbers.  But both bots and outputs include a #0, so you'd need to shift one of them (ie outputs are `-number - 1`).  So for a quick Perl solution, I just represented the outputs as +1000, and the bots and outputs were in the same array.  By assuming that outputs never get a second chip (so will never attempt to split with a non-defined rule), the same code works for both.  

Smalltalk, though... arrays in it start at 1, not 0.  This encouraged not doing the same.  So I used a Dictionary... the keys of which are made from the input ('bot0' and 'output0').  Again, everything works the same for both if you assume that output bins never get two, but since I put the object stuff tucked away in a class, the queue jobs aren't the splits now, they're the individual deliveries.  Which is probably the natural way to do things, but my Perl solution just happened to turn out different because that probably felt right at the time.

This is overall a fairly relaxing problem for anyone that's worked in programming.  It is a Saturday problem... so beginners that haven't modeled anything would have extra time.  Although, they might well be spending the time on finishing day 9 (the Friday problem), because that problem I'd think would be the harder of the two.  This one, like other similar problems, can be done by just looping over everything and doing anything you find that can be done.  Keeping looping until finished.  Which is really just an inefficient job queue without the queue.

⇧ **4** ⇩ (75% upvoted) · 💬 **1** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1r0xau3/2016_day_10_in_review_balance_bots/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1r0xau3>

---

**💬 Comments** (1 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 10, 2026, 19:14 UTC

Two ways to approach this: forward: start a work queue with values; propagate values out to bots, and when bots get their second value from the workqueue, push two new bots/outputs to the workqueue (values and bots remember their children).  Or in reverse: for each destination bot or output, track what its source(s) are (bots and outputs remember their parents), then start the recursion at an output and chase back up the source links, while memoizing to avoid repeated computations, to get the right values.  No real difference in complexity, although your choice of language may be more amenable to one than the other.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r0xau3/2016_day_10_in_review_balance_bots/o4o069z/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o4o069z)</sub>
