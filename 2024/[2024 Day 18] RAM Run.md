# \[2024 Day 18\] In Review (RAM Run)

`Other`

Today we find ourselves digitized and inside a computer again.  The User isn't dropping games on us, just going straight for corrupting data because they misunderstood what a PDA was (and not in a good way, like Public Display of Affection or Personal Digital Assistant).

The input is a list of memory cell coordinates (3450 in my input) to a square 2D grid with coordinates from 0 to 70.  These represent the locations that get corrupted (one per nanosecond), and our task is to get The Historians from the upper left to the lower right safely.

Part 1 is just a simple path finding... after the first 1024 have fallen, find the shortest path.  If you print out the grid, you'll see that at this point, it's basically drawn a bit of maze from the corners with a gap in the middle to cross.  Narrow mazes like this are quickly transversed with basic BFS, so no need to be fancy.  Note that the latter part of the input ultimately fills in a lot more than just a maze.

In part 2 we want to find the first dropped block that permanently cuts us off from getting to the end point.  For my initial solution, I did just took part 1 and continued with it.  Given the path we found, I just kept dropping blocks until one landed on that path:

    next if (!exists $path{$pos});      # fell off the path, still unblocked

When that happens, I recalculate the path.  If I can't, that's the solution.  Very simple and is going to work... and it's not absolute brute force (trying to find a path after every drop).

To improve things for Smalltalk, I loaded the input into a class called TimeGrid.  The internal TimeGrid structure is one where the cells contain the time they become impassible.  And so I can set a time and searches will treat cells with values less than that as walls.

    " Get status of point at current time "
    at: pt [
        ^((grid at: ((pt y + 1) * dim x) + pt x + 2) <= time) ifTrue: [$#] ifFalse: [$.]
    ]

Note that I'm also doing the grid internally as a flat array (faster and cleaner for Smalltalk).

Because I was taking things easier in 2024, I just used this random access of the grid by time, to do a binary search over the space:

    " Binary search for first blocking drop: "
    range := (timeStart + 1 to: input size).
    [range size > 1] whileTrue: [
        range displayNl.
        mid := range at: range size // 2.

        path  := (grid time: mid) getRoute.
        range := (path isNil) ifTrue:  [range first to: mid]
                              ifFalse: [mid+1 to: range last].
    ].

This was good enough to be faster than the Perl.  But I did make a note about what I ultimately wanted to do with this, and later got around to doing that.  And that is a dynamic programming/single-pass BFS deal.  Where the state tracks the minimum time a block hits the path that state represents.  We can take that and use it to track the maximum of those values for a cell in the visited array (thus getting the latest time that cell is available).  And so we get a tabulation where we ultimately get our answer in the visited cell of the end point.  Here's the key section of the BFS loop in the Perl version:

    # reduce path's time to Grid's if it is lower:
    my $min_time = min( $time, $Grid[$pos->[0]][$pos->[1]] // ~0 );

    next if (defined $visit[$pos->[0]][$pos->[1]] and $min_time <= $visit[$pos->[0]][$pos->[1]]);
    $visit[$pos->[0]][$pos->[1]] = $min_time;

    foreach my $neigh (map {[$pos->[0] + $_->[0], $pos->[1] + $_->[1]]} @Dirs) {
        push( @queue, [$neigh, $min_time] );
    }

I also have a slightly more complicated version of this, where I track number of steps taken in the state and use that to prune when it's `>=` the value in the current tile (ie it'd be a wall by then).  It also has a prune for hitting the end point (after writing to the visit array... we want the answer).  However, with measuring with the command line `time` these don't actually show any improvement (in fact, often it's slightly slower).

But things don't end there, because I made an additional note about a solution type I had seen posted.  One that's based loosely on the famous proof that the game of Hex must have a winner.  In this type of solution we add borders of one colour to the top and right, and a second colour to the bottom and left.  As we drop cells, they take on the colour of the cells they're connected to (so there's an invariant that cells connected to an edge have that edge's colour).  But if the dropped cell is adjacent to cells of both colours, then we've just completed a path between the coloured edges.  And if that exists, then no path from start to end remains.  I had some fun working out the details of that today (I used bits for the colours) and coding it, and it really does come out nice and tight once you get it right, and it's blazingly fast compared to the other methods.

