# \[2018 Day 17\] In Review (Reservoir Research)

`Other`

And we land in the year [18](https://en.wikipedia.org/wiki/AD_18), just before the North Pole base constructed.  The Elves have a little problem with acquiring liquid water in the desert Artic environment, so we need to make a well.

Which leads to a little water simulation to do.  We're given a list of clay veins (horizontal and vertical line segments) that form various container shapes under ground (lots of U-shapes, some lopsided, some nested, some are enclosed rectangles).  A spring produces water and it flows down, across, into, up, and over, and eventually off the lower y-bound (not explicitly given... you need to find it).  The bounding box for my input is a rectangle of about 650k square meter tiles.  And if you take things from (0,0) it's about double that.  So, since it wasn't too big, I just went with a 2D array.

For simulating the water physics, I went with a pair of mutually recursive functions.  Because I thought that would be kind of cool (and it does go just deep enough to trigger Perl's deep recursion warnings, so it is probably the first problem I turned them off for).  One does dripping down and the other does spreading across... and they call each other back and forth as appropriate.  The spread function has most of the complexity because it has the job of scanning both left and right to see if the area is contained.  Basically, if it runs into a clay wall going one way (without falling through a sand hole), it marks that direction as walled.  Once we know the full spread and how its contained, then we fill with the appropriate character (I used `^` instead of `|` for vertical flowing... but if both flags are set, then it's `~` still water).  By having a `make_wet` function that takes the character for the type of water, I centralize all the checks and counting for the parts into one spot (which is the only spot allowed to change anything). 

This is one of the puzzles I remember well.  It was a fun one, and the code came out well.

⇧ **1** ⇩ (100% upvoted) · 💬 **0** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1snwiyx/2018_day_17_in_review_reservoir_research/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1snwiyx>

---

**💬 Comments** (7 archived; Reddit counted 0) · Sort by: **Top**

---

**[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Apr 17, 2026, 10:11 UTC

This is one of my all time favorite puzzles! Loads of fun to solve and lends itself really well for visualizations.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1snwiyx/2018_day_17_in_review_reservoir_research/ogooir2/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ogooir2)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 17, 2026, 10:35 UTC

The inputs are nicer than they have to be - I came up with this sample input that demonstrates a corner case that my solution doesn't (yet) handle. Maneatingape just recently fixed his implementation to handle it (while [fixing a related bug](https://github.com/maneatingape/advent-of-code-rust/commit/43d9a6ea8e773e1dd223d77775f32200e140cd46) that did trip on my input file but not his).

    x=500, y=2..3
x=501, y=5..6
y=7, x=501..502
x=504, y=1..6
y=9, x=503..504

It should produce &#8203;<details><summary>Spoiler</summary>31 and 0</details>as a demonstration of a sand hole encountered while spreading along clay.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1snwiyx/2018_day_17_in_review_reservoir_research/ogork3s/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ogork3s)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Apr 18, 2026, 11:03 UTC
>
> My solution handles that without any problem.  It was nice watching the water cascade on this one:
>
>     .......
>     |^|..#.
>     |#|..#.
>     |#|..#.
>     ||^|.#.
>     ||#|.#.
>     ||#^|#.
>     ||##|..
>     ||.|^^|
>     ||.|##|
>     Wet squares: 31
>     Water squares: 0
>
> Although it occurs to me that my solution would leak on a diagonal corner:
>
>     ......
>     .#..#.
>     .#..#.
>     .###..
>     ......
>
> But maybe it should, I don't think that's well defined.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1snwiyx/2018_day_17_in_review_reservoir_research/ogvl530/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ogvl530)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Apr 19, 2026, 10:11 UTC
> >
> > I'm pretty sure all movements have to be either horizontal or vertical!
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1snwiyx/2018_day_17_in_review_reservoir_research/oh1udp8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oh1udp8)</sub>
> >
> > > **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Apr 21, 2026, 10:25 UTC
> > >
> > > Yeah, but it really bothers me in Timberborn that diagonal dams work.  If there's one thing water is really good at (other than specific heat capacity), it's finding its way through weak spots to get places you don't want it.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1snwiyx/2018_day_17_in_review_reservoir_research/ohf3aja/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohf3aja)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Apr 19, 2026, 08:16 UTC

I might have solved this one in Perl first, my Rust code smells a bit like Perl in that I start with the reservoir stored in a hashmap indexed by (x & y), but as soon as I have done this and figured out the maximal extents, I convert it into a flat grid (a Vec with an explicit width parameter that says how much is y step corresponds to).

I add just one wrinkle in the form of a layer of '|' (wet) tiles below the lowest valid y value, this acts as a guard for the fill() function.

The actual simulation is very much exactly as described in the puzzle text, a literal flood fill which keeps going down until it hit a wall or previously visited cell, then left and right until either an opening below or a wall. When both left and right side are blocked by walls, fill in the layer with '\~' (still water) and repeat one layer above.

Finally, make recursive calls for the left and right side if/when it overflows.

Both puzzle answers drop out as character counts of course.

Not extremely fast, particularly due to the hashmapped parsing: 2.8 ms on the Surface, with answers around 35 and 27K. That means I am leaving about 20x on the table compared to [u/maneatingape](https://www.reddit.com/user/maneatingape/) !

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1snwiyx/2018_day_17_in_review_reservoir_research/oh1hq6x/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oh1hq6x)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Apr 19, 2026, 20:36 UTC
>
> Better parsing more than tripled my speed, but still at least 5x slower than the benchmark...
>
> Getting rid of the empty left side reduced my memory usage by about 3.8x, from almost 1 MB to 261K, but that did not speed it up nearly as much as I expected even though it would now very nearly fit in a 256K $L2 cache. The processing pattern is probably too regular so that the untouched leading cache blocks in each line does not matter significantly.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1snwiyx/2018_day_17_in_review_reservoir_research/oh5484a/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oh5484a)</sub>
