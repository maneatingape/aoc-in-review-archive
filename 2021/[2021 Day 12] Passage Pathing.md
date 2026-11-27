# \[2021 Day 12\] In Review (Passage Pathing)

`Other`

With the navigation system broken, we decide to do the pathing ourselves.  And to do that we decide we need to find all the paths to determine the best one.

And so we get a graph search problem.  The input is a list of undirected edges, one per line, with two-letter identifiers (except for "start" and "end").  Case of the identifier is used to give the size of the cave.  The graph isn't overly large... my input only has 24 edges.  It's a natural extension of the examples in the description that go from 7 to 10 to 18.

For part 1, we want a count of paths from start to end, with the added condition that small caves can only be visited once.   And so I naturally just went with a basic DFS with recursion.  The extra condition just means that I track when I visit small caves (and don't both tracking the big cave visits):

    $visit{$loc}++ if ($loc eq lc($loc));

    foreach my $neigh (@{$Graph{$loc}}) {
        next if ($visit{$neigh});
        $ret += &recurse_path( $neigh, %visit );
    }

Yeah, I'm copying and passing a hash around, but the graph is small.  It still returns immediately, although I can make a bit faster by making that list global.  Which is ultimately what I did for my dc solution, where copying an array like this is non-trivial.

The problem description mentions that small caves behind other small caves can be pruned (you can't get back out).  But that really didn't make much difference for me.  There's just not a lot of pruning to be had with a small graph, and the added work of doing it has some cost.

For part 2, we're allowed to visit a single small cave twice (or not).  This essentially adds one-bit to the state... whether the current search state has used its double already.  There's many ways to add this, but you do need to be careful (and we get a bunch of tests to make sure you get it right).  For Perl, I just took the above and extended it, still working with marking the current node visited (adding checking if it's a double to turn that bit on), and then I add the double as `next if ($visit{$neigh} && $double)` to prune the bad moves.

With Smalltalk, right from the start, it was a slightly different take, with the visited marking all happening when doing the neighbours.  

The dc solution for this one has been waiting a long time.  It was a combo breaker, since Combo Breaker at the end of last year, but now I've filled the hole.  I had initially had just built the graph.  And the way I did that was to first turn the input into ASCII hex... I turn "start" and "end" into "@s" and "@e" so everything is two characters.  And then all the lines just become two 16-bit hex numbers.  A really nice thing about doing this is that dc does have the `P` command which treats a number as a string and will output these 16-bit numbers as the identifier string, which is great for debugging.

For doing the lists of adjacent nodes, I string them together as base-65536 numbers (the numbers in the code are all hexadecimal... it makes it easy to write... 4073 is `@s`, 4065 is `@e`, 65536 is 10000) to store them, and pull them apart with divmod `10000~` to iterate over the list.  Doing stuff like this in the year, ultimately prepared me for Day 24.

As stated, I do use a single global visited list, modifying it before and after recursive calls.  Part 2, basically works like this (which does make for a slightly faster solution in Perl too):

    foreach my $neigh (@{$Graph{$loc}}) {
        next if ($double + $Visit{$neigh} > 1);

        my $isSmall = ($neigh eq lc($neigh));
        my $newDub  = ($double + $Visit{$neigh} > 0);

        $Visit{$neigh} += $isSmall;
        &recurse_path( $neigh, $newDub );
        $Visit{$neigh} -= $isSmall;
    }

With `$Visit{start}` initialized to 2, to prevent re-entering it.

    echo -n "Part 1: "
    perl -pe's#(\w)\w{2,}#\@$1#; s#-##; $_=sprintf("%X%X %X%X\n", map{ord} split(//))' <input | \
        dc -e16i -f- -e'[d3Rd3Rd;g10000*3R+r:gd;g10000*3R+r:gz0<L]dsLx[lc1+scq]sE[d100/60-d.2-/rd_3R:vlRx0r:v0]sA[d4065=Ed;g[10000~d;v0=As.d0<N]dsNx+]sR4073d1r:vlRxlcp'

    echo -n "Part 2: "
    perl -pe's#(\w)\w{2,}#\@$1#; s#-##; $_=sprintf("%X%X %X%X\n", map{ord} split(//))' <input | \
        dc -e16i -f- -e'[d3Rd3Rd;g10000*3R+r:gd;g10000*3R+r:gz0<L]dsLx[lc1+scq]sE[d100/60-d.2-/d3Rdd;vdld+d.2-/Sd4R+r:vlRxd;v3R-r:vLd]sA[d4065=Ed;g[10000~d;vld+2>As.d0<N]dsNx+]sR0Sd4073d2r:vlRxlcp'

It's still not quite perfected, but this quick job came out better than I thought it would.

⇧ **3** ⇩ (100% upvoted) · 💬 **2** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1uubjmc/2021_day_12_in_review_passage_pathing/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1uubjmc>

---

**💬 Comments** (2 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 12, 2026, 10:36 UTC

I got the part 2 star using m4 that ran for 9 seconds on a DFS that literally explored every path. Then based on a megathread hint, I added memoization. Instead of visiting every path directly, my revised code asks the question "how many paths to the end are possible when entering a given node with the current state" then building up the answer for each node by adding a bit (or two in the case of a small cave being selected for the second visit) to the state and summing the counts from the same question asked to its neighbors; the memoization avoided redundant work when visiting the same subsolution from more than one earlier state. With only 24 caves, a packed integer holding 25 bits was sufficient for state (mapping each cave name to a bit the first time the parse encounters a new name) And that got the runtime down to 40ms. In languages more powerful than m4, a 26x26 array is sufficient to serve as your perfect hash to convert names to bits.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uubjmc/2021_day_12_in_review_passage_pathing/ox26o7u/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ox26o7u)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jul 12, 2026, 10:43 UTC
>
> Yeah, as part of my experimentation with the pruning, I also threw memoization on the function.  Which also did so little it didn't matter (in fact, both of them increased the time for the smaller examples).  The only optimization that moved the needle at all for Perl was going to a global visited array.  It'd be more noticeable with slower languages or measuring at a much finer level.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uubjmc/2021_day_12_in_review_passage_pathing/ox27jtr/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ox27jtr)</sub>
