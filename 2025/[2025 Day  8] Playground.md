# \[2025 Day 8\] In Review (Playground)

`Other`

Using the fixed teleporter, we rematerialize in a vast underground playground.  The Elves here are busy decorating with strings of lights.  These will be strung between junction boxes, of which only some provide electricity (but all pass it through).  It isn't important to us which ones do that, though.  What the Elves need is plan to connect and power all the junction boxes with the shortest strings of lights using Euclidean distance (that's pretty rare for AoC).  Given that the shortest distance between two points is a straight line in Euclidean space, I felt that this was probably a [Minimum Spanning Tree](https://en.wikipedia.org/wiki/Minimum_spanning_tree).  But I didn't prove that to myself or really use that (I vaguely remember algorithms for that, but we need the edges put together in a specific order for the problem).

The input is a list of 1000 junction box coordinates... one per line and in 3D.  The range in my input goes from 32-99998.  To keep things integer, it's natural to work with Euclidean distances without taking the square root.  So the square distances are up to 35-bits.  I only needed the distances around to get the order.  For people living in the 32-bit world, the biggest edge required for my solution is 28-bits (so you could get away with dropping anything that overflows).

This was what I think of as the transition to the harder problems... as day 8 that's about day 16 in past years so that's about right.  It's the first one in this year that took some time (particularly because this was a day I wasn't feeling well, and so made silly mistakes).

As stated above, I first got the distances and made a list (using sort here, I replaced this after with a heap which sped things up quite a bit):

    # Sort and discard distance (not needed beyond this)
    @Dist = map { $_->{edge} } sort {$a->{dist} <=> $b->{dist}} @Dist;

