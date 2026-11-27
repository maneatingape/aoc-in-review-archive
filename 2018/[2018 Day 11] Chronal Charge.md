# \[2018 Day 11\] In Review (Chronal Charge)

`Other`

Having finished the sleigh, we're back to time slipping.  This time the alliteration with Chronal is Charge... as we need to recharge our device.

And so we get a PRNG to generate a 300x300 grid.  And part 1 is to find the largest total in a 3x3 square... and so the -5 doesn't really matter in the generation.  It matters for part 2 because the squares are different sizes, and thus larger squares have a larger negative O(n<sup>2</sup>) weight to keep them from dominating.  But with same sized squares, the weight is constant.

An interesting thing about this problem is that the answers are multiple numbers separated by commas... in later years this would probably be combined into one big number.  The answer we want isn't the power level (so you really don't need to worry about the -5 at all for part 1), but the upper-left corner (ie the one with the lower x and y coordinates).  And so, I naturally did it backwards from 300 to 1.  And although you can brute force this, I did it by calculating and storing the power levels of groups of three in a row.  This is easy to do with a size 3 ring buffer tracking the last three... keep a running sum, and add the new, subtract the last, store new over old, advance index.  It's sort of like a prefix sum where we're only interested in one thing (groups of three) so we specialize to just do that.  By sorting these in a table, we can get a 3x3 total by adding three values in a column.  But, of course, there's no reason when that couldn't be prefix summed as well, into summed areas.  But I didn't bother for part 1.

For part 2, I did get into summed area table territory.  The general form would certainly work... where you just have a table of the sum of everything from that point to the (300,300) corner.  Then you do a little inclusion/exclusion arithmetic and you can get any rectangle from adding/subtracting others.  But I decided, since we want squares, I might as well tabulate up and throw memory at it.  A 3D array, just like the answer we want (x,y,size).  Where instead of tracking total in a rectangle, I track the totals of all the squares from that point.  So while working backwards, when I get to a point, I calculate it's value and that's the (x,y,1) value in the table.  Then I iterate over the squares from (x+1,y+1,i) and add the wings (x,y+i,1) and (x+i,y,1) getting all the squares (x,y,i+1).  Yeah, it's O(n<sup>3</sup>), but it's a nice little bit of dynamic programming tabulation that gets the job done in few seconds, and a lot faster than O(n<sup>4</sup>) brute force with repeated work.

I really liked this problem.  It is going to be brute forcible, but dynamic programming is what this puzzle is really about.  And there's a variety of ways to do it with DP, I chose this because it directly targets the answer.

⇧ **1** ⇩ (100% upvoted) · 💬 **0** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1sibsjt/2018_day_11_in_review_chronal_charge/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1sibsjt>

---

**💬 Comments** (4 archived; Reddit counted 0) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 11, 2026, 11:56 UTC

My original C solution used brute force O(n<sup>5</sup>) time to do a sum at each point and square size while recomputing the generator for every point (so O(1) storage) - it took nearly 3 minutes, but is indeed doable when compiled (interpreted languages will be slower). I rapidly revised the answer to pre-compute the table of prefix sums which drops it to O(n<sup>3</sup>) time but O(n<sup>2</sup>) storage and about half a second. Later, I got a bit more speed by a heuristic to start from small squares getting larger, and short-circuit when none of the squares at a given size are larger than 2/3 of the best size so far. My max square was at size 14, and the heuristic stopped at size 20, instead of going all the way to 300. That is because the negative values produced by the generator are roughly uniformly dense, so it makes sense that local variations which give you a max are more prevalent at small squares than at large.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sibsjt/2018_day_11_in_review_chronal_charge/ofjzizb/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ofjzizb)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Apr 11, 2026, 16:42 UTC

I made a graph with the total per square for different square sizes, for two different "serials": https://i.imgur.com/LlrPUH9.png

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sibsjt/2018_day_11_in_review_chronal_charge/oflhtp6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oflhtp6)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Apr 12, 2026, 15:49 UTC

A very quick look at my Rust code shows a straightforward generation of the 300x300 grid followed by the same code called twice.
First with 3,3 and then with the full range.
No caching or memoization, runs in about 50ms.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sibsjt/2018_day_11_in_review_chronal_charge/ofrrgui/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ofrrgui)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Apr 12, 2026, 18:22 UTC

Taking another look: I was actually doing sweeping sums for each grid size, so still O(n\^3), but I also kept going all the way to 300x300, even though we already know that the average grid cell value is (-0.5), so large squares cannot get far enough away from this.

Printing out each new grid size that improves on the previous I found just single skips, so with my input g > gmax+1 would have been sufficient but on the optimized version I setup today I decided on g > gmax+3 to be safe, so I actually tested 13x13, 14x14, 15x15 and 16x16 before returning 12 as the max.

This was still enough for a full order of magnitude speedup. :-)

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sibsjt/2018_day_11_in_review_chronal_charge/ofsozzd/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ofsozzd)</sub>
