# \[2020 Day 20\] In Review (Jurassic Jigsaw)

`Other`

Finally on the high-speed train, we find ourselves leaving the forest (which amounted to nothing but ASCII art) for the desert in the south.  With our spare time we decide to look at the image the MIB satellite captured.

But like any space images it needs a bunch of processing.  In this case the image is made up of a bunch of small square tiles, with alignment data on the edges, that are randomly flipped and rotated.  Making this a two-sided jigsaw puzzle.

This is the other problem in this year I slipped into the top one thousand... for part 2.  Slow and steady, check as I go, take simple options, and output verification checking things at every step (because assumptions were made).  One step at a time to the solution.

It was a bunch of work... more so than any other problem in this year.  Part of that might be that the previous two days were right in my wheelhouse.  Another thing is that part 1 was easy to get without doing any real progress.  And then you need to do everything to put the puzzle together, and then you still need a 2D search (on an image you'll naturally also need to consider flipping and rotating)... so it felt like doing 2 or 3 days all at once.  But it really isn't that much compared to some problems in other years.

Anyways, the input is tiles... they have a header with an ID number, and a 10x10 grid.  The outer edge of the grid is the alignment data for matching up tiles, and the 8x8 in the middle is the actual image data.

Since it's potentially flipped and rotated... we're back to the symmetry group of the square (D4 or D8 in Group theory... my group class was D8 (the size of the group), not the number of sides of the polygon).  So when I read the data in, I grab the alignment data for each side (clockwise) as 10-bit numbers and then flip it to get the other 4.  How did I flip the bits?  With the safe method of building a table (nothing fancy in this solution):

    my @Rev_Map = map { oct("0b" . reverse(sprintf( "%010b", $_ ))) } (0 .. 1023);

This means that the edges of each tile is a list of 8 numbers, each one representing a member of D8... namely the one with that side in that direction on the top.  So I not only know all the values to match things up, I also know (by index in that array) if to flip then how to rotate that, as well as the values for the other three sides.  Because the order is important.

But, for part 1... that order was actually still wrong.  And not checked yet.  Because it wasn't needed.  The number of unique values the above produces is 624.  96 of them occur once, and 528 occur twice.  96 happens to be 12 (length of a side of the image in tiles) * 4 (sides) * 2 (directions).  528 happens to be 11 (rails) * 12 (posts) * 2 (horizontal/vertical) * 2 (directions).  Which means that all the outer and inner edges are unique.  I didn't know that for sure at the time (I just did this analysis today).  So I tested as I went with outputting everything and `die` assertions.  But in the end that means that in scanning through everything for matching values (4 nested loops... tile1, tile2, edge1, edge2) the four tiles which only matched with 2 others were the corners (and so part 1 falls easy).  The ones with 3 neighbours are edges, and the 4s are internal pieces.  Making this very jigsaw puzzle like.

Having quickly gotten part 1, and discovered that part 2 was a bit more than I was expecting I proceeded onward.  First up was making absolutely sure that that order of edges was correct... it wasn't.  I remember spending the extra time to check and being glad I did.  That's the cornerstone of everything in my solution.

Now to solve the jigsaw.  First I picked a corner and placed it... and took one of its edges and put it underneath (so it was marked as used).  Then I built the top edge from that.  I looked for tiles matching the left edge of the previous, and if it had 3 valid neighbours it was the next edge (and if it had 4, is was the one underneath... so I placed that too).  The final corner needed special handling because it only has 2 neighbours.

After that I built the right edge.  Why?  I don't know what I was thinking, but considering what I did next... it wasn't needed, and cutting it out now, things still work.  It was copy paste of the above and redundant (there's a bunch of that in this code).

Because all I needed to do now that I had a full row, is to scan down the grid matching the bottom of the previous row's tiles to the tops of unplaced tiles.  And everything just falls into place, because the input is very nice (whoever designed that MIB image alignment system did a good job).

With an array of tile IDs, I now needed to actually still write a flip and rotate function for the actual tile data.  And then apply that to the tiles, and then stitch everything together.  And when stitching, I did it both regular and transposed... and then created 2 more with the strings reversed.  Thus giving me 4 of the 8 symmetries of the final image.

Now, at this point, I could have stitched things into one big string each instead of an array of lines.  With that, I could just create the regex that spots a sea monster (with the appropriate length skips to the next line). 

But I didn't do that.  What I went with felt more safe at the time I guess.  Which is that I grepped all four stitched arrays for the middle line (a regex, where conveniently `.` means "any") of the sea monster.  This allowed me to tell which of the 4 was the correct orientation (although one of the others did have 2 hits... I doubt they were actual full monster patterns, but it was a moment of ambiguity).  With that I took the array of those hits, and tested both up-side-up and up-side-down orientations of the other two lines (position of the head and a regex match of the bottom).  With that, I had the number of sea monsters and subtracted `15 * monsters` from the total number of #s for the answer.  Yes, that's yet another assumption... that sea monster patterns don't overlap.

And so this was just write code, test, and then advance.  Step by step until done... lots of stream of consciousness code (some of which was hacked out then, but I still found some today).  And the problem itself is really accommodating... all the assumptions I was making were just working.  If anything had triggered a check I would have dealt with it... I was prepared for things to blow up at anytime.  But it never did.  But it has left me with a big ugly mess of a solution that I've never cleaned up.

⇧ **3** ⇩ (81% upvoted) · 💬 **5** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1uaojjv/2020_day_20_in_review_jurassic_jigsaw/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1uaojjv>

---

**💬 Comments** (6 archived; Reddit counted 5) · Sort by: **Top**

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 20, 2026, 06:28 UTC

This is also from memory, but since it was a very memorable puzzle, here goes:

I did not use edge bitmaps since it is so easy to match on strings in Perl, just a hash of arrays, hash key naturally being an edge.

Each array element contained the index and orientation of a tile having that edge, then I sorted by number of elements in each set. In order to do this I wrote first an image transpose (classic in-place) and a vertical flip (just reverse the array of lines.

I did not assume anything about how well-behaved the input was, just did a recursive search from top left to bottom right. (This might be wrong, it is possible that I noticed tiles which did not have matches on all 4 sides!)

For the monster match I tried all 8 permutations of the final merged image.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uaojjv/2020_day_20_in_review_jurassic_jigsaw/ospxakn/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ospxakn)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jun 20, 2026, 22:07 UTC

The one bit of my solution that I think came out quite neat is the function that makes all 8 combinations of flipped & rotated tiles. Tiles 0 and 1 are flipped versions of each other, and then tile N is a rotated version of N - 2 for the remaining 8:

        static void MakeFlippingRotations(Tile* tile)
        {
            for (const Point2& p : tile->Pixels[0])
            {
                tile->Pixels[1].insert({ p.Y, p.X });
            }
        
            for (int i = 2; i < 8; i++)
            {
                for (const Point2& p : tile->Pixels[i - 2])
                {
                    Point2 rotated{ 9 - p.Y, p.X };
                    tile->Pixels[i].insert(rotated);
                }
            }
        }

All the rest is just a lot of shoe leather.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uaojjv/2020_day_20_in_review_jurassic_jigsaw/osu9hl4/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_osu9hl4)</sub>

---

**[u/Boojum](https://www.reddit.com/user/Boojum/)** · Jun 20, 2026, 10:25 UTC

This was a pretty memorable one.  Looking back at how I solved it, I didn't do anything explicit to try to find corners or edges and build those.

Instead, I just took the first tile I was given, recorded position (0,0) as having that tile with orientation 0, removed it from the set of tiles, and then did a 4-connected BFS from there.  Each time I'd pull an unvisited position from the queue, I'd search through my remaining set of tiles, try each in all orientations and check that the edges match the already solved neighbors.  If I found one that fit, I'd record that position as having that tile with that orientation, remove it from the set of remaining tiles, and enqueue the unsolved adjacent positions around it.

Basically, I treated the first tile as the seed and then started growing the solution from there.  The nice thing about this approach is that it doesn't require the complete image to be square, rectangular, or any particular shape at all.  It would have worked just as well if the tiles were all to be arranged in one long line.

I didn't bother with edge strings or anything like that, I just used the `all()` predicate in Python with a comprehension that looped the length of the edge and compared the values on each, applying the orientation on the fly as part of looking up the pixel in the tile.

For example, during my search, if the position I was trying to solve had a solved neighbor to the west, then the edge comparison on that side against the candidate tile and orientation would look like:

    if not all( lookup( westIndex, westOrientation, width - 1, y ) ==
                lookup( candidateIndex, candidateOrientation, 0, y )
                for y in range( width ) ):
        continue

and I'd do something similar for each of the other three directions to check if the candidate tile and orientation was a fit.

One of my favorite tricks for this sort of thing is to treat the orientation as a bitmask, with one bit for flipping in x, one bit for flipping in y, and one bit for transposing.  With this, orientations 0 through 7 cover all unique rotations and reflections that we need to worry about:

    def lookup( index, orientation, x, y ):
        if orientation & 1:
            x = width - 1 - x
        if orientation & 2:
            y = width - 1 - y
        if orientation & 4:
            x, y = y, x
        return tiles[ index ][ y ][ x ]

I'm sure it could have been faster if I pre-computed edge bitmasks or strings, but on my machine this approach clocks in at around 44 ms for Part 1, and 93 ms with the search on Part 2.  Good enough.

I did make a few key simplifying assumptions here and in the rest of my solver (from somewhat reading between the lines of the puzzle):

- Tile edges are uniquely shared by adjacent tiles.  Or to put it differently, no edge pattern in forward or reverse order is shared by more than one edge each of two tiles.
- No two sea monsters share any `#` pixels.
- Sea monsters are only present in a single, common orientation.  Or phrased differently, if I have the wrong image orientation then I won't find any sea monsters.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uaojjv/2020_day_20_in_review_jurassic_jigsaw/osqod4z/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_osqod4z)</sub>

---

**[u/warlock415](https://www.reddit.com/user/warlock415/)** · Jun 20, 2026, 12:07 UTC

This kicked my feet out from under me that year. I'd been knocking them out day by day, but that one had me blocked till Christmas to work on it again and then I didn't finish until the 28th.

I wrote up all my solutions that year [here](https://whatsfwsaid.com/aoc_2020.html).

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uaojjv/2020_day_20_in_review_jurassic_jigsaw/osr20uz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_osr20uz)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 20, 2026, 12:16 UTC

This day was fun but time-consuming. I solved part 1 in 50ms runtime on the 20th by identifying the four tile with two unique edges (no flipping or transposing of tiles, but I did track both orientations of edge values and realized no edge occurs more than 2 times). But part 2 dragged into the 21st, because it was a lot of code. Rather than permitting the bits of the overall grid, I permitted the bits that make up a monster, then searched for all 8 patterns of monsters across the single grid that I pieced together, and went with the highest count (one of my other directions had a single hit, but the winning direction was obvious). Total runtime for part 2 was under 900ms, so it's not too CPU intensive, just a lot of code to get there. And now that I'm more proficient in optimizing m4, I hope I can squeeze some more time out of my solution today (I already have ideas for speeding up the flipping/rotation of an 8x8 tile, since that can be done with 3 rounds of SWAR mask and shift rather than 64 individual bit operations).

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uaojjv/2020_day_20_in_review_jurassic_jigsaw/osr3beb/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_osr3beb)</sub>

---

**[u/tobega](https://www.reddit.com/user/tobega/)** · Jun 22, 2026, 15:26 UTC

I remember this taking a lot of time, but was just methodical plodding. Still quite fun. Here it is in my own language, Tailspin, [https://github.com/tobega/aoc2020/blob/main/a20.tt](https://github.com/tobega/aoc2020/blob/main/a20.tt)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uaojjv/2020_day_20_in_review_jurassic_jigsaw/ot56dr0/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ot56dr0)</sub>