Then I created a list of circuit graphs (putting each junction into it's own):

    my @Circ = map {{$_ => 1}} (0 .. $#input);

Then it's a matter of just processing the edges from short to long.  And since I wasn't feeling well, I just grepped through the circuits to find where the ends were (even with this brute force searching the script takes only a couple seconds on old hardware):

    my @graphs = indexes {$_->{$conx->[0]} or $_->{$conx->[1]}} @Circ;
    
    # If ends are in separate graphs, merge them:
    if (@graphs == 2) {
        $Circ[$graphs[0]] = {map { $Circ[$_]->%* } @graphs};
        splice( @Circ, $graphs[1], 1 );
    }

When `@Circ == 1` I have part 2.  This will happen well past part 1 (edge 6554 for my input), so we can output that along the way.

To make Smalltalk perform at a decent speed, instead of grepping to find where the ends were, I added a backwards lookup Table (I was planning to do this from the start for Perl, but chose not to   
"avoid premature optimization" and keep things simple) :

    " Build initial circuit graphs and backLookup vertex to graph table "
    circuits   := input collect: [:pt | Set with: pt].
    backLookup := LookupTable from: (circuits gather: [:graph | graph collect: [:pt | pt -> graph]]).

I also made sure to merge the smaller into the larger graph :

    graphs := conx ends collect: [:end | backLookup at: end].
    
    (graphs first ~~ graphs second) ifTrue: [
        " Merge smaller graph into larger: "
        (graphs second size > graphs first size) ifTrue: [graphs swap: 1 with: 2].
        graphs first addAll: graphs second.
        graphs second do: [:pt | backLookup at: pt put: graphs first]; empty.
    
        (graphs first size == input size) ifTrue: [
            part2 := (conx ends collect: #first) product.
            ('Part 2: %1' % {part2}) displayNl.
        ]
    ].

Afterwards, I got spoiled that part 2 can be cheesed.  When you think about it, the last edge to be added will be the maximum of the minimums.  The first connection a junction box will have made to it is its shortest connection, and the last connected will be the longest of those.

That resulted in this:

    nearest sort: [:a :b | a first <= b first]. " first field: min distance "
    
    lastEdge := nearest last second.            " second field: ends of min distance edge "
    
    part2 := lastEdge inject: 1 into: [:prod :end | prod * end first].

Which is really fast.  It could be faster, as there's still the fact that I just measure the distances between all pairs to find the minimums.  This would involve implementing some better form of [Nearest Neighbour Search](https://en.wikipedia.org/wiki/Nearest_neighbor_search) (if I had to do it from scratch without reference, I'd start with k-d trees).

But this was a good enough cheese to make for an easy dc part 2 solution:

    tr ',' ' ' <input | dc -f- -e'1[d3Rr:zd3Rr:yd3Rr:xdFd^r:n1+z1<L]dsLx1-dsn[d3Rd3R:nr3Rd3Rd3Rr:e3Rr]sN[dsid1-[dsjli;xlj;x-2^li;ylj;y-2^+li;zlj;z-2^+d3Rd3Rr;n>N_3Rd3Rd3Rr;n>Nrs.r1-d0<J]dsJx+1-d0<I]dsIx0*[s.d]sMln[d;n3Rd;n3R>Mr1-d0<L]dsLx+d;e;xr;x*p'

I initially wasn't going to do a part 1, but since I had a streak in this year of doing both parts, I eventually did one using a heap implementation I had.  The result was a mess over 300 characters that includes another file with a lot more.  It's not pretty, but it can be made to work with v1.5.2... which means people without personally hacked versions can now enjoy this in seconds instead of hours (that's the difference between linear (linked lists) and logarithmic (hash tables/skip lists)):

    tr ',' ' ' <input | dc -fheap.dc -f- -e'A000sB1[d3Rr:zd3Rr:yd3Rr:xdFd^r:n1+z1<L]dsLx[A0*]sE1-dArA00=Esedsn[dsid1-[dsjli;xlj;x-l2^li;ylj;y-l2^+li;zlj;z-l2^+lB*+lB*+l<xliljl1-dl0<J]dsJx+l1-dl0<I]dsIxl0*ln[dd:c1-d0<L]dsLx+[r3Rd3Rd3Rr:c3R]sSle[l>xA 8^%lB~;cr;cln[d;cl3Rdl3R=Srl1-dl0<J]dsJx++s.1-d0<I]dsIx+ln[d;cd;s1+r:s1-d0<I]dsIx+ddln[d;sr_5R[d3Rd3R>r_4R]dsLxlLxlLxs.4R1-d0<I]dsIx+**p'

heap.dc source: [https://pastebin.com/z8U8aysC](https://pastebin.com/z8U8aysC)

⇧ **1** ⇩ (67% upvoted) · 💬 **26** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1xqs6ez/2025_day_8_in_review_playground/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1xqs6ez>

---

**💬 Comments** (26 archived) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Nov 8, 2026, 11:18 UTC

I don't understand the code under "maximum of the minimums". If I naively search each point's nearest neighbour (just NxN distances) and take the two points with the maximum of those nearest distances, I don't get my part 2 result. All i64 just to be safe:

    i64 part2 = 0, max = 0;
    for (int i = 0; i < N; ++i) {
        int nn = 0;
        i64 min = INT64_MAX;
        for (int j = 0; j < N; ++j)
            if (i != j) {
                i64 d = sqrdist(box[i], box[j]);
                if (d < min) {
                    min = d;
                    nn = j;
                }
            }
        if (min > max) {
            max = min;
            part2 = box[i].x * box[nn].x;
        }
    }
    printf("%llu\n", part2);

Should be ~800 million but this gives me ~20 million (the value is not ordered, so it doesn't mean I'm far off, it's just the wrong part 2 result for my input.)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xqs6ez/2025_day_8_in_review_playground/19sbnv5d8ry1w/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sbnv5d8ry1w)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Nov 8, 2026, 13:29 UTC
>
> That'll be a big shame if it doesn't work for all inputs. I don't have enough memory on the Pico to store the full set of distances, so it's going to be expensive and fiddly to do multiple passes with subsets.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xqs6ez/2025_day_8_in_review_playground/19sbtq30bnh2b/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sbtq30bnh2b)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Nov 8, 2026, 15:48 UTC
> >
> > So I understood the "cheese" correctly, it just doesn't work for all inputs? I would never have guessed that it does work in general, seems like a huge coincidence.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xqs6ez/2025_day_8_in_review_playground/19sbzw8p9qvxg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sbzw8p9qvxg)</sub>
> >
> > > **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Nov 8, 2026, 16:30 UTC · edited Nov 8, 2026, 19:09 UTC
> > >
> > > It won't work for all cases... if the graph is separated into two islands with a gulf that requires a huge gap to be crossed to connect the two halves it will create a forest not a single graph at that point.  It's just that if the point distribution is uniform that is unlikely to happen, and that seemed to be the case because a lot of people got this one with the cheese. But that doesn't rule out a rare input.
> > >
> > > I also really hoped it worked for all inputs... it's a lot smaller and faster for a dc solution than trying to actually do graph stuff.
> > >
> > > <sub>⇧ **0** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xqs6ez/2025_day_8_in_review_playground/19sc1romfj0o0/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sc1romfj0o0)</sub>
> > >
> > > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Nov 8, 2026, 18:04 UTC
> > > >
> > > > I did two separate tests on two inputs (personal account and work account) and it looks like the cheesy solution works for both of those. I verified it in two different ways, both keeping track of the group sizes as they're built up and also copying [u/ednl](https://www.reddit.com/user/ednl/)'s code above.
> > > >
> > > > To be fair it does seem like the exact sort of thing Eric would do to make the inputs nice, since it only requires having one vertex further out than the others, but then I've also been unlucky with input on other days (2023 day 21 stands out in my memory) when it turns out that the nice property that loads of people are relying on doesn't hold for my input.
> > > >
> > > > I wonder if it's an artifact of the puzzle generation algorithm that makes it more likely than not.
> > > >
> > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xqs6ez/2025_day_8_in_review_playground/19sc5ythjzciq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sc5ythjzciq)</sub>
> > > >
> > > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Nov 8, 2026, 19:08 UTC · edited Nov 8, 2026, 19:16 UTC
> > > > >
> > > > > I can see that if the points are evenly spaced and especially the more dense they are, the likelier. But just 1000 points inside a 100,000<sup>3</sup> space—that doesn't seem very dense. Pretty sure these input files are just generated randomly but I guess the cheese property was either not anticipated or else not tested for.
> > > > >
> > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xqs6ez/2025_day_8_in_review_playground/19sc8tscyo84k/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sc8tscyo84k)</sub>
> > > > >
> > > > > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Nov 8, 2026, 22:47 UTC
> > > > > >
> > > > > > I think you're right. I tested 100,000 randomly generated sets of 1,000 verts and it looks like there's a \~77% chance that the cheesy way gets the correct answer. Common enough to explain the number of people who report it working, but not so common that you've been super unlucky to have an input where it doesn't work.
> > > > > >
> > > > > > (Note: I didn't test that I was generating unique verts, but I think the chances of collisions are low enough that it won't skew the headline figure)
> > > > > >
> > > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xqs6ez/2025_day_8_in_review_playground/19sciluxfq5gl/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sciluxfq5gl)</sub>
> > > > > >
> > > > > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Nov 9, 2026, 00:37 UTC
> > > > > > >
> > > > > > > Thanks for checking! More than I thought it would be.
> > > > > > >
> > > > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xqs6ez/2025_day_8_in_review_playground/19scnifo45lph/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19scnifo45lph)</sub>
> > > > > >
> > > > > > > **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Nov 9, 2026, 03:06 UTC · edited Nov 9, 2026, 03:30 UTC
> > > > > > >
> > > > > > > I did a similar thing today with just generating a bunch.  I did a few runs of 20 and one of them only caught 1, but others did catch 4 or 5.  I hadn't gotten around to sampling yet... I was mostly doing it to generate my own library of lumpy inputs to test solutions against.
> > > > > > >
> > > > > > > EDIT:  Just looked at the sorted number of the edge for my lumpy cases.  They're almost all lower than my cheesable input (some are down around #5000).  The latest I have so far is only #7248.  It's looking like every one got about the same size of task, only that most could get away with cheese for a quick submission... but there was no global board to compete on anyway.
> > > > > > >
> > > > > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xqs6ez/2025_day_8_in_review_playground/19scu55onus68/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19scu55onus68)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Nov 8, 2026, 11:22 UTC
>
> First, why are you iterating from 0 to N for both i and j?
>
> Doing a single triangle finds all distances, no need to double them up!
>
> I tend to do j from 1 to N and then i from 0 to j.
>
> Part two is supposed to be the exact link which turns everythng into a single circuit, not a global min dist?
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xqs6ez/2025_day_8_in_review_playground/19sbo1jv77w2q/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sbo1jv77w2q)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Nov 8, 2026, 11:30 UTC
> >
> > I know all that, of course. If I only search the upper or lower triangle, I need to store the nearest neighbour per point to compare against. This was a quick & dirty try to see what Musifter meant by "maximum of the minimums". The `max` in this code is what I understood it to be. But like I said: I did not understand the Smalltalk code. I have no idea how that works: what are language keywords, what are user methods, etc. And I don't care to learn Smalltalk. Or Perl.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xqs6ez/2025_day_8_in_review_playground/19sboe2w07ajn/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sboe2w07ajn)</sub>
> >
> > > **[u/Morphon](https://www.reddit.com/user/Morphon/)** · Nov 8, 2026, 12:43 UTC
> > >
> > > I can read Smalltalk! I finally feel useful!
> > >
> > > It looks input specific to me. The maximum of the minimums is a lower bound to the solution (all connections shorter than this WILL be performed) but there is no guarantee that the first time this box with the maximum minimum distance is connected will be the connection that links all circuits.
> > >
> > > In my input that is much later.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xqs6ez/2025_day_8_in_review_playground/19sbrofd8iaed/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sbrofd8iaed)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Nov 8, 2026, 11:34 UTC
> >
> > We talked for a year here about code performance, and you don't think I know how to get unique pairs from an array? Come on.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xqs6ez/2025_day_8_in_review_playground/19sbokf8wa0io/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sbokf8wa0io)</sub>
> >
> > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Nov 8, 2026, 13:49 UTC
> > >
> > > Sorry! I did understand that there had to be something more, you've proven over and over again that you're a \_very\_ good programmer. My triangle tip was intended for anyone who hasn't "been there, done that" 100+ times already. :-)
> > >
> > > PS. I'll blame this on two non-native English speakers trying to communicate over a limited bandwidth channel...
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xqs6ez/2025_day_8_in_review_playground/19sbumk2cdogz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sbumk2cdogz)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Nov 8, 2026, 11:27 UTC