And so we have another great problem where there's a lot of approaches.

⇧ **4** ⇩ (100% upvoted) · 💬 **14** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1x8v85a/2024_day_18_in_review_ram_run/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1x8v85a>

---

**💬 Comments** (14 archived) · Sort by: **Top**

---

**[u/Boojum](https://www.reddit.com/user/Boojum/)** · Oct 18, 2026, 10:48 UTC · edited Oct 18, 2026, 11:06 UTC

I agree.  This was a really nice little puzzle!

My first implementation, I iterated BFS and just brute forced this to get my stars.  Then I switched that to the binary search that you mentioned, and saw a huge speed up.

But I later tried an alternative using what was basically that Hex approach that you mentioned.  I did it using disjoint sets rather than bit sets, and it can be done super efficiently that way - not quite linear time but close.  I started by adding elements for grid cells just off the border of the map, connecting the cells off the top and right sides to a single "UR" element together and the ones off the bottom and left to a "LL" element together.

Then, I iterated through the list of bytes, adding them to the disjoint set and merging the new element with any previously added bytes around it in an 8-connected neighborhood.  The first byte that merges the UR element to the LL element this way is the answer.

Just as a slight visual aid for the "Hex" approach done that way, here's an example showing the elements of the sets and some merges that create a complete chain that blocks the upper left from the upper right, with the UR and LL elements having been merged into the same set due to the chain:

              +---+---+---+---+-----+--UR
              |   |   |   |   |     |
              #   #   #   #   #     |
               \  |\ /|  /          |
            +---\-|-X-|-/-------+   |
            |    \|/ \|/        |   |
        +-# | .   #---#   .   . | #-+
        |   |     |  /          |/  |
        |   |     | /           /   |
        |   |     |/           /|   |
        +-# | .   #   .   .   #---#-+
        |   |                / \|   |
        |   |               /   \   |
        |   |              /    |\  |
        +-# | .   .   .   #   . | #-+
        |   |             |     |   |
        |   |             |     |   |
        |   |             |     |   |
        +-# | .   #   .   #   . | #-+
        |   |     |\     /      |   |
        |   |     | \   /       |   |
        |   |     |  \ /        |   |
        +-# | .   #---#   .   . | #-+
        |   |    /|\ /|\        |
        |   +---/-|-X-|-\-------+ <-- Grid border
        |      /  |/ \|  \
        |     #   #   #   #   #
        |     |   |   |   |   |
    LL--+-----+---+---+---+---+

And in Python, borrowing the `scipy.cluster.hierarchy.DisjointSet`, my complete solution to Part 2 with that approach was:

    import fileinput, scipy.cluster.hierarchy

    w, h = 71, 71

    d = scipy.cluster.hierarchy.DisjointSet( [ "UR", "LL" ] )
    for x in range( w ):
        d.add( ( x, -1 ) ); d.merge( ( x, -1 ), "UR" )
        d.add( ( x,  h ) ); d.merge( ( x,  h ), "LL" )
    for y in range( h ):
        d.add( ( -1, y ) ); d.merge( ( -1, y ), "LL" )
        d.add( (  w, y ) ); d.merge( (  w, y ), "UR" )

    for l in fileinput.input():
        x, y = tuple( map( int, l.split( "," ) ) )
        d.add( ( x, y ) )
        for ay in range( y - 1, y + 2 ):
            for ax in range( x - 1, x + 2 ):
                if ( ax, ay ) in d:
                    d.merge( ( x, y ), ( ax, ay ) )
        if d.connected( "UR", "LL" ):
            print( "%d,%d" % ( x, y ) )
            break

<sub>⇧ **5** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x8v85a/2024_day_18_in_review_ram_run/phh2mw7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phh2mw7)</sub>

