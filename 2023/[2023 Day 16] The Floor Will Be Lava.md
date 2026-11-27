# \[2023 Day 16\] In Review (The Floor Will Be Lava)

`Other`

The reindeer leads us down into the bowels of the facility where the light is being focused.  Which is a cavern in the heart of the mountain.  There we find the contraption used to melt rock, which is a square grid with mirrors and splitters to bounce the beam around.  Our goal is to find where to send the beam in to get the most coverage.

The input is 110x110 grid with mirrors that turn a beam 90 degrees (`\` and `/`), and splitters (`-` and `|`) that send the beam out in both perpendicular directions if the flat side is hit (and let it pass through on the other two sides).  For part 1, we want the coverage from the top-left going right.  For part 2, we want the best from any side.

And for my initial Perl solution, I didn't do anything fancy.  Just a BFS queue to track the beams and using the Vector module, so it was a bit slow.  Ripping out that module, turning the grid into integers it gets to 4s on the old hardware that was 14y old at the time.  This included making the directions powers of two so I could flag them without shifting.  So the piece table is (and with the grid as numbers, this also becomes an array):

    my @Piece = (
                  [0, [1], [2], 0, [4], 0, 0, 0, [8]],               # .
    
                  [0, [1], [1,4], 0,   [4], 0, 0, 0, [1,4]],         # |
                  [0, [2,8], [2], 0, [2,8], 0, 0, 0,   [8]],         # -
    
                  [0, [2], [1], 0, [8], 0, 0, 0, [4]],               # \
                  [0, [8], [4], 0, [2], 0, 0, 0, [1]],               # /
                );

The loop for the queue is pretty tight, to the point where one optimization I thought of (and use for the Smalltalk solution) makes things slower.  And that's the fact that it doesn't matter which direction you come into the flat side of a splitter.  Those are the values that are the same in a row on that table.  And so, ideally, it would be nice to merge both arrival directions in the visit table, but any little thing in that loop makes things slower.

With Smalltalk, I just convert those at the top of the method (and gain a bit for doing it):

        ((chr == $|) and: [dir == 4]) ifTrue: [ dir := 2 ].
        ((chr == $-) and: [dir == 3]) ifTrue: [ dir := 1 ].

No real benefit to convert the grid to numbers either, because Smalltalk characters are numbers.

My initial Smalltalk was also slow (\~45s), I remember not feeling too well for the later half of this year, and mostly being happy to get a solution on the day for most of these later problems.  I did do some optimization to get that time for Smalltalk.

First up was making the beam a recursive method with memoization (allowing later beams to take advantage of earlier path and loop detection).  I remember thinking about how to do this and avoid duplicate counting, and ultimately decided that the easiest and surest way would be to make a BitMap class and have the memo keep bitmaps of what they cover, and then merge them as needed with OR, and get the end result by counting the bits.  One other little thing in that solution is that when it finds loops, if defers the bitmap merge until the memo gets hit.  This cuts down duplicate and unnecessary merges.

Coming back to it, the first thing I spot is that the memo hash keys are not efficient and clearly the bottleneck.  So I decided to convert them to an integer, but then immediately realized that putting the x, y, and dir together into a number doesn't need very big numbers (110 \* 110 \* 4 possibilities).  So I could just use a fixed sized Array instead of a Dictionary.  With that the time gets halved.

The next target was the BitMap representation.  First up, my bitcount/popcount was:

    bitCount [
        | bits num |
        num := self. bits := 0.
        [num ~= 0] whileTrue: [num := num bitAnd: (num - 1).  bits := bits + 1].
        ^bits
    ]

This was because BitMap was using bignums for the rows.  So in converting this to a 64-bit SWAR<sup>1</sup>, I ended up converting the rows into pairs of SmallIntegers.  The end result is that the code now works in 11s.  Which is amazing for GNU Smalltalk which can be an order of magnitude slower than Perl.  Which would be the thing to add the TODO now... bring these Smalltalk optimizations to it.

<sup>1</sup> Technically only 62-bit.  For efficiency, SmallIntegers are virtual objects that have their value in their handle.   Another benefit of this is that they (and Character above) can use `==` which compares if things are the same object (`=` compares if they are equivalent objects).

⇧ **8** ⇩ (100% upvoted) · 💬 **14** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1whojnh/2023_day_16_in_review_the_floor_will_be_lava/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1whojnh>

---

**💬 Comments** (14 archived) · Sort by: **Top**

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 16, 2026, 07:14 UTC

My Perl was similar to yours (as usual :-) ), Part1 was more than fast enough but doing Part2 with zero memoization except the standard BFS style detection of previously visited states made it take about 4s.

I never got around to a proper Rust version, but the ideas I considered were mostly involved with efficient caching of all '|' and '-' splitter paths. I considered a bitmap but decided that having a byte map would be easier:

For each splitter generate a map of all energized cells, using 4 bits in each byte. The map is flattened, with a boundary around it to simplify edge detection, so just a smidgen larger than the 12 kB input.txt file.

During Part2, each time a splitter is hit, just OR all those bits into the current energize map, this is something clang would almost certainly be able to vectorize with 32-byte parallel operations, particularly if I pad the map size to the next 32 or 64 byte size.

I had 586 total splitters, so saving all would be 7+ MB and not fit in any regular CPU cache, and that was the main reason I didn't implement it: I could not see a way to make it fast enough!

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1whojnh/2023_day_16_in_review_the_floor_will_be_lava/pa4872n/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pa4872n)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 16, 2026, 08:45 UTC
>
> Another day with quite a bit of variability in the input then: I've got 1,254 splitters in mine.
>
> If I set aside 128KiB for a hash map to store answers keyed by position and direction that just about keeps the load factor reasonable and \~50KiB left over for either the recursive stack or the search queue.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1whojnh/2023_day_16_in_review_the_floor_will_be_lava/pa4iwzo/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pa4iwzo)</sub>
>
> > **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Sep 16, 2026, 09:00 UTC
> >
> > Are you also counting mirrors?  Mine has 569 splitters and 666 mirrors, for a total of 1235 objects.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1whojnh/2023_day_16_in_review_the_floor_will_be_lava/pa4knmo/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pa4knmo)</sub>
> >
> > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 16, 2026, 09:30 UTC
> > >
> > > Ah yes, 1,254 objects of any kind, not just splitters. I had it in my head that they were all the same because mirrors and splitters are handled exactly the same in my code - they just have different numbers of output rays.
> > >
> > > 638 splitters, 616 mirrors.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1whojnh/2023_day_16_in_review_the_floor_will_be_lava/pa4o89b/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pa4o89b)</sub>
> > >
> > > > **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Sep 16, 2026, 10:28 UTC
> > > >
> > > > Yeah, they're mostly handled the same in my code too (entirely in my Perl).  Splitters, though, have a distinct proper that's important when trying to do more than brute force, in that they merge beams (as well as split them).  Multiple ways in result in the same way(s) out.  That's how something can get into the same loop from a different direction.  Mirrors can't do that... they're 1-to-1 like empty space.  
> > > >
> > > > And it's also good for reducing keys for state, because it doesn't matter which of the way in you used, everything is the same going out.
> > > >
> > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1whojnh/2023_day_16_in_review_the_floor_will_be_lava/pa4vm3a/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pa4vm3a)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 16, 2026, 07:43 UTC

A good reminder that you can get away with all sorts of inefficiencies when using a compiled language! I couldn't remember doing any special for this one, and sure enough my current solution is just a basic recursive traversal of all rays, no memoization, but it still runs in \~1.6s.

I think for the Pico I'll need to pre-cache mirror to mirror edges and perform the traversal on those rather than a cell at a time. I'll also need to do some checking to see if I can afford the memory for a solution cache.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1whojnh/2023_day_16_in_review_the_floor_will_be_lava/pa4bn26/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pa4bn26)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Sep 16, 2026, 08:29 UTC
>
> This one was quite friendly to brute force with interpreted languages too... 4s with Perl, no memo or tables, just a visited array for the current beam that's an array of 12100 4-bit values.  Just because there's loops... otherwise, it wouldn't be there at all.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1whojnh/2023_day_16_in_review_the_floor_will_be_lava/pa4h4eq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pa4h4eq)</sub>

---

**[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Sep 16, 2026, 09:29 UTC

This was a lot of fun, straightforward to solve on the day, but really tricky to optimize. The `|` and `-` can be considered as nodes in a graph, but there are cycles, so computing and caching the energized tiles correctly needs some care.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1whojnh/2023_day_16_in_review_the_floor_will_be_lava/pa4o1la/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pa4o1la)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 16, 2026, 09:57 UTC
>
> Oh good point, it's not just as simple as caching the number of tiles reached from a given \[object, direction\] pair is it - that would end up overcounting many tiles. I might have to focus on just speeding up the object to object transitions when I come to revisit this one then.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1whojnh/2023_day_16_in_review_the_floor_will_be_lava/pa4rht2/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pa4rht2)</sub>
>
> > **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Sep 16, 2026, 10:15 UTC
> >
> > Yep, you seem to have discovered the point where I decided to go with bitmaps for simplicity.  
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1whojnh/2023_day_16_in_review_the_floor_will_be_lava/pa4tujw/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pa4tujw)</sub>
> >
> > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 16, 2026, 12:13 UTC
> > >
> > > I've been doing maintenance on our family mountain cabin today, but I can of course think while I'm painting window frames!
> > >
> > > The insights I got while doing so was that I would in process from the top down, but each time I find a splitter I would call a memoizing function that returned a bitmap of all energized cells, starting at this point. I would then apply (OR) this bitmap onto the current map and go on with the remaining rays. I realized that it is impossible for a ray to get into a loop unless it starts on a splitter which it then passes in parallel a bit later, all other rays will quite quickly hit the edge.
> > >
> > > Since all later splitter encounters would start a new pair of beams, either of those beams can join  at a previously processed splitter, at which point it can merge its bitmap with that previous one and return.
> > >
> > > As [u/e\_blake](https://www.reddit.com/user/e_blake/) noted, the large Part1 result (7K out of 12 for me), means that the core of the solution has to be the same for all potential winners.
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1whojnh/2023_day_16_in_review_the_floor_will_be_lava/pa5cav7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pa5cav7)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 16, 2026, 10:38 UTC

I got my second star in m4 by just repeating the part 1 code on every entry point, runtime of 24 seconds. Later, I optimized to under 300ms by observing that the part 1 answer is more than half the grid. Any path can be decomposed into a prefix of cells visited only once, and a suffix of cells revisited by looping or exiting from the loop to an edge. And by the pigeonhole principle, if more than half the cells of the grid are in the loop detected by part 1, then the only way to beat that loop from any other entry is to come up with a longer prefix that reaches the same loop. So by tracking which cells looped in part 1, my part 2 got MUCH faster - counting only how many cells I visit until reaching the part 1 core, rather than repeating the full core loop detection, and only for edge points not reached by the part 1 exits.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1whojnh/2023_day_16_in_review_the_floor_will_be_lava/pa4wyua/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pa4wyua)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 16, 2026, 12:46 UTC
>
> This was one of several puzzles where I had fun with [https://github.com/mattcl/unofficial-aoc2023-inputs](https://github.com/mattcl/unofficial-aoc2023-inputs) \- someone attempted to create a pool of similar inputs to all 25 days, which you can then use as a benchmark on your own solutions without violating Eric's rules of not sharing official inputs. This was one of the days where I felt that Matt's unofficial inputs were sometimes missing an implied constraint that appeared to be present in all of Eric's inputs (good if you want your own solution to be more robust to a wider variety of inputs, annoying if you merely want your solution to be good enough for Eric's inputs). For example, my optimized solution assumes that part 1 will cover more than half the grid (and I didn't find any examples in the megathread of someone reporting otherwise), but Matt's pool of generated day 16 inputs did not filter out for that property, and so my code performed poorly on the puzzles where part 1 was less than half the grid.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1whojnh/2023_day_16_in_review_the_floor_will_be_lava/pa5ikhh/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pa5ikhh)</sub>

---

**[u/TheZigerionScammer](https://www.reddit.com/user/TheZigerionScammer/)** · Sep 16, 2026, 11:47 UTC

There were a number of optimizations that people came up with for this one, which I did not do in my initial solution but would definitely help

1) You don't need to perform another BFS starting from any space where a beam from a previous BFS has exited, for example if a beam from the Part 1 BFS leaves the grid upward at (10, 0) you don't need to perform another BFS starting from (10, 0) going downward, since it's impossible for the answer from the latter being greater than the former.

2) You don't need to keep track of every position and direction of every grid your beams have visited when checking for loops, you only need to add and check on the spaces exiting a splitter since that's the only way a loop can form.

Another odd tidbit in my program is that Python and/or my IDE would not let me use "\" as a character to check for when parsing the grid, so I had to define every other character and only add a cell as a "\" mirror if character of a cell didn't match anything else.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1whojnh/2023_day_16_in_review_the_floor_will_be_lava/pa57t5b/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pa57t5b)</sub>