This year was the first year I set myself any sort of performance goals: each solution under 1s on a Raspberry Pi Zero. The sorting on this one was proving to be a problem perf-wise but for my input (and I think most inputs) the last edge needed is relatively early in the sorted list, so I was able to chunk the sorting for a speed improvement.

I get an estimate of the edge length needed by taking the Kth largest edge with K equal to the number of vertices (you can't connect 1,000 vertices with fewer than 1,000 edges). Then in a loop I in-place partition the unsorted edges into groups above and below the estimate, O(n), sort the chunk below the partition cut-off and search that.

With that approach I find the answer in the 3rd sorted chunk, so I'm only sorting \~10% of the actual list. I haven't compared this to using a heap for the whole list yet - the expensive part of my approach is likely to be the initial Kth largest search for the estimate, so I don't know if the cost of making a larger heap nets out cheaper or not.

Couple of other thoughts I've had today:

* Maybe there's a decent estimate I can get straight from the min/max edge lengths. Either a %age split between min & max, or maybe something proportional to sqrt(max).
* I could bucket the edges into at most 32 buckets based on their leading zero count, sorting and searching through buckets with increasingly bigger numbers. A quick sanity check on the numbers there indicate I'd need to sort \~20% of the full list to find the answer.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xqs6ez/2025_day_8_in_review_playground/19sbo9yddag4l/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sbo9yddag4l)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Nov 8, 2026, 14:19 UTC
>
> Actually, scratch that... It's only \~1% of the distances I'm sorting with the chunk method, and \~2% of the distances that would need sorting with the bucket method. Could be pretty quick!
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xqs6ez/2025_day_8_in_review_playground/19sbvy4amzkmd/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sbvy4amzkmd)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Nov 8, 2026, 16:48 UTC · edited Nov 8, 2026, 17:11 UTC
> >
> > As an indication, for me it's the 5491st distance that connects everything.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xqs6ez/2025_day_8_in_review_playground/19sc2m18cml9d/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sc2m18cml9d)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Nov 8, 2026, 17:37 UTC
>
> You could use a fixed heap and let the large values fall off.  If you get enough of the low values you should cover all inputs.  The problem with there being "lumpy" inputs is that it's probably a gap between a handful close together in a corner (or two) that's holding out.  And even if that gap doesn't seem very large, there could be an awful lot of internal small links in the subgraphs before it.  Meaning that some inputs could be much harder than others... that's part of the reason I was thinking that the cheese might be intended.
>
> That said, if it just just a small graph holding out, if you could find the max of mins and the subgraphs that exist at that point, you could then find the smallest link that connects the small subgraph to the main, and that would be your link.  You wouldn't need to store much or worry about order.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xqs6ez/2025_day_8_in_review_playground/19sc4rn089yxt/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sc4rn089yxt)</sub>
>
> > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Nov 8, 2026, 18:29 UTC
> >
> > Yeah, the max heap to keep the shortest ~8,000-10,000 links is the direction I was thinking of going, thank you.
> >
> > I'd really like to keep the chunked sorting aspect in some form though, since I was really pleased with that. I'd like to find a way to generate an estimate, without the Kth largest search, that doesn't feel too much like cheating.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xqs6ez/2025_day_8_in_review_playground/19sc731e4wc2t/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sc731e4wc2t)</sub>