> **[u/Boojum](https://www.reddit.com/user/Boojum/)** · Oct 19, 2026, 02:57 UTC
>
> Okay, I got nerd-sniped today and spent a fair chunk of my Sunday here converting my Part 2 disjoint set solution to C++ and then carefully optimizing it.  I think I started with in somewhere in the 30- or 40-something us range and now have it down to about 11.1 us according to my (admittedly pretty adhoc/non-scientific) timing loop!
>
> [Code](https://topaz.github.io/paste/#XQAAAQA+CQAAAAAAAAAX4HzGbC+WyMsj/gceekhEdRhfXAPwtYoFvzMVrmilLToG5ZGVTTUPMWN72dpZuMpA0WziGEuYImY3zSFcgeIuEoPn+XLf74ikqO1R69GCfhgMH1ng8drUMxAvy0syz+hi3bCRu0assEow15I3bjTHUjDQyZ4LvTO3h7eAZjEFgSfhmOTgjCVbXTWG+/PhNIyS3RcKPdpzIT1ZwqvxUnCVUDv5pRY813u9WGHmtCtio9WQiLE9tIRZAzw6uwQ5099vqk/oBeqeCDQUkmmNh42Es/47YNlqLshCKcMNpySi4NIDLVwhsmh3IkV7Z9zjZDAUt4uR+YRl9Q8XIqrFu4WK6Ot6V5ypXQ7soSlgqQRXJ0IV93ZH5oNgku2sy83ATJY1bvFgIW45AZv5XhGiInLHZ6BoOkGtDWIMZV/uGr99wfaqBtl5frc1KQO2h7gCj6uU0rhsOOImw/4a5CZnn1z3qG7l5xcpGSkjj1U/rG8wZPBjWzAcUOiWEm3PwFGybjZORgxWPk9JzCh4z2WeU3Q+1L0oadkS9lhl20C5dHMRGZOH3D4edon00frxY8cPrBnMAmewfQzGgGnnbyRw9Tl28ZTAhz9mYD75G2x3w4jlx33OQTsHD0xR5JeJCczyQtUYIFwghQITZrkdTgkNeJOTbIm+wgh7BlhqwXwuG7ZCSYFJ7z31Oj2Kvkc4YEcPS9a8Dkht9xTv8iL7Pl23g7dNgiOFO+6iXPEhfFtYK9NMSoOcm25yMEvS3kH4MenZj54DLVOx5t0GMEhaeuDiNxoehVNgaOBhrn4LMSp4wKNH3E7uVKHwuv0qTz/P3J8v2u5NH74uuIvat+1OPpUupxq5/ibeo3Uj0BjoMEa2qw7z/cle0AdK/MrX7Y84xm/olnqQiOXp9JP/XVDQ1xJpBa2oGfJY281A7rrR7GNBscP8yVaqfhg5nIHTpF6MPFETaG6JqX5onSrJJBZf47VseTivwi4SsrCdgqfwhLXiXZ8mQSc1u5s3GvNMGuDkjyz90Ogg)
>
> For a comparison, I tried [/u/ednl](https://www.reddit.com/user/ednl/)'s 18.c just now and it reported about 21.0 us on my machine after I commented out Part 1 and compiled it with Clang.  (Clang gave me about 0.5 us better times on it than GCC.)
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x8v85a/2024_day_18_in_review_ram_run/phmgipx/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phmgipx)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 19, 2026, 07:31 UTC
> >
> > Very nice. I get 12.3 µs for your code without changes and compiled as directed, or 12.1 µs if I change it to 1000 internal timing loops and my external bash loop to start the program many times. This might be a quirk of the architecture, maybe it throttles down very fast and doesn't throttle up immediately. But 12.3 or 12.1 is a small difference anyway.
> >
> > If I bring my parsing outside the timing loop, like you, and comment out the part 1 bfs, I get 10.6 µs for my 18.c with the repeated bash loop. So still a little faster despite my very basic recursive floodfill. I'm not sure where the difference is, maybe because the dataset is small, basic works. Or maybe the flat array with single indexing is that much faster. Your approach seems more robust for different scenarios, I'd probably have to adjust manual parameters.
> >
> > One long bash line:
> >
> >     m=99999999;for((i=0;i<20000;++i));do t=$(./18_boojum < ../aocinput/2024-18-input.txt 2>&1 1>/dev/null|awk '{print $2}');((t<m))&&m=$t&&echo "$m ($i)";done
> >
> > where `2>&1` means: move the timer output van stderr to stdout for further processing, `1>/dev/null` to discard the 1000x repeated solution output, awk to extract the second field (must be an integer value, so use format `%.0f`), and the for-loop to get a minimum value from many tries.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x8v85a/2024_day_18_in_review_ram_run/phnhupe/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phnhupe)</sub>
> >
> > > **[u/Boojum](https://www.reddit.com/user/Boojum/)** · Oct 19, 2026, 08:14 UTC
> > >
> > > Thanks.  I've also debated adding warmup loops and cooldown waits, and automatically reporting the minimum time across tries.  But I've dealt with that kind of thing at work recently, and this supposed to just be a bit of fun.
> > >
> > > Still, now I'm curious to try implementing the recursive floodfill, since it's clearly a competitive alternative for this puzzle.  But then again, I'm also pretty satisfied with a solution on the order-of-magnitude of 10 us at this point.
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x8v85a/2024_day_18_in_review_ram_run/phnmumb/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phnmumb)</sub>
> > >
> > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 19, 2026, 08:31 UTC
> > > >
> > > > Yeah, we're pretty much at the same speed now and it's fun that they are two different solutions from the same basic idea. I totally get keeping work out of free time, that is the sane way.
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x8v85a/2024_day_18_in_review_ram_run/phnot40/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phnot40)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 18, 2026, 18:11 UTC

