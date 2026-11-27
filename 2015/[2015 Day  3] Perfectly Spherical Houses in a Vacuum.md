# \[2015 Day #3\] In Review

`Other`

On this day we find Santa delivering presents on an "infinite" grid.  We also find the elves into the eggnog a little much, and that Santa will invent Robo-Santa in the next year to help him.  Our job is to figure out how many houses get presents given the eggnoggedly directions.

This puzzle introduces the need to track the number of unique positions.  As well as handle the unknown sized grid and directions on it.  For many languages there's a hash/dictionary/set structure that makes this easy.  You calculate the new position and use that as a key into the structure.  For the position, if you don't have points, you can use complex numbers if you have those.  The end result is simply the number of keys.

If you don't have such a structure built in, it's still going to be easily doable for beginners.  Using the assumption that our "input isn't special", we can see that it's 2<sup>13</sup> long, with the directions about equally distributed.  So you can safely assume that Santa never gets more than 2500 away from the center.  So you can just throw a 5000x5000 array at it (essentially creating an inefficient table with a perfect hash function).  Or the flat 25M cell equivalent (for those of us that do things in languages that don't support 2D arrays).  Even with current memory prices, this is nothing.  Unless you're doing AoC on something like a Commodore 64 (in which case you probably know what you're doing... probably a tree structure of some type).

Another good teaching day of important basic things.  When people ask what a good language for AoC would be, having a hash/dictionary/set built in the first thing I mention... and this puzzle shows two reasons why (easy arbitrary size/sparse grids and uniqueness testing).

⇧ **8** ⇩ (79% upvoted) · 💬 **2** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1q2nzje/2015_day_3_in_review/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1q2nzje>

---

**💬 Comments** (4 archived; Reddit counted 2) · Sort by: **Top**

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jan 3, 2026, 20:42 UTC

I would suggest a two-step process that would work even with quite limited resources and no built-in hash maps:

a) Track min/max in both x & y direction, this give the actual outer limits of the visited area. From my own code I see that +/- 500 offsets were more than enough.

b) Allocate a 2D bit array of that size and use it to directly track the locations which are visited, then at the end count the number of set bits.

Total memory needed would be max 128KB, so possibly OK even on that C64?

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q2nzje/2015_day_3_in_review/nxi4lcv/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nxi4lcv)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jan 3, 2026, 23:07 UTC
>
> It's a Commodore 64... it has 64kb of memory, and typically you don't have access to chunks of that (you share the space with the system, unless you use a cartridge).  But, yeah, 1541 floppy does 170kb (per side, but the user has to flip it... interesting fact, it writes on the bottom, and an Acorn drive writes on the top, so I could use the same floppy for both, always putting it in face up, and no need to use a hole punch on the disk).  There is a relative access file mode, which IIRC gives you access to 256 byte pages.  You can use that to easily store a bitmap, or a structure to hold 8k items.
>
> There's no question that there's going by lots crossing... that's an safe assumption because its a puzzle with many inputs with different solutions, and no one person is going to "get stuck" with the weird non-crossing input.  So, definitely, scanning the data and building a bitmap is going to be a very solid approach... it's not too surprising that the number of cells was that low, you do need to stay close to cross a lot.  The double pass allow for producing a bounding box that better suits other people's inputs.
>
> But, it's also not that hard to just support storing 8k nodes in a structure, which allows for handing the weird cases.  Consider, if the input was just >^ repeated 4k times... you've got a bounding box of 4k * 4k, for 16M, divide by 8bits/byte, and that's still a 2Mb bitmap.  The problem is that the data is still too sparse.  The advantage of the 2 scans and finding a bounding box was that you could decrease the sparseness substantially by removing the massive fringe.  You could change the initial scan into something that might find a tighter bounding polygon to concentrate things.  You might tighten that more and more for special cases, and you get to the fact that simplest general way to do sparse arrays is to just store the nodes in a structure with fast lookup.
>
> And I think that's more about what this puzzle can teach a beginner (hash tables are extremely useful). Doing AoC problems on limited systems like a C-64 is more of an advanced exercise.  Part of this is that you can choose your target with AoC.  You just need your "proof of work".  So you can aim as high (or low) as you want for your solution.  That sort of flexibility is something I really like with AoC.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q2nzje/2015_day_3_in_review/nxixsi9/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nxixsi9)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 6, 2026, 17:31 UTC

One thing I used in my [m4 solution](https://repo.or.cz/aoc_eblake.git/blob/HEAD:/2015/day2.m4) to this puzzle, and which I have used in many other grid puzzles, is to intentionally add an offset to my initial coordinates.  Since the input file was about 8000 lines, I started at x,y = 8000,8000, at which point I was guaranteed my hashmap lookups would never encounter a negative number (a problem in m4 where the "hashmap" consists of concatenating coordinates with a prefix to form a macro name, but portable macro names can't contain `-`).  But I like your reasoning as to why an offset of 2500 should also work.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q2nzje/2015_day_3_in_review/ny1igja/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ny1igja)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jan 7, 2026, 00:24 UTC
>
> Yep, definitely the way to go when you can't go negative.  Like for dc arrays which are only 1D, so you need to calculate a single index and make it non-negative.  I used `6d^` on this one (dup 6, power)... self powers are short strings that produce some nice big numbers.  Because even if not seriously trying to golf, I'll take the easy shot.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q2nzje/2015_day_3_in_review/ny3ydhz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ny3ydhz)</sub>