---

**[u/Morphon](https://www.reddit.com/user/Morphon/)** · Nov 8, 2026, 13:30 UTC

0,0,0
1,0,0
0,1,0
100,0,0
101,0,0
100,1,0

Try that with your part 2 cheese.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xqs6ez/2025_day_8_in_review_playground/19sbts04v8sgw/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sbts04v8sgw)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Nov 8, 2026, 16:46 UTC
>
> The reason I call it a cheese is that people could get the answer for their input with it (including mine).  So I was hoping that the point distribution was uniform enough for all given inputs.  If it's got big lumps that point is a forest (everything connected but not one graph).  So I was hoping it avoided that and kept all the inputs at the same level... but it seems this is a problem many people got lucky on.
>
> The Smalltalk solution was really just a proof that it works on mine (I had a proper solution), as preparation for doing dc solution.  I already had a proper Smalltalk solution that ran in just over 2s on old hardware... I didn't have either part at that time, and wasn't going to do one until say the cheese as and easy way to do one for part 2.  I did do part 1 in dc after, so the streak is still good, and I could extend that to do part 2.
>
> <sub>⇧ **0** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xqs6ez/2025_day_8_in_review_playground/19sc2ir3yqfxc/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sc2ir3yqfxc)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Nov 8, 2026, 08:24 UTC

