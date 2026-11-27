# \[2019 Day 3\] In Review (Crossed Wires)

`Other`

So with the successful gravity assist, we start into the pattern for this year.  Odd days are travelling in space, even days are visiting celestial objects.  Normally these days in space will have us working with the Intcode machine, but this time is the exception (we instead worked with the Intcode machine on day 2 when we were at the Moon).

Still, we are technically tasked with working with broken systems... tangled wires in the fuel management system.  We have two twisty wires, describes with relative directions on a grid, and need to find crossing spots.  For part 1, it's the closest to the origin, and for part 2, it's the one that's got the shortest combined length.

The input is two lines (wires), with relative directions, distances are typically in the hundreds (the first section of wire #2 in my input is the only one over a thousand, and on the other end, wire #1 has two of length 3 and wire #2 does have a single length 1).  Directions alternate between vertical and horizontal (although my solutions don't use that... if I do a solution in dc, it would probably use that... using stack manipulation to end with coordinates flipped between steps... but you do need to watch out for if the wires start on the same axis (like my input) or not (like the tests)).  Total length of the wires runs around 155k... so it's not so much that you can't just throw it in a hash or array and go step by step.  Unless, of course, you're on a very small machine (like say a C=64).

My initial solution for this one is a bit cute... I did it with no assumption on the number of wires.  I traced all the wires giving each a bit (iterating with `$bit <<= 1`).  I did it the simple way... hash table and stepping, ORing the bit into a mask (and for part 2, also tracking the first length with good ol' `//=`).  Then I grab all the points with all bits set, and get the results.  It's not fast, but it was quick to write, and will handle more than two wires.

Of course, you don't actually need to do that... you can just load the first wire into some structure and test the second wire against that.  And you can further go to doing it without a grid, just testing the lines for crossing (ie using geometry).  Which isn't hard because everything is orthogonal with the grid.

So I wrote a quick version of that for it.  It's still a bit of a mess, but it's much faster.  For the first wire, I load things into sorted lists for the vertical and horizontal lines (keeping track of the length to the start of the segment).  This brings in an interesting question, "Are there multiple horizontal/vertical lines on the same y/x value?".  And for the first wire in my input, there aren't.  But the second, has two horizontal lines at y=0 (the first line (which makes this extra interesting) and one in the middle (around length 80k).  So if I made the assumption that there weren't (and just stored one per index instead of a list), it would have worked as the input was given.  And would have worked (incorrectly) with the input with lines swapped (because those lines aren't in the solution... but one line would have been lost without a list).

However, I avoided that, by not assuming and just using lists (ie x/y => list of segments at that x/y).  And so we get a little work to do... ranges being tested against points to find the intersection.  We can also keep track of where we are in the lists of horizontal and vertical lines (this is why I sorted them)... because moving orthogonally only changes the other coordinate.  So the index we were at, is exactly where we're going to want to be next time we're doing another line in this axis.  If I had been doing it in C, I would probably have used doubly linked lists (with the list of options at a coordinate being singly linked)... and a pointer in each that walks back and forth.  In Perl isn't an index into a list that walks back and forth.  Sliding up/down and left/right like the positions of the wire we're tracing.  

So, overall, it's a simple puzzle that can be done simply.  But there is some additional stuff you can do.  That's always nice in early problems.

⇧ **3** ⇩ (100% upvoted) · 💬 **1** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1t2ievr/2019_day_3_in_review_crossed_wires/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1t2ievr>

---

**💬 Comments** (5 archived; Reddit counted 1) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 4, 2026, 20:29 UTC

My git comments on this are fun to read. My C solution just threw memory at the problem; yet my first attempt for part 2 got an answer too low response.  This change (plus its fallout in printf specifiers and so forth) got me the star, plus my git comment "size of the type matters; solution burns 1.6G of memory, oh well"

     #define LIMIT 20000
    -static unsigned short a[LIMIT*2][LIMIT*2];
    +static int a[LIMIT*2][LIMIT*2];

Not bad for solving the problem in 100ms runtime.  My initial m4 solution takes 1.0s by doing O(n\^2) shift($@) recursion; I hope to dramatically speed that up today by using more efficient iteration (ie. the same way I sped up parsing of Intcode problems from O(n\^2) to O(n)).  I also solved this one before 2016 day 1, which has a very similar orthogonal path-tracking puzzle where intersections by segments is going to be more efficient than tracking every point along the path.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t2ievr/2019_day_3_in_review_crossed_wires/ojxmysp/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ojxmysp)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 5, 2026, 03:33 UTC
>
> Sorting made a huge difference. Or rather, keeping two pairs of stacks of all line segments known so far, where the positive-side stack for an axis is inherently sorted in ascending order towards positive infinity away from the current x or y as entries are deeper into the stack, and the negative-side is in descending order in the other direction. For example, if I'm at x,y = 100,100, and encounter the segment R50, then I shuffle any entries on the positive-side vertical stack that are less than 150 to the negative-side vertical stack.  Instead of having to check a segment against all 150 vertical segments, I only have to check it against the segments whose x coordinates were encountered during that stack slide, before adding a y=100 entry to the positive-side horizontal stack.  Cuts my runtime on m4 from 350ms to a mere 60ms.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t2ievr/2019_day_3_in_review_crossed_wires/ojzsxri/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ojzsxri)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · May 6, 2026, 09:50 UTC
> >
> > Slightly differently, perhaps even less work but relies on a library array sort: https://www.reddit.com/r/adventofcode/comments/1t2ievr/2019_day_3_in_review_crossed_wires/ok7yao4/
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t2ievr/2019_day_3_in_review_crossed_wires/ok7zbci/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ok7zbci)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · May 6, 2026, 09:41 UTC

I already parsed segments into a list, but simply compared every pair. Now used your suggestion of sorting them first (I decided: only the vertical segments by x), and also only cross-compared which means horizontal segments of wire 1 with vertical segments of wire 2, and vice versa. Previously I also checked segments with the same orientation which MIGHT be useful (I didn't check if there were hits on that) but because orientation is always alternating for both wires, the extremes of overlap will still be caught this way.

With my convoluted timing measurement (1000 internal loops with parsing but without reading from disk, endless program starts to get a minimum) it now takes 8.64 µs on an Apple M4, 38.5 µs on a Raspberry Pi 5. https://github.com/ednl/adventofcode/blob/main/2019/03.c

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t2ievr/2019_day_3_in_review_crossed_wires/ok7yao4/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ok7yao4)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · May 6, 2026, 18:25 UTC

This one was fun, because it was equivalent to one third of my (extracurricular) exam in "Algorithms and Data Structures" back in 1982 or 83: Given a list of horizontal and vertical line segments, determine if/where any crossings/short circuits occurs.

In that exam this was supposed to be n VLSI line segments, and the exam text even stated that a passing grade required a solution which was faster than O(n\*n) (brute force). What I remember is that I had not attended any lectures, including the one where the professor had described the textbook algorithm.

Instead I spent more than half the allotted exam time inventing an algorithm which would work in O(n \* log n) and handed in my solution.

When I got back the results I got 2.5 on a 1.0 (best) to 6.0 (worst) scale so I asked for a meeting with the professor: That meeting lasted for about 90 minutes, by the end I had in fact proved to him that my algorithm was correct, and on average even had better constant terms than the textbook version. :-)

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t2ievr/2019_day_3_in_review_crossed_wires/okaslng/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_okaslng)</sub>