I hadn't originally solved this because a) I got a bit tired of all the grid puzzles, and b) I think on the day I misread the description and had out of the blue assumed that the bytes were dropping one at a time in sync with every step of the grid walk ("every nanosecond"), and I thought that was too much fuss. Or was that a puzzle from another day...?

In any case, I had a better look, thought it was doable after all and that the "game of Hex" based solution was neat, so I even did part 2 first. For [/u/maneatingape](https://www.reddit.com/user/maneatingape/) , runtimes are: M4 20.2 µs, M1 32.4 µs, Pi5 103.3 µs. So perhaps this type of solution for part 2 is faster? https://github.com/ednl/adventofcode/blob/main/2024/18.c

So just one BFS for part 1, but floodfill where needed for part 2, which is kind of the same. Haven't checked how many floodfills and how deep they went.

    // Connect neighbouring unconnected bytes to either top-right or bottom-left
    static void flood(const unsigned ix, const unsigned side)
    {
        for (unsigned i = 0; i < 8; ++i) {
            const unsigned k = ix + nb8[i];
            if ((map[k] & 7) == CORRUPT) {  // unconnected byte
                map[k] |= side;
                flood(k, side);
            }
        }
    }

<sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x8v85a/2024_day_18_in_review_ram_run/phjioeg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phjioeg)</sub>

---

