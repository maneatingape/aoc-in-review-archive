# \[2023 Day 21\] In Review (Step Counter)

`Other`

We manage to catch the airship again (as it's dropping off another Desert Island trip winner), and head back to Island Island.  Where the gardener tells us that everything is going well.  So while we wait we decide to help another Elf with getting his steps for the day.

The input for this is 131x131 grid with the starting position marked (even though it is right in the middle for both the input and the test case (which is 11x11)).  The test case has clear border on the edge, the input has thick diagonals cutting out a diamond.  I suppose having the S in the input does help with noticing that the row and column the S are on are empty.

I'd totally forgotten this one until today.  As I said, I had a bit of cold, but was mostly busy, and so I was happy to get any solutions for these last few days.  And this is was one of the most "any".  Part 1 was really quick, because it's just a BFS... although it's important to know that we're counting "steps", so you can backtrack (so no visit tracking).  And this results in a pattern with tile parity (because you can get to the same spot in 3 moves as 1, but you can't get there with 2... so it checkerboards).

Part 2 scales it up a lot.  So you need to do something fancy.  The number of steps we want is 65 mod 131.  Which is the width to the border from the start.  And then there's a number of full width crossings.  And the nice empty spaces (and sparseness of the plots) are going to help keep things a diamond at the important points.  And if things had been simple, I might have continued.  But there are a number of complicating factors that lead me to hunt for cheese.  First up is that parity issue... when tiling the full map, you're going to have to account for what's in what parity.  Then there are the messy edges.  I remember thinking in my head about doing this and needing half diagonal blocks.  But that's not what you see when you sketch it out.  Leading me to make a TODO about a "geometric version doing parity" and this (the Ace of Diamonds?):

    ----------
    |2  /\  3|
    |  /  \  |
    | /    \ |
    |/  1   \|
    |\      /|
    | \    / |
    |  \  /  |
    |4  \/  5|
    ----------

I think I was thinking maybe that I could calculate the fills for those 5 areas (in each parity), and build the final shape and edges.   For example, the east most point would involve 1, 2, and 4.  Above that is a 4 block, with a block that's going to be "all but 3" beside it.  But you'd need to not just be careful with parity of your supertiles (one potential Murphy's Law) but also off-by-one problems on making sure you're combining things without doubling or skipping stuff (more Murphy's Law potentials).  I seem to recall that a lot of people doing this sort of approach didn't try to minimize things this much and expanded further out to get the chunks they wanted.  So maybe this idea was doomed.

But that's not what I did.  I figured that with the gaps to regularize things, there was probably a quadratic interpolation (notes say I used Lagrange).  It wouldn't work for arbitrary points along the way (where things are going around plots and it gets bumpy), but that's not the area the answer we're looking for is in.  And so first thing I did was run a modified part 1 for 650 cycles (taking a bit of a break) and output those numbers to a file, so I would write an "explore.pl" to test things on that sequence without having to recalculate it.  First thing was a little sanity check... I scanned interval sizes looking for what was quadradic, and confirmed 131 (everything else wanted cubic or more).  I considered that a good sign.  Next up, I scanned starting from 1 to 131, with 4 points that were 131 apart.  And confirming that all these have quadratic interpolation (the 4th value opens the door for a cubic).  And they did... another good sign.  Then, checking that the #steps was 65 mod 131, I plugged number we wanted into to the equation on the screen at 65.  And if was correct (when divided by 131 ... because we're doing the interpolation on 131 size gaps this made sense).  

And so, I wrote code to do that from scratch for my code.  The x values I'm looking for are at {65, 196, 327}.  Which takes some time.  But as I said, I was happy to have a solution, and clearly the TODO here has been on the wrong side of my druthers ever since.  I can't say if I like or hate this problem, only that I seem to be ambivalent to doing it proper.  Maybe in a way that can actually also do the given test cases (because unlike yesterday, we got some for part 2... it's just that when you overly specialize to the input, you get nothing from them).

⇧ **5** ⇩ (100% upvoted) · 💬 **9** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1wm40fz/2023_day_21_in_review_step_counter/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1wm40fz>

---

**💬 Comments** (12 archived; Reddit counted 9) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 21, 2026, 13:21 UTC

Another day with a lesson on the ridiculousness of scale. When I asked Google for an average human step size, it gives values between 65 and 75cm; by extension, the poor elf committing to 26501365 more steps today has pledged [over 18000 km (over 11500 miles)](https://www.wolframalpha.com/input?i=26501365+*+70cm) of effort. Fitting that into 24 hours will require a rather BRISK pace of [214 meters/second, or 480 miles/hour](https://www.wolframalpha.com/input?i=26501365+*+70cm+%2F+24+hours). While it doesn't quite reach Mach 1, I sure hope his pointy shoes hold up to the task!

<sub>⇧ **5** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wm40fz/2023_day_21_in_review_step_counter/pb5prol/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pb5prol)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 21, 2026, 07:21 UTC

My nemesis for 2023. I spotted that the counts would settle down after a while and the tiles would start to repeat themselves, but I didn't go far enough in my analysis to figure out that Eric had generated super nice input for this one that's both symmetric and also works from tile 0. (According to write-ups, I haven't revisited this one yet).

Although I got an answer, it's some seriously ugly code, it took pages of diagrams and I ended up calculating odd step counts for 14 different configurations. (2x whole tiles, 4x pointy tiles, 4x truncated diagonal tiles and 4x small diagonal tiles)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wm40fz/2023_day_21_in_review_step_counter/pb4ayxl/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pb4ayxl)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 21, 2026, 08:56 UTC
>
> There were some nice sketches and write-ups from [u/villi\_](https://www.reddit.com/user/villi_/) [\[here\]](https://github.com/villuna/aoc23/wiki/A-Geometric-solution-to-advent-of-code-2023,-day-21#last-problem---corners) and [u/Old\_Smkoe\_3382](https://www.reddit.com/user/Old_Smkoe_3382/) [\[here\]](https://www.reddit.com/r/adventofcode/comments/18nvhnk/2023_day_21_part_2_a_line_drawing_to_help/) which I'm going to use as the basis for my rewrite when I get to it.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wm40fz/2023_day_21_in_review_step_counter/pb4lsqe/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pb4lsqe)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 21, 2026, 07:43 UTC

I found this one to be really delightful!

For part2 I had four coordinates, (mx,my,x,y), for map + internal position, then I ran the simulation long enough to realize that the the number of reachable cells in each map would stay constant when we had passed 2\*131=262 turns. The internal full tiles were either odd or even, while the boundary tiles would repeat the same set of numbers every (target\_count - N\*262) iteration, so the big N could be skipped, I just needed to collect the 16 possible border tile counts and add them all together.

My final code runs for 3\*262+target\_count%262, so it will work for any input with the same vertical&horizontal connectedness.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wm40fz/2023_day_21_in_review_step_counter/pb4di05/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pb4di05)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 21, 2026, 10:49 UTC

BTW, I found the choice of 131x131 cells to be kind of sneaky, since it is just too large to nicely fit in a power of two bitmap, even if I go to the somewhat ugly step of only storing the even cells:

I still have to allocate an extra column for the last two cells on every interleaved map, it is almost tempting to handle those with vertical bitmaps... :-)

The code is much cleaner with visited:Vec&lt;Vec&lt;u8>>, 131 rows of 17 8-bit cells to minimize the overhead.

This needs 24+(24+17)\*131 for about 5kB per map, but alignment will stretch it to closer to 8kB.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wm40fz/2023_day_21_in_review_step_counter/pb4zscg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pb4zscg)</sub>

---

**[u/TheZigerionScammer](https://www.reddit.com/user/TheZigerionScammer/)** · Sep 21, 2026, 11:18 UTC

> I remember thinking in my head about doing this and needing half diagonal blocks. But that's not what you see when you sketch it out. Leading me to make a TODO about a "geometric version doing parity" and this (the Ace of Diamonds?):

I had a similar realization, it made me realize I had to have the counts for two different numbers of steps on each edge of the diagonal border instead of just one.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wm40fz/2023_day_21_in_review_step_counter/pb541wu/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pb541wu)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 21, 2026, 11:55 UTC

This was another tough one for me, but I think I managed a solution without resorting to the megathread. Part 1 was easy, and I got it on release day, but part 2 was enough mental thought that I didn't start it until the 30th after solving some other tough ones, and I didn't get my star until well into January. I did notice that my input had nice lanes to the edge and a clear border, but didn't spot the clear diagonals per quarter (which is harder to see when line wrapping at 80 columns), although I also don't see how those diagonals change the answer. It was enough for me to document that I specifically would not attempt part 2 on the example because it did not share the same clear lanes needed to make first entry into any other tile be at one of 8 spots (the four edge midpoints for tiles on the axis, and the four corners for all other tiles in the diamond). My answer thus finishes in about one second after doing at most 9\*131 BFS steps then doing a weighted sum by counts of each tile type. My code was even generic enough to handle distances that were not exactly 65+131\*N steps.

The input files are also nice in that they don't contain any dense switchback or spiral dead end paths that would prevent you from reaching any reachable tile in 131 steps or less from the center. The generic setup with such a spiral is still solvable, but it would introduce complexities where you have more than one ring of different step counts to consider as the diamond frontier of reachable tiles grows. Once I got my second star, I do recall reading that despite every input having the same clear lanes, there were still some inputs luckier than others - a subset of inputs have every "." point reachable, while others have unreachable "." surrounded by four "#"; it did not change my solution, but I can see where it messed up others, and suspect Eric did not realize the subtle difference in inputs (or else every input would have had at least one unreachable ".").

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wm40fz/2023_day_21_in_review_step_counter/pb59tji/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pb59tji)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 21, 2026, 17:12 UTC
>
> [u/e\_blake](https://www.reddit.com/user/e_blake/) Due to parity considerations I used 262 as my modulus value, and stopped when I had a whole number of iterations left. It was just now that I actually checked and found that the modulus was 65.
>
> This means that my code simulates 3\*262+65=851 total steps, before collecting the counts and calculating the part2 result.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wm40fz/2023_day_21_in_review_step_counter/pb77hsx/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pb77hsx)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 22, 2026, 17:03 UTC
>
> It turns out I've got *both* pitfalls in my input: I've got a '.' surrounded by four '#' and I've got a single '.' in one of the corners that's reachable in the full tile but not reachable if you start a 65 step BFS from the corner. I didn't fall foul of the unreachable tile, but if I'd have read [u/maneatingape](https://www.reddit.com/user/maneatingape/)'s comment about the corner case earlier it would have saved me quite a lot of debugging today!
>
> This day's sub-title could easily be "Off By One: The Musical".
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wm40fz/2023_day_21_in_review_step_counter/pbeeyte/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pbeeyte)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 23, 2026, 10:57 UTC
>
> [u/e\_blake](https://www.reddit.com/user/e_blake/) which searches were the 9 you kept? I'm currently planning 1 to get both the full tile and diamond values for both odd and even parity, I'll need 4 for the small diagonals, and then there are another 8 candidates: the 4 cardinal points and the 4 tiles with the corner chopped off. I'm a little wary about assuming the cardinal and chopped tiles can be found using combinations of other configurations after finding that small corner edge case.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wm40fz/2023_day_21_in_review_step_counter/pbjim77/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pbjim77)</sub>
>
> > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 23, 2026, 11:51 UTC
> >
> > Each of my searches stored two parity results. I did a search from S for the center tile (64 steps for part 1, 131 steps for part 2 plus asserting that 132 did not find any new tiles, and thus explaining my assumption that my outer ring of partially-visited tiles can be 1 deep instead of 2 deep, because the 131-step value covers all interior tiles that have at least 262 steps after first entry from anywhere); a search of 131 from each edge's midpoint (for the four furthest tiles extending along the axis from S that are 3/4 visited), and a search of 65 and 196 from each corner (for all off-axis tiles on the border - the ones that are either 1/8 or 7/8 visited). It may work and be faster to do just 5 searches: one from S (store both parities at 65 and 131) and one of just 65 from the four corners, then hope that S - 65 from bottom right corner gives the same value as 196 from top left corner, and that S - 2 corners gives the same as 131 steps from an edge midpoint. But I didn't test that, and it makes even more assumptions about the input being nice. Then again, I just looked at maneatingape's solution and it appears he does just that, and also merged 4 searches into one by doing the four corner searches to 65 in parallel (since they won't overlap by then).
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wm40fz/2023_day_21_in_review_step_counter/pbjr5ht/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pbjr5ht)</sub>
> >
> > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 23, 2026, 12:48 UTC
> > >
> > > Ah of course, the small corner and chopped corner searches are just extensions of each other. So as long as my search can return both parities for two different distances, I'll be good to go. Thank you!
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wm40fz/2023_day_21_in_review_step_counter/pbk1fjy/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pbk1fjy)</sub>
