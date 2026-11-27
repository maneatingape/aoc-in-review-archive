# \[2017 Day 2\] In Review (Corruption Checksum)

`Other`

Today's task has us repairing corruption in a spreadsheet by calculating a checksum.

The input is a grid of numbers... which are tab delimited.  The description describes them as apparently-random, and they have a good spread from 2-digits to the mid-4000s.  Running the input through `factor` shows some primes to some very composite numbers.  Looks like a good mix.

The task is strictly row based (none of this "doing things in columns" like 2016).  For part 1, we just want to get the difference between the largest and smallest value in each row.  Which can be done in O(n) with a single pass with a little state machine if you want.  Which is what I did to start.

But then part 2 comes along and wants us to find the single pair in each row where one number divides another (so not so random after all).  That's a job where you're looking for a single needle in a haystack, and there's not really good simple ways of marking partial work to keep around to help.  After all, knowing that there's numbers with a factor of 2 and 3 in the list doesn't mean there was a 6.  So you'd pretty much need to potentially compare everything, and so I went to doing a double loop with simple optimizations to find try to find the needle earlier.

First up, sort the list so I know which of a pair is the larger (for doing div and mod) so I only need to focus only on half the options.  The other thing I see in my solution... I iterated through the numerators from largest to small, and the denominators from small to large.  The idea being that that should push cases where things are too close together (a/b < 2) further down the order.  How effective is it... well, I went and did some testing (counting the loops):

    No abort, checking over all cases:      1920
    Both iterating in increasing order:      723
    Both iterating in decreasing order:      617
    Numerator down, denominator up:          505

So, my intuitions were right... you want to start with the numerator big (because the bigger numbers will have more chance of being that).  And you want to start the denominator from the small end.  I suppose I could have added a check for when a/b < 2 to stop when that gets too get close.  But then data set is small... simple is probably going to be better.  Getting too fancy might cost you more than you gain.  Just changing the direction of the loops isn't a real addition, unlike adding an `if`.  Plus, by sorting, we get part 1 back for free for that version (`$cksum1 += $row[0] - $row[-1]`).  I was trying to avoid doing something cheesy like that at first... but they keep pulling me back in.

⇧ **1** ⇩ (60% upvoted) · 💬 **9** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1rilz3x/2017_day_2_in_review_corruption_checksum/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1rilz3x>

---

**💬 Comments** (11 archived; Reddit counted 9) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 2, 2026, 10:07 UTC

Good analysis that would have been useful with long and/or many rows :) I didn't really optimise and already had to break out the nanosecond counter to time the whole program (minus reading/parsing). Function for part 2:

    for (int i = 0; i < COLS - 1; ++i)
        for (int j = i + 1; j < COLS; ++j) {
            if (row[i] % row[j] == 0) return row[i] / row[j];
            if (row[j] % row[i] == 0) return row[j] / row[i];
        }

I assume those two statements get pipelined in parallel on fancier processors. In any case, this was a little faster than separating them with an if(a&lt;b)...else...

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rilz3x/2017_day_2_in_review_corruption_checksum/o87f65x/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o87f65x)</sub>

---

**[u/Boojum](https://www.reddit.com/user/Boojum/)** · Mar 2, 2026, 08:43 UTC

At least in my input, there were only 16 values in each line.  It didn't seem worth trying to optimize or avoid the simple O(n<sup>2)</sup> algorithm when n<sup>2</sup> = 256.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rilz3x/2017_day_2_in_review_corruption_checksum/o876m7w/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o876m7w)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Mar 2, 2026, 08:57 UTC
>
> Looking back at my solution I didn't even bother breaking out of the loop when I found the target pair, and to be fair it almost certainly would have taken me more time to type "break;" than it would have saved in runtime :)
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rilz3x/2017_day_2_in_review_corruption_checksum/o8784pt/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o8784pt)</sub>
>
> > **[u/Boojum](https://www.reddit.com/user/Boojum/)** · Mar 2, 2026, 09:27 UTC
> >
> > Hah!  Same!
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rilz3x/2017_day_2_in_review_corruption_checksum/o87b1qk/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o87b1qk)</sub>
>
> > **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Mar 2, 2026, 23:40 UTC
> >
> > Remember, you're digitized here... typing "break;" would only take maybe 10 nanoseconds. :)
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rilz3x/2017_day_2_in_review_corruption_checksum/o8bjdgh/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o8bjdgh)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Mar 4, 2026, 08:41 UTC
> >
> > If you look at my code above, you'll see that I just broke out of the inner loop so I didn't really save any time!
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rilz3x/2017_day_2_in_review_corruption_checksum/o8kadd7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o8kadd7)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 2, 2026, 13:50 UTC

m4 lacks a native sort; the easiest sort is O(n\^2) but then I'm not saving any time over just doing O(n\^2) comparisons.  Implementing an O(n log n) sort is possible, but adds more overhead than what gets saved by being able to short-circuit during the O(n\^2) comparisons.  Where I got the most savings in m4 was not by sorting, but by being smarter about how to do my pairwise comparisons: it's always worth remembering to do triangular iteration (still quadratic, but a=0..14 x b=a+1..15 and considering both a/b and b/a is only 120 pairs, while a=0..15 x b=0..15 is 256 pairs); and in turn, at least in m4, a single giant eval over 120 `+(a/b)*!(a%b)+(b/a)*!(b%a)` terms crammed into a single expression was faster than 120 separate eval per pairing.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rilz3x/2017_day_2_in_review_corruption_checksum/o888jpn/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o888jpn)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Mar 2, 2026, 23:38 UTC
>
> Yeah, dc lacks a native sort too.  And the easiest sort would be a form of bubble sort between two stacks (it's pretty simple actually, I have done it when needed).
>
> I didn't do it for a dc solution here though... just duplicate the items for a comparison, then conditionally call a macro that just does `r` to rotate the original items to make sure that they're in the right order.  Then divmod `~` to get both the mod and div ready in 1 character, without needing to copy two items on the stack... that's 6 characters.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rilz3x/2017_day_2_in_review_corruption_checksum/o8bj363/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o8bj363)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Mar 2, 2026, 20:20 UTC

I think we all wrote more or less the same solution here!

    let mut
    nums
    :Vec<u32> = li.split("\t").map(|x|  u32::from_str_radix(x,10).unwrap()).collect();
    nums
    .
    sort
    ();
    p1
     
    +=
     
    nums
    [
    nums
    .len()-1]-
    nums
    [0];
    for a in 1..
    nums
    .len() {
      for b in 0..a {
        if
    nums
    [a] %
    nums
    [b] == 0 {

    p2
     
    +=
     
    nums
    [a] /
    nums
    [b];
          break;
        }
      }
    }

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rilz3x/2017_day_2_in_review_corruption_checksum/o8afx32/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o8afx32)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 3, 2026, 02:10 UTC
>
> I bet most people didn't sort, like we were discussing.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rilz3x/2017_day_2_in_review_corruption_checksum/o8c99tm/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o8c99tm)</sub>
>
> > **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Mar 3, 2026, 06:02 UTC
> >
> > A lot of people might have sorted for part 1.  It is an easy way to get the min and max.  With the sort already there, why not use it?
> >
> > <sub>⇧ **0** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rilz3x/2017_day_2_in_review_corruption_checksum/o8d7nac/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o8d7nac)</sub>
