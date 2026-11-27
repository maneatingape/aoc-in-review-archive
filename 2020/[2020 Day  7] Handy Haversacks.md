# \[2020 Day 7\] In Review (Handy Haversacks)

`Other`

Today we get delayed a bit while transferring to our next flight because of luggage processing.

And so we get a problem involving nested/recursive structures.  We're given rules about bags that needed to be contained within other bags.  Part 1 wants us to count the bag types that can eventually contain our shiny gold bag, and part two wants us to go the other way and count the number of bags our shiny gold bag needs to contain.

The input is in sentence form.  For Perl I ripped it apart with:

    while (<>) {
        my ($container, $contents) = split( ' bags contain ' );

        while ($contents =~ m#\d+ (.*?) bag#g) {
            push( $rules{$1}->@*, $container );
        }
    }

For part 2 we also want to capture the number, but having it there even for part 1 helps deal with the special case of `no other bags` (nothing gets matched and so the loop does nothing).  Making what looks like a complicated parse into something simple.

For doing part 1, you can see that I built the rules backwards (a hash table mapping bags to list of bags that contain them).  Then I went with BFS with a queue to search from "shiny gold".  The number of bags is just the number of visited nodes.

For part 2, I built the rules forwards (mapping bags to the bags they contain (along with the number of them)).  Then I used recursion to search from "shiny gold".  It does complicate things a bit by not having it be a straight node count.  But, that just means multiplying your collected results as you collect them.  Here's the method I used for Smalltalk:

    countBags: bagType [
        ^(self at: bagType) inject: 1 into: [ :acc :bag |
            acc + (bag number * (self countBags: bag type))
        ]
    ]

It's a recursive fold (`#inject:into:` is just a version allows for initializing the accumulator).  This counts the number of bags inside a bag, including itself... so for the actual answer you need to subtract the outer shiny gold bag.

This was a nice little recursive problem.  It might not be the deepest thing, but it's day 7 and it does offer more to consider that simple leaf counting.

⇧ **2** ⇩ (67% upvoted) · 💬 **9** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1tz60yn/2020_day_7_in_review_handy_haversacks/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1tz60yn>

---

**💬 Comments** (9 archived) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 7, 2026, 10:51 UTC

I like to keep things static in C and it was easy to see in my input file that there are never more than 4 types of bag inside any bag. On the other hand, after some grepping I concluded that there are up to 16 types of bag that can hold a certain bag. So I kept it short & sweet by only coding up the child links. That meant that for part 1 I had to enumerate all bags and descend into them separately to check for shiny gold, instead of only going up from that one. But with cached results per bag, I don't think it was that much more work; it ran in less than 100 µs anyway. (Not the absolute fastest because I didn't use a full-blown hash table, so some extra work indexing.)

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tz60yn/2020_day_7_in_review_handy_haversacks/oq8v1zt/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oq8v1zt)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 7, 2026, 11:21 UTC

As a puzzle review, I thought the adjectives + colours combinations was a neat idea. My input had 18 of one (clear, dim, pale, etc.) and 33 of the other (silver, tan, beige, etc.) giving 594 bag types which were all listed completely, correctly & consistently. I thought it might be possible to get a short & simple perfect hash function for the adjectives and colours separately but I couldn't figure it out quickly enough before I gave up and just hashed the whole thing. Some were just too similar, like brown and bronze.

From the way the problem & data were suggestively presented, I thought part 1 was more difficult than part 2. Or at least, it required more work after only doing child nodes. That was a bit odd.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tz60yn/2020_day_7_in_review_handy_haversacks/oq8z0qc/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oq8z0qc)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 7, 2026, 12:21 UTC
>
> Maneatingape [came up](https://github.com/maneatingape/advent-of-code-rust/blob/main/src/year2020/day07.rs) with a perfect minimal hash in stages. Adjective hashes as base-26 value of first two letters to look up value 0-17. Color hashes as base-26 value of first two letters + (length%2) (distinguishes brown from bronze), to give value 0-32. Together, these two numbers provide a perfect minimal hash to every adj+color combo, at which point he can use an array for storage and track parent-child relationships by aray index.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tz60yn/2020_day_7_in_review_handy_haversacks/oq97i1b/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oq97i1b)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 7, 2026, 13:06 UTC
> >
> > Nice! I'll have to try that but unfortunately have a little less time than the past week.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tz60yn/2020_day_7_in_review_handy_haversacks/oq9eslf/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oq9eslf)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 8, 2026, 06:28 UTC
> >
> > Ah, I had a look now. That's cheating :) I know I tailor my solutions to my input all the time e.g. by defining rows/cols of the input but this goes further than that: precompute all the unique partial hashes and sort them! That's what I did programmatically, except I then had to look them up one by one instead of building a reverse index array, because my hash numbers were too big (u32) to throw them all in a linear array.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tz60yn/2020_day_7_in_review_handy_haversacks/oqej4xz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqej4xz)</sub>
> >
> > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 8, 2026, 11:29 UTC
> > >
> > > It appears that everyone has the same palette of all 594 (18\*33) adjectives and colors with at most four children per node, just in different arrangements of counts tied to those children, which children are tied to which parents, and then how the lines are shuffled into the overall file.  But I also understand your point about wanting to write a solution that is generic to any other list of adjectives or colors without knowing a priori that your particular input's range of colors is identical to everyone else's, and therefore you feel uncomfortable pre-computing hash tables hard-coded to your input.
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tz60yn/2020_day_7_in_review_handy_haversacks/oqfiy5u/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqfiy5u)</sub>
> > >
> > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 8, 2026, 14:16 UTC
> > > >
> > > > It's not that I want to avoid losing generality. For example: I never test with other inputs, which should be impossible by the puzzle rules anyway. It's more that I no longer take his minimum runtime "x" microseconds as a target. To me, too many shortcuts were taken.
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tz60yn/2020_day_7_in_review_handy_haversacks/oqgd5e3/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqgd5e3)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 7, 2026, 11:46 UTC

For my m4 solution, I just stored child links,  and did 2 memorized searches (once a node knew its value, it no longer had to recurse when visited again). Part 1 set shiny gold to 1, then started a search from every possible node, with any other node being set to 1 if any child contained 1. Part 2 just starts from shiny gold, and sets the count for a node to 1 + the sum of each child's count times that child's quantity. Then subtract one in both parts for not counting shiny gold itself.

I got my fastest parse when writing a 5-state machine on whitespace-or-comma-separated tokens. State 1: if Eof, done, else save adj and goto state 2. State 2: save adj+color as current node and in list of all nodes, currently with 0 children, and goto state 3. State 3: if "bag." or "bags." with trailing dot goto state 1, if numeric save the number and goto state 4, else ignore the word and stay on state 3. State 4: save the adj and goto state 5. State 5: add saved number and adj+color to list of current node's children, the goto state 3. All told, my runtime is 20ms in m4, which means my hashing and memos makes this pretty much O(n) overall effort.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tz60yn/2020_day_7_in_review_handy_haversacks/oq92e6r/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oq92e6r)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 7, 2026, 19:59 UTC

The obvious need for nested hash table was the main reason I haven't written a Rust version of this very Perl'ish problem!

In Perl hashes of hashes and hashes of lists are just so very easy to create and use, and it still runs in 2 ms.

For Rust I would need some hash-like structure to map each name to an index, then use that in the tables.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tz60yn/2020_day_7_in_review_handy_haversacks/oqbrclr/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqbrclr)</sub>
