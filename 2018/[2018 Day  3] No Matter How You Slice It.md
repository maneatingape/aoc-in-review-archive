# \[2018 Day 3\] In Review (No Matter How You Slice It)

`Other`

Now that we've helped the Elves find the right box to get the fabric, we need to help them cut the fabric.  (When I saw "WAS IT YOU" in the mouseover text, my first thought was "IT WAS YOU!"... in Serge the Seal's voice from *Aaagh! It's The Mr Hell Show!*.  There's something I haven't thought about in a long time.  The fact that we're doing clothing as well... now I'm wondering if the chimney-squeeze suit will involve Saskatchewan seal skin bindings.)

And so we get a combining rectangles problem.  There's no toggling or moving them around... it's just a list of rectangles and we want to detect overlaps.  And my initial Perl solution was to just brute force things. For part 1, I started with incrementing a hash table at the coordinates, then I just:

    print "Squares that overlap: ", scalar( grep {$_ > 1} values %fabric ), "\n";

I also printed out the maximum value, which was 8 overlaps of at least one region.

When part 2 came along, I left that behind... switched to a 2D array with two passes.  Used `$overlaps += ($fabric[$x][$y]++ == 1);` to get part 1 back in during the first pass.  Second pass just checks each rectangle (and aborts out early if a grid point is > 1).  Doing 2 passes like this at least doesn't increase the order (just doubles the constant), and switching to arrays made things a lot faster.  But it's still brute force.

So I did a sweepline approach version.  Initially I only did it for part 2, but coming back to it now, I did part 1 too.  I find it kind of interesting that for the brute force, part 2 is a little harder than part 1, but for the sweepline, it's actually the reverse.  It's just simpler in concept to detect a single non-overlapping rectangle that way... when you get to the start of rectangle in the sweep, you check for it intersecting any active rectangles (and remove from possibility if they do).  If a rectangle ever gets to it's end and is still a possibility, you've got it.  With part 1, though, you do need to track the overlaps and progressively calculate their areas as the sweep jumps down to the next horizontal edge.  One thing I did do was have the end edges put in the priority queue at `y - .5`, because many rectangle edges, of both types, can happen on the same line in the input, and I want the ends to be done before starts, because that's the exclusive end of the interval (so we're actually on the next line when the event runs, updating for the end of the rectangle on the previous).  Despite the little bits of complexity to think about, the code for part 1 actually ended up short and sweet in the end.

It didn't actually provide any real performance boost over the brute force, though... the scale of the grid and the input is so small that the extra overhead involved for the sweep counts.  If the input was bigger, it would start to benefit.

⇧ **2** ⇩ (75% upvoted) · 💬 **3** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1sb5xf7/2018_day_3_in_review_no_matter_how_you_slice_it/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1sb5xf7>

---

**💬 Comments** (4 archived; Reddit counted 3) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 3, 2026, 10:21 UTC

Flashbacks to 2015 day 6. Both days had operations on a grid of 1 million - but 2016 had only 300 ops that (re)visit roughly 22 million pixels dependent on ordering due to toggles and saturating subtract, while today has closer to 1500 ops but only 460k visits and a result that is independent of reordering ops. Brute force is much more palatable today, but a scan line sweep is still essential in a memory-constrained setup that can't do a full million grid points.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sb5xf7/2018_day_3_in_review_no_matter_how_you_slice_it/oe1oyuk/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oe1oyuk)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Apr 3, 2026, 11:10 UTC

I imagine you could speed up the brute force approach by not checking if every byte of the grid is 1 (a byte per cell is enough, or even 3 bits; most overlap for my input was 7) but instead checking if every full 8 bytes is 0x0101010101010101ULL. However, unaligned memory access is undefined behaviour. (I'm sure it works on most modern architectures, I have used it before.) Also, most rectangles aren't that big and it takes quite a bit of admin overhead to split them. Also also, which rectangle you find is the luck of the draw; could be number 1, could be number 1289. In conclusion, I haven't tried it because it seemed like a lot of work for little if any gain, and "cheating" for relying on UB.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sb5xf7/2018_day_3_in_review_no_matter_how_you_slice_it/oe1v6hs/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oe1v6hs)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Apr 3, 2026, 13:36 UTC
>
> Or even 2 bits: 0, 1, many. But that would require extra logic in the first pass to avoid 2-bit overflow.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sb5xf7/2018_day_3_in_review_no_matter_how_you_slice_it/oe2iva2/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oe2iva2)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Apr 4, 2026, 21:32 UTC
> >
> > Use bitslice ops? Like the GoL puzzle, but limited to just 0,1,2,3
> >
> > Adding x to hi:lo with saturation
> >
> > hi |= x&lo
> >
> > lo \^= x
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sb5xf7/2018_day_3_in_review_no_matter_how_you_slice_it/oebrk21/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oebrk21)</sub>
