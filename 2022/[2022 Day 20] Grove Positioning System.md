# \[2022 Day 20\] In Review (Grove Positioning System)

`Other`

Still unable to contact the Elves with communication device, we turn to trying to decrypt the star fruit grove's coordinates from a file on it.

And so we get a ring structure puzzle.  Which was a pleasant break from the previous day.  In fact, for the Perl solutions, I just went with array splicing:

    @list = map {[$_, $list[$_]]} (0 .. $#list);
    
    for (my $i = 0; $i < @list; $i++) {
        my $idx = 0;
        $idx++  until ($list[$idx][0] == $i);
    
        my $item = splice( @list, $idx, 1 );
        splice( @list, ($idx + $item->[1]) % @list, 0, $item );
    }

The elements of the list are a pair of the ordering index and the value.  Brute force search to find the next one in the order, and then splice it out, and the in at the destination.  To get the final sum, I search for the zero and get the three values I need with `sum map {$list[($zero + 1000 * $_) % @list][1]} (1 .. 3)`.  Nothing fancy about this at all.  It's simple, and for part 2, slap a `foreach (1 .. 10)` around it.  It slows down a bit... to 12s on the old hardware, but that is very tolerable for getting a solution with very little work.

For a fast version of it, I did a C version with actual pointers and structures.  Doubly-linked ring and an array to track the order (which could have been a separate second constant single-linked ring in the structure if you wanted).  Instead of modular indexing (because I wasn't maintaining a list), I just walked the ring using modular arithmetic to shorten the length... and since both directions are needed anyways, I'm already set up to "choose the shorter way".  The ring size is only 5000, so the most we ever need to walk is 2500, even if the numbers are 800 million times larger in part 2.

So, this is a good break day after the past few, and leading into the final stretch.

⇧ **1** ⇩ (60% upvoted) · 💬 **4** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1vtdose/2022_day_20_in_review_grove_positioning_system/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1vtdose>

---

**💬 Comments** (4 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 20, 2026, 15:06 UTC

This one was fun for me. I solved both stars on the day of the release, using a circular doubly-linked list. My first commit always ran forwards, but I cut runtime in half once I utilized the bidirectionality of the list by picking the direction with fewer moves (still O(n) effort per move, but with a smaller coefficient). I also got tripped by the fact that searching for 1000 nodes past the index needed %cnt, but moving a node required %(cnt-1) (while the node is being moved, the size of the list is one smaller). For once, I even commented my code a bit: each move involves 6 link rewrites: `s(a,b,i,d,e) turns a<=>i<=>b, c<=>d into a<=>b, c<=>i<=>d`; plus a mention that I had to special case moving back into the same spot (ie. don't break the list when a,b == c,d). However, the total runtime in m4 was 72 seconds, and I left myself a note in the git commit that stated that shortly after getting my star, I browsed the megathread and saw other people having O(sqrt n) or even O(log n) effort per move, so my solution was ripe for optimizing. That said, I was still so buried in completing other tough days that it wasn't until January that I got to revisit this one.

My next version was the O(sqrt n) effort, done by creating an array of 72 bins initially with a singly-linked list of 70 elements each.  Each move can then skip past bins based on their size until finding the bin that needs to be updated; so instead of an average search needing to crawl through 1250 links (the average size of a movement capped to half of the entire list), I instead had to search forward by an average of 36 buckets and then 35 elements within the target bucket. Of course, the distribution is not completely uniform, so some buckets became much more full than others, but with only 10 rounds of mixing, performance thankfully did not degrade down to all elements landing in one bucket. My first cut at this algorithm took 12 seconds runtime, quite a bit faster than my original O(n)-move solution (although I did go back and revisit that one to use m4 more efficiently, and it can now complete in 27 seconds.  Tracing this algorithm shows about 1.9 million bucket sizes read, and about 2.8 million iterations within a bucket.

I then wanted to try an O(log n) approach, since as n gets larger, O(log n) is appreciably smaller than O(sqrt n). But m4 does not have any native binary tree object, so that meant I got to implement one from scratch. After a bit of wikipedia research, I decided that I wanted a self-balancing tree (as otherwise the tree runs the risk of just devolving into a more expensive O(n) walk than my circular linked list), but in my wikipedia research, found the [WAVL tree](https://en.wikipedia.org/wiki/WAVL_tree) first documented in 2015 as sounding nice. A WAVL tree is a superset of AVL (all valid AVL trees are also in WAVL form; but a WAVL tree permits a node with children differing by height 2 in addition to the max difference of 1 permitted by AVL, so not all WAVL can be trivially converted back to AVL); and a subset of Red-Black (all WAVL trees can be treated as Red-Black by interpreting the node ranks as coloring data, but not all valid Red-Black trees are directly in WAVL form).  An AVL tree requires more node rotations than Red-Black, but gains as a result a tighter guarantee: an AVL tree never has to go through more than 1.44\*log n links from root to any leaf, while a Red-Black tree gets by with fewer rebalancings but can only guarantee a maximum bound on link traversal at 2\*log n links.  WAVL merges the tighter tree height of AVL and the fewer node rebalancings of ed-Black, so I gave implementing it a try.

On my first cut of a WAVL implementation, I assigned every node a key equal to 400000 times its initial position, and then when moving, I found the spot in the tree where the node would move, and assigned the moving node a new key based on the average of the keys between its two new neighbors. This is O(log n) work per node move (both in finding the destination, removing the node from its old spot, and inserting it in sorted order into its new spot), and the keys remained unique enough that I could complete a full mix without collisions; but ran into collisions within 4 mixes - so my code did ten iterations of one mix, then an O(n) inorder read of the resulting tree to rebuild a new tree for the next round with keys restored back to full precision. Later, I decided to ditch the keyed approach altogether, and instead modify my WAVL algorithm to track only the number of children below a node (ie. instead of branching left or right based on the target key being higher or lower than a parent node's key, I branch left or right based on whether the size of the left subtree would contain the position in question).  This modification means that every tree modification now performs O(log n) size updates (the leaf node and every one of its parents gets to track a new size) in addition to any rebalancings. Tracing the code sees 1.6 million node size updates, which is fewer tree operations than what my O(sqrt n) bin algorithm had. On the other hand, my bin algorithm had fewer macros to track per node (each node only knows its current bin and next neighbor, and each bin knows its current size and next bin), while my AVL tree requires a lot more bookkeeping per node (each node tracks 5 variables: parent, left, right, parity, and size). Still, since the algorithm has less overall complexity, my runtime came in at 10.0s, beating my 12-second O(sqrt n) approach, so it paid off for me.

Browsing maneatingape's repository, I see that it currently favors the O(sqrt n) approach, although with 256 bins with an initial 20 elements (smaller bin size lets him get away with SIMD O(1) lookup of a number's offset within a bin, rather than a linear crawl); although he [previously used](https://github.com/maneatingape/advent-of-code-rust/commit/0d4b14a451c953066c64ba8c4372602e45d23d6a) an O(log n) approach for an [Order statistic tree](https://en.wikipedia.org/wiki/Order_statistic_tree) but did not focus on node rebalancing; it could be that with a better tree algorithm, his time could still be improved; but the moral of the story remains that at just 5000 elements, n is still small enough that a larger coefficient of effort to keep track of the bookkeeping for O(log n) may outweigh a lighter-weight O(sqrt n) solution.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vtdose/2022_day_20_in_review_grove_positioning_system/p4u57x5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p4u57x5)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 20, 2026, 15:16 UTC
>
> One algorithm I saw mentioned in the megathread but which I never tried was a [skip list](https://en.wikipedia.org/wiki/Skip_list). askalski's [implementation](https://github.com/Voltara/Advent2022Day20/blob/main/day20.cpp) appears to be along this vein, where the data is split into heirarchies of how many elements can be skipped to get down to the next level, and where he periodically does an O(n) pass to rebuild the hint table to regain O(log n) performance.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vtdose/2022_day_20_in_review_grove_positioning_system/p4u7qyd/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p4u7qyd)</sub>
>
> > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Aug 20, 2026, 16:29 UTC
> >
> > As soon as you mentioned bucketing I thought "sounds a bit like a skip list". That's an algorithm I haven't coded up either but it's always sounded interesting; I might give it a go when I get round to revisiting this one, assuming the memory requirements for multiple pointers per node don't balloon the footprint too much
> > .
> >
> > Bucketing sounds like a nice memory efficient speed up though, so that'll be a good fallback.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vtdose/2022_day_20_in_review_grove_positioning_system/p4uotn5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p4uotn5)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Aug 20, 2026, 21:55 UTC
> >
> > I have considered skip lists many times, and actually implemented a few, but this was NOT one of them, my code was a bit more verbose version of the Perl [u/musifter](https://www.reddit.com/user/musifter/) describes:
> >
> > A single array, linear search and splice() operations to move elements resulted in 2 + 80 seconds(!) of  runtime for the two parts. :-(
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vtdose/2022_day_20_in_review_grove_positioning_system/p4wrr5x/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p4wrr5x)</sub>
