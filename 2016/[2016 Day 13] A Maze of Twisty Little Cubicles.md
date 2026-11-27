# \[2016 Day 13\] In Review (A Maze of Twisty Little Cubicles)

`Other`

For day 13, we find ourselves in a new building and in a procedurally generated cubicle maze.

The method of generation is based on a function of the (x,y) coordinates, an added seed (your input), and calculating the parity of the bits in the result.

As for representing the maze, you are given the location of your goal point, so a simple thing to do would be to add a bit of a buffer to that coordinate (double the destination should be way overkill for any input) and just generate that big rectangle and then do your search.  But I went with caching... you make a function to return a grid point and cache the results in case you need it again.  Not that that's needed... the problem is small, and a quick check shows that my cache only gets hit 1463 times.  That's a small number of simple duplicate calculations.  So just calculating without a cache is fine too.

Here's my initial Perl version.  This is a memoization pattern I use sometimes... where all the returns are either returning the result at the top, or returning the result of assigning the final calculation/result to the memo.  I've since changed it to using a state variable and a `//= do`.  You can see that I also did a simple reordering of the function to remove one multiply, because it was easy.  

    sub grid_at {
        my ($y, $x) = @_;
        
        return ($Grid{$y,$x})  if (exists $Grid{$y,$x});

        my $bits = $x * ($x + 3) + $y * ($y + 1) + 2 * $x * $y + $SEED;

        # Calculate parity (assuming <= 32-bits)
        for (my $shift = 16; $shift > 0; $shift >>= 1) {
            $bits ^= $bits >> $shift;
        }

        return ($Grid{$y,$x} = $bits & 1);
    }

You can also see that just used a pretty standard parity calculation approach.  XOR gives the parity of two bits.  Here I extend that with to get the results of all the bits XOR'd together in the low bit.  It's simple... you can make it more optimal in a number of ways (like unrolling, or using tables).

Once we have the ability to get a grid location, the problem is just a standard path find in a grid maze.  You could use A* for this easily enough if you wanted to... you can easily calculate the minimum number of steps to the destination for a heuristic to drive the search towards the target.  And that has the benefit that, you would store the minimum time in the visited list, so you'd have it for part 2 (just count the number of values in the visited hash that are <= 50).  But I didn't go beyond BFS on the search (when the scripted returning immediately anyways, I don't go further), which meant I went with switching to using arrival time to mark visited squares afterwards even though it didn't actually matter to the search.  I could have also just done a counter and outputted when the BFS gets to ply 51, but this felt cooler because I saw this connection to the more advanced searches.

And so we have this interesting little search problem.  We get procedural generation of a maze, a bit parity calculation, and a search where visited times are valuable (even if not for the search itself... but prompting the idea).  It's a nice combination of individual little problems into a bigger whole.  Which is good for a problem in the the middle of AoC.

⇧ **2** ⇩ (67% upvoted) · 💬 **5** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1r3kei4/2016_day_13_in_review_a_maze_of_twisty_little/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1r3kei4>

---

**💬 Comments** (8 archived; Reddit counted 5) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 13, 2026, 11:17 UTC

I originally did both parts simultaneously via A*, with a heuristic of "steps <= 50 ? 0 : manhattan_to_goal()" which nicely forces the A* to devolve into BFS for early points before speeding up the later points with steering. But this week, I coded up a pure BFS for both parts - it visits more points, but with less overhead in not having to sort priorities it actually ran faster.

Popcount is your friend. Also, this one is good for practicing lazy evaluation - I patched maneatingape's solution to run in half the time by tracking only a grid of bools updated when a point is visited (only computing whether the point is a wall during that lone visit) instead of computing a full grid of points up front. https://github.com/maneatingape/advent-of-code-rust/pull/40

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r3kei4/2016_day_13_in_review_a_maze_of_twisty_little/o559dr6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o559dr6)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Feb 13, 2026, 12:26 UTC
>
> Yeah, that's how I thought it would go, with a hybrid approach.  It occurs to me that you could answer part 1 once the queue hit 50 steps (instead of waiting for 51).  Because the answer would be the number of things you've processed (with a counter), plus the size of the queue at that point (because with BFS, when you hit ply 50, the queue should be all of the 50s).  With this, you should be able to start the heuristic one ply earlier.
>
> When I do AoC, it's to write code (often trying to do things from memory, like it's a test), and bit count/hamming weight is a classic problem.  It's also an XY solution here... because the actual problem is bit parity which is another classic problem (a library that doesn't have a function for calculating the parity bit seems like an incomplete library to me... write your library maintainer! :)).  Both of these things have really simple and easy to remember approaches, that aren't just the naive one.  And really cool bit hack approaches that can be pulled out if needed.  AoC is my opportunity to do that cool stuff... not the "use a library like at work" stuff.  The parity bit algorithm I use here is easy to derive (all you need remember is that one of XOR's many, many hats is calculating parity), and is the basis of a number of bit hacky solutions I've seen... which typically unroll the loop for a couple steps and then use some table lookup trick.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r3kei4/2016_day_13_in_review_a_maze_of_twisty_little/o55if2c/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o55if2c)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Feb 13, 2026, 09:39 UTC

