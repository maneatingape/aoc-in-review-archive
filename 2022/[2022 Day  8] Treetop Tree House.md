# \[2022 Day 8\] In Review (Treetop Tree House)

`Other`

We come across a grove of trees that were planted as a reforestation effort.  And the Elves decide to think about building a tree house, and so we're tasked with finding a good spot.

This problem is a bit like the Skyscraper/Tower pencil and paper puzzle.  Only there the goal is to fill in the grid based on how many can be seen from the outside (with an added Latin square restriction to provide enough constraints).  Here we're going the other way for part 1... we've got the grid, we want how far in we can see.  And for part 2, it's how far can we see in the 4 directions from a tree.

The input is a square grid of numbers, and just looking at it you can see that there is a pattern.  The numbers generally increase up to a circular plateau in the middle.

And looking at my initial Perl solutions... it's really ugly brute force copy-pasta to do all four directions.  For the Smalltalk I did a little better, using a state machine approach on the scan that did forwards and back in the same pass.  I've done a Perl transcode of that that's slightly better to look at:

    for (my $y = 0; $y < $MAX; $y++) {
        my @fore = ([$y, 0]);
        my @back = ([$y, $MAX - 1]);

        for (my $x = 1; $x < $MAX; $x++) {
            my $height = $Grid[$y][$x];

            push( @fore, [$y,$x] )  if ($height > &grid_at( $fore[-1] ));
            shift( @back )          while (@back and &grid_at( $back[0] ) <= $height);

            unshift( @back, [$y,$x] );
        }

        $vis{$_->[0], $_->[1]}++  foreach (@fore, @back);
    }

And copy paste for the other axis.  The basic idea is that fore does the easy scan of just adding each higher tree as we go.  The back scan removes lower trees from the front that the current tree will block before inserting it.  It's not great by any means, but it is at least more interesting.

So, in revisiting things.  I did that transcode, and for part 2, I decided to do a little state machine there too.  Basically using the idea of tracking what we can see behind us.  So I keep an array of size 10 that's the count of the number of trees backwards we can see from that height.  The idea being that when I look at the next tree in the row, I take it's height and look it up and multiply that in.  Then I reset lower heights to 1 (as this tree will block all but itself from the next), and increase the higher heights (that this tree doesn't block).  And since I didn't much have much time to do more today, I copy pasted that 4 times for each direction.  Again, it's just the start of something more interesting.  When looking at puzzles at the end of July to fix up, I had completely missed this one, because the run time was so fast with brute force anyways and it's so early.

⇧ **6** ⇩ (100% upvoted) · 💬 **3** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1vindjz/2022_day_8_in_review_treetop_tree_house/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1vindjz>

---

**💬 Comments** (3 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 8, 2026, 11:42 UTC

The naive brute force for an n\*n grid is O(n<sup>3</sup>) - for every n<sup>2</sup> point, run 4 O(n) loops to learn how far that point can see. If you instead measure by input file size m, that's O(m<sup>3/2</sup>). But when you use an array of 10 best heights to learn the right value for each point along a row or column, that is O(1) effort per point, or O(m) overall effort (basically making 4 passes over the file, and where you can combine passes into one loop structure since the loop lengths are identical).

Of course, the fast version requires more storage - but you CAN get away with a single u64 for an array of 10 heights with 6 bits per height (although the max you could see in a 99\*99 grid is 98, Eric's inputs have enough generational structure that you won't ever see further than 63 trees in any one direction), at which point a few shifts and masks can update all 10 trackers in one expression. My m4 implementation used a stack instead of SWAR bit manipulations, but still completes in 340ms.

Or you can do something crazy like me, and write an m4 solution that is O(n<sup>5</sup>) in runtime (or O(m<sup>5/2</sup>) in file size), since I reread the entire in-memory file contents for every grid point that I look up (m4 substr is not the most efficient way to read a byte at a time, but it golfs well). With a painfully slow runtime of 55 seconds, I  golfed this down to 336 bytes:

    define(m,_(1?s($3)-$@0)_(1?s($3)+$@0))define(s,`,substr('include(I)`,eval(
    $1),1),$1,')define(_,`ifelse($#,2,`eval($1+($2-$1)*($2>$1))',$2,,`,~-
    $7,!$7',$#,9,`$2*$4*$6*$8),+!($3*$5*$7*$9)',$1,,`_(eval($2<$5)?$@)',
    $1,1?,`_(s($3$4)$4,$5,,-~$7)',$1,0?,`,$7,1',$1,-1,`_($3,0) $2',`_(
    decr($1),_($2,_(m(100s($1))m(1s($1)))$3)')')_(9899,0,)

The golf is hard-coded to input files, but you can do `sed 's/100/6/; s/9899/29/' <day08.golfm4 | m4 -DI=example -` to run the 5\*5 example instead.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vindjz/2022_day_8_in_review_treetop_tree_house/p2g08e3/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p2g08e3)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Aug 8, 2026, 11:48 UTC

I remember discussing this particular puzzle with my co-workers at Cognite (we had a Slack channel with a thread per day, not to be opened until after you solved it). I believe those guys who used python with the matrix libraries had the easiest time?

Anyway, my solution for part2 was very similar to [u/musifter](https://www.reddit.com/user/musifter/) , with brute force Perl iterating across from all four edges.

Looking at it now, a trivial Rust translation would use a flat array for the grid, instead of a hash indexed by "$y,$x". Besides this it could use the exact same algorithm.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vindjz/2022_day_8_in_review_treetop_tree_house/p2g16vt/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p2g16vt)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Aug 8, 2026, 15:00 UTC

I think this puzzle is a great introduction to prefix maximums and the whole family of prefix sum type algorithms.

It's still more than do-able with a total brute force approach, but it's going to be immensely satisfying for people coming across these types of algorithms for the first time.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vindjz/2022_day_8_in_review_treetop_tree_house/p2gzhya/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p2gzhya)</sub>
