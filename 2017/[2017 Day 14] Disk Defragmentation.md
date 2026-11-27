# \[2017 Day 14\] In Review (Disk Defragmentation)

`Other`

Today we get involved with disk defragmentation.  With a link to a video of Window 95 doing disk defragmentation.  For those that miss watching that.

And we finally get to use our knot hash what we wrote on day 10.  As a PRNG for a 2D grid.  Part 1 wants a bit count of the grid.  And looking to see which method I chose, I find that I used yet another way... this time I went with a table.  In calculating the hash we get 8-bit bytes, and so I  look up the number for the top and bottom nibbles and adds them together.  Simple and quick.

The job for part 2 sounds familiar. it sounds much like want we did on day 12 (just with the graph represented with a grid)... and sure enough I did flood fill to remove each region.  Could more efficient things be done, perhaps with bit operations?  Probably.  But this isn't the bottleneck on the question by far.  If I was going to improve it, 95% of the time is spent on doing the hash.  Because with 128 hashes, things start adding up.  But only start, as it's still only half a second on old hardware.  Which is why that never really looked further for improvement.

A nice little problem that puts together some stuff from the previous few days.

⇧ **2** ⇩ (75% upvoted) · 💬 **3** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1rtfc7h/2017_day_14_in_review_disk_defragmentation/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1rtfc7h>

---

**💬 Comments** (6 archived; Reddit counted 3) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 14, 2026, 10:04 UTC

This puzzle was very fun to me because I could apply my [p5*js](https://p5js.org) skills newly acquired during the first covid wave to make a nice visualisation: https://ednl.github.io/defrag/

<sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rtfc7h/2017_day_14_in_review_disk_defragmentation/oadml7o/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oadml7o)</sub>

---

**[u/Boojum](https://www.reddit.com/user/Boojum/)** · Mar 14, 2026, 10:07 UTC

I'd forgot about this one being one of the only ones outside of IntCode to actually rely on having implemented something from a previous day.

Also interesting as I look at this again is that the examples for both parts aren't simplified or reduced at all compared to the full problem.  They're essentially the full problem and solution, just for a different input.

Both the reliance on the a previous day and the fully-scale examples are pretty rare for AoC!

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rtfc7h/2017_day_14_in_review_disk_defragmentation/oadmuai/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oadmuai)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 14, 2026, 10:28 UTC
>
> Something else potentially relying on a previous day was the md5 series. But to most it was probably just another library function.
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rtfc7h/2017_day_14_in_review_disk_defragmentation/oadp3hk/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oadp3hk)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 16, 2026, 20:09 UTC

m4 is one of the weird languages that does not have native conversion from characters to or from ASCII - I have to hard-code a translation table myself (or rather, the subset of ASCII I actually care about for a given puzzle). This day is not quite like day 10 - that one only had me encode comma and digits, while this one had digits but not comma, but I had to add code for hyphen and lowercase letters, so not quite straight reuse, even though the two days share a lot.  Interestingly, while it appears that other puzzles with solutions involving letters accept case-insensitive answers for the star, the knot hash is definitely case-sensitive and you will not get the star if you use the upper-case ASCII encodings.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rtfc7h/2017_day_14_in_review_disk_defragmentation/oat58y1/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oat58y1)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Mar 17, 2026, 04:37 UTC
>
> `dc` for all it's lack of string processing, it does have the ability to take the low byte of a number and convert it into a one character string and put that on the stack.  But you really can't do much with that, it's not like comparisons work on strings, or you can concatenate.  All can really do with a string is print it or execute it (which would just be a 1-character command).
>
> There is also a separate command to print a number as a character stream (that doesn't return it).  That command will break the number up based on the system's uchar size.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rtfc7h/2017_day_14_in_review_disk_defragmentation/oavm015/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oavm015)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Mar 16, 2026, 23:27 UTC

I reused day 10 here, with no attempt to speed up the byte sub array reverse, and it still ran in 3.3 milliseconds.
I intend to try to load and swap 4 byte chunks and see how much of a difference that makes...

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rtfc7h/2017_day_14_in_review_disk_defragmentation/oau7yul/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oau7yul)</sub>