The procedural maze element added a nice flavour to this puzzle, I thought. The availability of popcount in some language/libraries can make the generation/checking step pretty compact.

Like you I did A\* for part 1 and then BFS for part 2. I don't remember runtime being an issue, so I didn't feel the need to get clever on anything. For mid-month puzzles I tend to prioritise simplicity of the code; the early puzzles are where you can get away with doing stupid or experimental things for amusement, but mid-month is where it's possible to lose hours or days of debugging on something really silly if you make a mistake.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r3kei4/2016_day_13_in_review_a_maze_of_twisty_little/o54ym20/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o54ym20)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Feb 13, 2026, 10:12 UTC
>
> I didn't actually do A*... I did BFS for both.  I added the times to the visited array for part 2.  I didn't bother with a heuristic or priority queue (which fits how I was doing problems at the time... I was really avoiding using libraries at that point, and I still do resist using more than basic ones).  I just noticed the irony of that if I had done A* for part 1, I would have put the times in the visited array and have them for part 2.  I'd be one short line to extend part 1.  It ended up being some small changes so I could do that one short line.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r3kei4/2016_day_13_in_review_a_maze_of_twisty_little/o55265u/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o55265u)</sub>
>
> > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Feb 13, 2026, 10:28 UTC
> >
> > Oops, my mistake!
> >
> > I try to restrict myself to just the standard libraries for the problems and in C++ a [multiset of pairs](https://github.com/codewhippet/AdventOfCodeWhippet-Public/blob/main/AoC2016/Puzzle13.cpp) is a good enough substitute for a proper priority queue for A\*. The Manhattan distance is an admissible heuristic for this puzzle which also helps simplify things a lot.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r3kei4/2016_day_13_in_review_a_maze_of_twisty_little/o553w7b/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o553w7b)</sub>
> >
> > > **[u/Boojum](https://www.reddit.com/user/Boojum/)** · Feb 17, 2026, 20:56 UTC
> > >
> > > Why not a [`std::priority_queue`](https://en.cppreference.com/w/cpp/container/priority_queue.html)?  (Though granted, a `std::set` will do too, since iteration is ordered.  I don't think you need a `std::multiset` here, as you might as well let it dedupe pairs for you.  But the main advantage of the `std::priority_queue` is amortized allocation via the backing `std::vector`.)
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r3kei4/2016_day_13_in_review_a_maze_of_twisty_little/o5xl73l/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o5xl73l)</sub>
> > >
> > > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Feb 18, 2026, 08:19 UTC
> > > >
> > > > It's a fair question! No real reason other than force of habit and programming inertia. My first working A* implementation used a multi set, so that's just what got copied over and over.
> > > >
> > > >
> > > > It's entirely possible I was working with a large state at the time that I didn't want to shuffle around by value, so the allocation pattern of a (multi)set gave me that.
> > > >
> > > >
> > > > I'll swap over to a proper priority queue in future for small states; one of the sub-goals I have with doing AoC is to shake out bad habits. Thank you for the reminder!
> > > >
> > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r3kei4/2016_day_13_in_review_a_maze_of_twisty_little/o60pisq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o60pisq)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Feb 14, 2026, 22:34 UTC

[u/musifter](https://www.reddit.com/user/musifter/) Did you look at my code? Or do great minds think alike? :-)

I found my old Perl code, it uses a lazy/memoizing wall($x,$y) function, a BFS search to find the part1 solution, while recording how many steps I needed to reach each cell. The A\* alternative had been commented out, so Part2 was simply the number of cells reached during the first 50 steps.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r3kei4/2016_day_13_in_review_a_maze_of_twisty_little/o5eyg8u/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o5eyg8u)</sub>
