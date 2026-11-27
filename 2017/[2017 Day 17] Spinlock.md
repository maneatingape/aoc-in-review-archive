# \[2017 Day 17\] In Review (Spinlock)

`Other`

Today we run into the dangers of busy waiting.  Apparently spinlocks create hurricanes in the cyber world.

So today we have a ring list problem where we're adding elements instead of subtracting them.  But that's similar, just reversed.  In fact, the test case of jumping by 3, for part 2, generates [OEIS A385327](https://oeis.org/A385327), "The numbers of people such that, in the variant of the Josephus problem in which three people are skipped and then one is eliminated, the first person is the last to be eliminated."   Yep, that sounds about right.

Not that I was thinking that at the time (and that OEIS entry is 2025).

So for part 1, I just built the list with Perl array splicing:

    foreach (1 .. 2017) {
        $pos = ($pos + $step) % @buff + 1;
        splice( @buff, $pos, 0, $_ );
    }

Nothing magic, the loop is small, the list is small.

Part 2 wants to go much further, but you don't need to track the list, only the last thing that gets inserted at position 1 (and this is where A385327 gets generated).  So I initially just did this alteration of the above:

    foreach (1 .. 50_000_000) {
        $pos = ($pos + $step) % $_ + 1;
        print "$_\n" if ($pos == 1);
    }

It takes a few seconds, but for getting an answer and submitting it quickly with little work, it's pretty optimal.  Programmer efficient.

I later optimized that so the script returned immediately, simply by calculating the number of jumps to wrap around with:

    my $jumps = ceil( ($i + 1 - $pos) / $step );
    $i += $jumps;
    $pos = ($pos + $jumps * $step + $jumps) % $i;

Ceiling because we want to go just over the edge.  The important thing is that we never go two jumps over the edge (it's better to come up short and have to do another jump)... we just need to see what the first position on a wrap around is.  We don't anything else.   The end result is that this version of the script spends almost all it's time outputting the sequence (I/O is expensive).  Because I still want to see it.

This is a 2017 problem were I did do a Smalltalk version.  But it's just a transcode of the above.  Part 1 has the added problem of Smalltalk having 1-based array indexing (something that I've gotten very used to dealing with).  Part 2, does not have that problem... the array is virtual so Smalltalk gets to pretend it has 0-based array indexing.

⇧ **2** ⇩ (100% upvoted) · 💬 **3** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1rvxzbp/2017_day_17_in_review_spinlock/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1rvxzbp>

---

**💬 Comments** (4 archived; Reddit counted 3) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Mar 17, 2026, 09:21 UTC

I kinda missed not having a Josephus flavoured problem this year. It's one of the archetypes where the C and C++ programmers can step forward, move the Python programmers gently to one side and say "don't worry folks, this is pointers, we got this."

Of course then the mathematicians show up and drop a closed form solution, but that's just what mathematicians do. :)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rvxzbp/2017_day_17_in_review_spinlock/oawg4xs/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oawg4xs)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 17, 2026, 10:43 UTC

The programmer-efficient solution to part 1 either does O(n) work per splice to shuffle all later array entries to a new index, or O(1) work to update links if you used a linked list (but then you have random-access pointer chasing slowing you down compared to in-order array access). But a faster solution is possible - keep an array that remembers the index where an insertion originally occurs (O(1) to track this, and no random-access penalty). Then after you determine the index where 2017 was inserted, walk backwards to find the last number also inserted in that same eventual destination; subtracting 1 from the goal you are trying to match for the intermediate numbers that were! inserted at a spot lower than the current goal value to account for a number's current position changing from its insertion position when larger numbers were later inserted at the front of the list.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rvxzbp/2017_day_17_in_review_spinlock/oawp8dv/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oawp8dv)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · May 27, 2026, 20:04 UTC
>
> Just got around to porting this one over to my Pico framework and I stole both your idea here for part A and [u/musifter](https://www.reddit.com/user/musifter/)'s idea for performing N jumps at a time for part B. Thanks both!
>
> Unsure what the runtime will be on the Pico yet, but I'm getting \~35us for part A and \~45us for part B on my laptop, so it should be decent.
>
> Rough back-of-envelope calculations suggested it would have been a minimum of \~3.2s for 50,000,000 calls to %, so it definitely needed something.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rvxzbp/2017_day_17_in_review_spinlock/oo8mcie/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oo8mcie)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Mar 17, 2026, 22:23 UTC

I have used many alternatives on these types of problems, one of the more efficient ones starts with storing the original members in cache-line-sized blocks that also remember how many remains so that stepping forward can be more efficient. When the average fill factor drops below some threshold, repack and go on.

My Rust code contains an unfinished skip list version as well.

Being a perl programmer I have of course used splice() in both directions. :-)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rvxzbp/2017_day_17_in_review_spinlock/ob0k98t/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ob0k98t)</sub>