**[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Oct 18, 2026, 12:11 UTC

My [part two](https://github.com/maneatingape/advent-of-code-rust/blob/main/src/year2024/day18.rs#L72) was 3x faster than part one because the search space was more constrained. It used an incremental BFS from the origin. All blocking coordinates are popped off a heap in reverse time order, the last coordinates that allows the exit to be reached is the answer.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x8v85a/2024_day_18_in_review_ram_run/phhe431/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phhe431)</sub>

> **[u/Boojum](https://www.reddit.com/user/Boojum/)** · Oct 19, 2026, 03:04 UTC
>
> I don't have Rust and am not a Rust user, but I'm curious if you have a breakdown of the Part 1 and Part 2 times.  I see from your README that you're at about 42 us for this puzzle.  Does that mean ~30 us for Part 1 and ~10 us for Part 2?  I had fun today porting my disjoint set solution for Part 2 from Python to C++, and after a lot of benchmarking, it's down to about 11.1 us (not counting parsing) on my machine.  So I'm curious about comparisons with other fast solutions.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x8v85a/2024_day_18_in_review_ram_run/phmhn5q/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phmhn5q)</sub>
>
> > **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Oct 19, 2026, 07:31 UTC
> >
> > [Source](https://github.com/maneatingape/advent-of-code-rust/blob/main/src/year2024/day18.rs). Raw timings:
> >
> >     test year2024::day18::parse_bench ... bench:      13,494.57 ns/iter (+/- 267.85)
> >     test year2024::day18::part1_bench ... bench:      19,811.98 ns/iter (+/- 423.82)
> >     test year2024::day18::part2_bench ... bench:       6,994.72 ns/iter (+/- 249.37)
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x8v85a/2024_day_18_in_review_ram_run/phnhrz8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phnhrz8)</sub>
> >
> > > **[u/Boojum](https://www.reddit.com/user/Boojum/)** · Oct 19, 2026, 08:07 UTC
> > >
> > > Oh, very nice, thanks.  7 us for part 2 is impressive!
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x8v85a/2024_day_18_in_review_ram_run/phnm0l0/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phnm0l0)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 18, 2026, 07:20 UTC

This was indeed a really nice puzzle!

Perl used my standard array of lines with guards, then simply did part1, BFS found the path length. I also wrote a version of BFS that returned a hash with the path cells, with the intention to simply drop bytes in part2 until one hit the path set, then retry, but decided to go for a binary search instead, since that was faster.

(It is possible that I first used the "drop until a byte hits path", since my binary search solution used bfs\_path() after the first 1024 drops.)

I wrote my Rust code a year later, without looking at the Perl, and (besides using a flat map) ended up with exactly the same algorithm, except no bfs\_path(), just a plain bfs() using a VecDeque<> of upcoming moves, instead of a PriorityQueue<> which would be overkill for BFS.

I considered using a local search around a byte dropped on the path: If the surrounding cells are free, then just go on. This was based on how the partially filled maze looked after part1: Any bytes dropped in the central open area cannot block anything.

Last night I visualized how I would solve the maze manually, and that basically comes down to edge color idea: Find a drop that is in a choke point between walls connected to opposite corners.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x8v85a/2024_day_18_in_review_ram_run/phgdrul/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phgdrul)</sub>

---

**[u/TheZigerionScammer](https://www.reddit.com/user/TheZigerionScammer/)** · Oct 18, 2026, 12:08 UTC

I had first considered doing a BFS after ever tile drop but since at this point we had just done day 16 which taught me to keep path histories I decided to do what you did and only redid the BFS after detecting a block fall on the previously seen best path. I never thought about doing a binary search until I read through the megathread but the number of BFSs my program had to do was pretty comparable to the number of BFSs that had to be done by others with a binary search.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x8v85a/2024_day_18_in_review_ram_run/phhdn4x/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phhdn4x)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Oct 18, 2026, 17:15 UTC
>
> For my input is was the difference between finding 31 paths and 11.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x8v85a/2024_day_18_in_review_ram_run/phj5a0o/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phj5a0o)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Oct 18, 2026, 13:45 UTC

I got my stars by doing a binary search of BFS flood fills (12 iterations since the part 2 answer has 12 bits). Then I used an idea from the megathread - a single incremental BFS for part 2, initially with all tiles blocked, coupled with a maxheap of the times encountered along the way. Each time the BFS runs out of cells to visit, the maximum time encountered so far is the chokepoint the path must go through, so restart the search from that location and all tiles larger than that time unblocked, until enough is unblocked to reach the end. This cut my runtime from 180ms to 110ms (fewer BFS but more complexity in what the BFS is tracing).

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x8v85a/2024_day_18_in_review_ram_run/phhut4j/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phhut4j)</sub>
