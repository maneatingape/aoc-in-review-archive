# \[2017 Day 7\] In Review (Recursive Circus)

`Other`

Today we have to help with the balancing of programs forming a tree-structure tower.

The input isn't in a convenient order.  This could provide some problems for beginners on where to start.  For me, I'm just going to build the tree in hash table, so the order doesn't matter at all.   But, those not doing that, it's good that the first part is to find the root (which is a good place to build a tree from if you needed that).  And there are lots of ways to ferret that out without really doing work on the tree... for example, one property of the root is that it's not a child to anyone.  So it's the only thing that won't be to the right of a `->` in the input.  Since I built the tree first, I just did it with parent links and took a random one and tracked it up (using the property that the root has no parent).

As for part 2, I could see this overwhelming some people.  It does go through an example pretty clearly of exactly the situation you need to look for.  To get the weights of at a node you do need the weights of all subtrees from it, so we're taking a a weighted leaf count recursion (as hinting in the title... recursion is good for this problem).  Instead of just summing them to return though, you also need to compare the weights of all the child subtrees... when you get a mismatch you know that one of those children is the problem.  And, I'm pretty sure that for all input (much like in the example given), this happens at a node with three or more children (mine occurred at a node with 5).  Meaning that you have confirmation to tell you immediately which is the odd one out.

However, this is one of the solutions in 2017 where I went further.   My input has 222 nodes with only 2 children.  It could have happened at one of those.  So I handled the ambiguous case.  This is one the tests I made:

    aa (50) -> bb, cc
    cc (50) -> dd, ee
    ee (5) -> ff, gg
    gg (3) -> hh, ii
    bb (100)
    dd (25)
    ff (10)
    hh (2)
    ii (2)

Here, while evaluating `ee`, you'll find a mismatch between 'ff' and 'gg'... but you can't tell at that time which is wrong (there's no third to verify the two against).  You need another data point, and you can get that from `dd`, the sibling of `ee`.  So in these situations I bundled up the key information and passed it back for their parent (`cc`) to deal with.  Because it's only up there that it can be resolved.  Because `ee` might processed first before we have a result for `dd`... it's only `cc`  has collected the data from `ee` and its siblings that we can make the call... although, if it didn't have siblings (the 1 child situation), it would pass things up again until a node could determine.

So, overall, this is an interesting tree problem.  I took it further than I needed.  It's certainly possible to create inputs that are unsolvable (aa -> bb, cc; bb (4); cc (2))... so the standard puzzle assumption is still in play (unsolvable inputs will not occur).

⇧ **2** ⇩ (75% upvoted) · 💬 **2** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1rn3bny/2017_day_7_in_review_recursive_circus/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1rn3bny>

---

**💬 Comments** (2 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 7, 2026, 13:59 UTC

We are told that there is exactly one node out of balance.  If you start by summing the weights of every node, then you will likely see multiple nodes in the overall tree where children weights are not all equal (the problem node, and then every one of its parent nodes back up to the root where the parent node has multiple children).  So one approach is to compute all sums, then start another traversal from the root favoring the odd-man-out child on each recursion until finding a node with equal children, and fixing that node.  A slightly more efficient approach is to realize that if you sum from bottom-up, then the first node you encounter with different children will have identified the child node that needs fixing, letting you short-circuit the summing of any of the rest of the tree.  And since the problem node always has two or more siblings (under the assumption that Eric intentionally filtered out harder inputs), you don't even have to search all of the children at once: start by computing the first two children, then for every additional child, tweak which two children you track; once you are done visiting all the children, you are left with the unbalanced node in a known position as a side effect. I liked this comment in maneatingape's solution:

                // Representing the balanced nodes as `b` and the unbalanced node as `u`,
                // there are 4 possibilities:
                // b + [b b] => [b b] Swap
                // b + [b u] => [u b] Swap
                // u + [b b] -> [u b] Overwrite
                // b + [u b] => [u b] Do nothing
                // The unbalanced node will always be first (if it exists).

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rn3bny/2017_day_7_in_review_recursive_circus/o958mcn/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o958mcn)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Mar 7, 2026, 22:58 UTC
>
> Yeah, basically what I'm doing is there... I short-circuit the tree because I detect the imbalance while recursively calculating the weights.  And since there's probably three children then, it ends immediately.  With the pair, I bundle them up for the parents to deal with.  
>
> But, as is typical of my solutions at this time, I bundled everything (like the names too) so I could print a full diagnostic and pretend that I had everything for later operations and cleanup.  But I wouldn't do that now.  The core of what I send up is an ordered pair.  In my example that's (3,10)... which makes this example confusing, because it's not sorted on those numbers but the total weight of the subtrees.  Like if `ff` was weight 2 and had a child `jj` with weight 8 under it, it would be (3,2) (the weighted trees are 7 and 10).  And although I know the delta needed at that point (just not where to apply it), I'll know it in whatever parent can resolve things too.  I just need to know the weights of the two candidate nodes and which gets the positive deltas added to it and which gets the negatives.  So for my code, the pair really only comes into existence when needed, and gets passed up at which point there are only 3 possibilities (pass up again if no sibling, add positive to underweight node, add negative to overweight node).
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rn3bny/2017_day_7_in_review_recursive_circus/o981clo/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o981clo)</sub>