I've spent a bit of time on this one, trying to to use the BitInterleave opcode in the BMI2 instruction set in order to generate an interleave of the three coordinates: When that combined number (which still fits easily in 64 bits) is close to another such value, those two circuits must also be relatively close in 3D space.

  
I did get this to create a small speedup, but only by not really using the interleaved proximity to prune the search, I had to look through 99% of all pairs to get the proper answer. :-(

    const FIRST_PDEP:u64  = 0o1111111111111111111111;
    const SECOND_PDEP:u64 = 0o222222222222222222222;
    const THIRD_PDEP:u64  = 0o444444444444444444444;
    
    fn bitinterleave_bmi2(x:u64, y:u64, z:u64) -> u64 {
        unsafe {
            let res = asm_pdep64(x, FIRST_PDEP) +
                        asm_pdep64(y, SECOND_PDEP) +
                        asm_pdep64(z, THIRD_PDEP);
            return res;
        }
    }

I first met the bitinterleave idea when I was invited to a cpu architecture review for Larrabee (later to become Intel's manycore HPC platform), originally intended as a SW-programmable GPU, long before the current Nvidia craze.

In a graphics context the idea is to improve cache hit rates for any move in 3D space, by on average keeping all neighbor tiles/blocks closer in disk/memory address.  

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xqs6ez/2025_day_8_in_review_playground/19sbg3weptbmq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sbg3weptbmq)</sub>

> **[u/Boojum](https://www.reddit.com/user/Boojum/)** · Nov 10, 2026, 08:43 UTC
>
> Yeah, bit interleaving turns up a fair bit in graphics and is a fairly well known trick there.  Interleaving the bits generates a space-filling curve known either as a [Morton-order curve or a Z-order curve](https://en.wikipedia.org/wiki/Z-order_curve).
>
> And yeah, as that Wikipedia page mentions, it's sometimes used for texture mapping.  (I've used it in a software renderer for that purpose long ago.)  The problem with typical row-major type image layouts in memory is that if you take a single horizontal step, you're likely to land on the same cache line or at least an adjacent one.  But as soon as you take a vertical step, you're guaranteed to be hitting another cache line since the vertical memory stride is so large.  Scanning top to bottom, left to right will tank your perf if your image or texture is in row-major form  The Z-order curve means changes that so that a step in any direction has a good chance of being on the same cache line, or at least a nearby one.  You still sometimes get large jumps in memory stepping across power-of-two coordinate boundaries, but the frequency is lower.  So basically you get more uniform (isotropic) average performance.
>
> A pretty cool modern use for very fast builds of bounding volume hierarchies through the [LBVH algorithm](https://luebke.us/publications/eg09.pdf).  Essentially you take your primitives, quantize their centroids onto an integer grid, map those onto the Z-order curve by interleaving the bits, sort the primitives by their Z-order curve index, and then construct the BVH tree by scanning linearly through the list and pairing off nodes by how many least-significant bits differ.  Primitives that differ only in the least significant bit are children of a bottom-level interior node, primitives that are adjacent in the list but differ by more bits get a node joining their higher level ancestors.  The L in LBVH is for linear, because you can construct the BVH tree in linear time if you sort via a radix sort.  It's for a fairly crude, low quality tree for ray tracing, but the benefit is that it's blisteringly fast to build on GPUs these days.  So it works pretty well for ephemeral BVHs when animating.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xqs6ez/2025_day_8_in_review_playground/19sf1exajhezm/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sf1exajhezm)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Nov 9, 2026, 00:14 UTC

My initial m4 solution for the stars just did a brute force priority queue over all 499500 pairwise distances (after extending my priority queue library to handle 64-bit numbers), but that took 2m45s runtime. My real speed came from recognizing that since the points are fairly evenly distributed, I can just ignore the distances between any two points that are further than 1/8 of the grid apart in any dimension, by assuming they are likely to have some other point in between. My current code still checks all 499500 pairs for which pairings appear close enough, but ends up only putting around 18k entries into the priority queue rather than a full 499500 entries; that alone let me stick to just 32-bit math and cut runtime down to 6 seconds.  I have not yet tried actually partitioning the input; an O(n) pass over the data to divide things into 512 buckets would put an average of just over 2 points per bucket, where the pairwise comparisons for all points in any one bucket and all of its neighboring buckets would probably be even faster still, while still seeing enough edges to still fully connect the graph.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xqs6ez/2025_day_8_in_review_playground/19scmgqdymg4k/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19scmgqdymg4k)</sub>

---

**[u/TheZigerionScammer](https://www.reddit.com/user/TheZigerionScammer/)** · Nov 11, 2026, 03:44 UTC

This one reminded me of the board game Acquire and since I had already programmed an Acquire simulator before this one was fun to code.

It looks like others have already pointed it out but yeah, your Part 2 cheese doesn't always work, it will only work if every other junction except 1 was connected together and then the last junction was added to the network with the last added connection, if the last connection was used to connect two networks of junctions together then the cheese strategy would fail. The "two forests connected by a bridge" imagery works well as an effective counterexample but I'm sure the data wouldn't need to be that obviously skewed for it to fail.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xqs6ez/2025_day_8_in_review_playground/19sggacsqgjkz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sggacsqgjkz)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Nov 11, 2026, 04:28 UTC
>
> Well, it's not my cheese... I did a proper solution and only found out that it worked for many people and tried it after.  As a cheese it wouldn't be expected to work for any graph (just be a quick way that people can get their Proof of Work... which is did for a number of people), but it could have been that the inputs were chosen for it (that's happened many times).  What makes it fail is lumpiness, which isn't too uncommon apparently with random uniform generation (about 77% work).
>
> I used to play Acquire quite a bit... I even had a copy of it on my Palm IIIxe.  I haven't thought about either in a while.  
>
> <sub>⇧ **0** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xqs6ez/2025_day_8_in_review_playground/19sgi9vo3p3j6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sgi9vo3p3j6)</sub>
