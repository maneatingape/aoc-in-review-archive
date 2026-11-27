# \[2024 Day 23\] In Review (LAN Party)

`Other`

Today we're back at Easter Bunny HQ, and while The Historians do their thing, we discover posters for a LAN Party and decide that that's where we should search first for the Chief.  Although that's clearly an excuse we're using to just go to the LAN Party.

The input is a list of network connections, where each computer has been given a two lowercase letter code (vowels included this time).  There are 3380 lines, representing 520 computers, each connected to exactly 13 others.  The example also has the property than all vertices have the same degree (in that case 4).  That doesn't mean the graph is smooth though... our goal today will be finding [complete subgraphs (cliques)](https://en.wikipedia.org/wiki/Clique_(graph_theory)).

For part 1 we're asked only for the ones of K3, and only for those that include a computer that starts with `t` (which we're pretty sure the Chief's computer starts with).  In my input there are 24 of those, the missing two are `tn` and `tz`.  Five edges in my input are between computers that start with `t`, and these are involved in 43 cliques of size 3.  Some solutions could get caught on that, but the example also has one of those that's involved in the answer... so there's a simple test to catch it.

My solution though was in continuing to take it simple.  To see part 2, I brute forced part 1 with nested loops.  The idea being that K3 is triangle, loop over the `t`s, then their neighbours, and then the neighbours of neighbours... if we find the starting computer down there, the loop is closed:

    foreach my $comp (grep {m#^t#} keys %graph) {
        foreach my $neigh ($graph{$comp}->@*) {
            foreach my $third ($graph{$neigh}->@*) {
                next  if ($comp eq $third or !grep {$_ eq $comp} $graph{$third}->@*);
    
                my @sort = sort( $comp, $neigh, $third );
                $part1++  if (!$table{"@sort"}++);
            }
        }
    }

For part 2, we find out that we are looking for the maximum clique, and since I've done that before, and didn't want to slip up, and could see it in my mind's eye, I just looked up [Bron-Kerbosch](https://en.wikipedia.org/wiki/Bron%E2%80%93Kerbosch_algorithm) and coded that.  There are other algorithms, but this is the one I'd used before.

Initially, I just output all the cliques to see if it was working.  But after seeing that, I dumped them to a file and loaded it into vim to work a solution out.  The solution line really stands out... there's only one K13 (which given all the vertices are degree 13, must be the largest... this opens up options for solving this without resorting to a fancy general clique algorithm).  There are also a massive number of K12s (which makes the longest much easier to spot... if they were rare, this wouldn't be the case and I might have coded to find the answer).  Once I had the line, I mangled it to sort and copy-pasted.  Later I went back to do that in the code:

    my $max_clique = reduce {(@$b > @$a) ? $b : $a} &recurse_bk([], [keys %graph], []);
    say "Part 2: ", join( ',', sort @$max_clique );

The real fun came with writing Bron-Kerbosch in Smalltalk, which has Sets with set operators:

    " Part 2: Finding maximum sized clique using Bron-Kerbosch algorithm "
    recurseBK: r poss: p exc: x [
        | cliques res poss exc |
        res  := r.
        poss := p.
        exc  := x.
    
        (poss isEmpty & exc isEmpty) ifTrue: [^Array with: res].
    
        cliques := Set new.
        poss do: [:vertex |
            | vertSet |
            vertSet := Set with: vertex.
            cliques addAll: (self recurseBK: (res  + vertSet)
                                       poss: (poss & (graph at: vertex))
                                        exc: (exc  & (graph at: vertex))).
    
            poss := poss - vertSet.
            exc  := exc  + vertSet.
        ].
        ^cliques
    ]

So it was a second day in a row where I took a break and finished early.

⇧ **3** ⇩ (100% upvoted) · 💬 **6** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1xd5xs9/2024_day_23_in_review_lan_party/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1xd5xs9>

---

**💬 Comments** (6 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Oct 23, 2026, 10:51 UTC · edited Oct 23, 2026, 11:23 UTC

I solved the day in 59 seconds with some brute force edge comparisons to determine every clique from size 2 up to 13 (when considering all edges reachable from a clique of N nodes, the neighbors that appear N times can be joined in to form an N+1 clique. This gets exponentially slower as the larger clique sizes have more neighbor edges to crawl through. But then I found a megathread hint, and between my git commit and in-code comment, my explanation summary says it well:

"this is NOT an arbitrary graph, but rather a parameterized graph with N nodes of degree D each, so N\*D edges.  A graph with max degree D has a clique of D+1 only if it is not fully connected or limited to D+1 nodes, but our graph is connected and has more nodes than that.  So we only have to find the 13 nodes belonging to the 13-clique (ie. the neighbors of a given node form a 12-clique, with 12\*11/2 edges among them).  This boils down to at most O(N\*D<sup>2</sup>) edge checks, basically a linear runtime in the size of the graph!"

"If all nodes have degree 13, a 14-clique is impossible (unless the graph is exactly 14 nodes), so really this boils down to the problem of finding just the one 13-clique, without having to worry about any other maximal cliques along the way.  And a 13-clique is only possible if each node in the clique has 12 neighbors also in the clique and one not connected to any of those 12.  For a given node, counting the number of edges between pairs of its neighbors will be 12*11/2 only on the 13-clique; and we can ignore any node where the first neighbor's count is not 0 or 11."

That got me down to 300ms in m4, which is quite respectable.

<sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xd5xs9/2024_day_23_in_review_lan_party/19rj313oy2k2o/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rj313oy2k2o)</sub>

---

**[u/topaz2078](https://www.reddit.com/user/topaz2078/)** `(AoC creator)` · Oct 23, 2026, 19:49 UTC

I'm pretty sure you can see me attempting to work out how to make a graph with these properties in some of the random notes I took a picture of last year: [https://imgur.com/a/KXoFRdg](https://imgur.com/a/KXoFRdg)

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xd5xs9/2024_day_23_in_review_lan_party/19rjr06s41o2q/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rjr06s41o2q)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Oct 26, 2026, 15:41 UTC
>
> That's cool! I definitely see in your image a center clique of 4 surrounded by 4 cliques of 3 and figuring out how to have four edges to every node, matching to the 32 edges of the example. And from there, the 3380 edges of the actual inputs with every node having the same degree of 13 means there are 260 nodes, of which 13 form the central K13, and I'm assuming there are 13 other groups of 19 nodes each which never exceed K12, and you had to figure out how to scale up those satellite groups to have the right number of edges between groups without accidentally making another clique.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xd5xs9/2024_day_23_in_review_lan_party/19rosmqneejhe/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rosmqneejhe)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 23, 2026, 08:24 UTC

This one I did not remember, but it must have bewildered me a bit at the time:

I find 4 different aoc\*.pl programs in my day23 directory, only two of them actually work (one manages to run out of memory!). The fastest one takes 25 ms on my slow Surface, it uses hashes for everything, but now I've gone back and considered what I could do in Rust:

(a) All the names are two lowercase letters, that means just 26\*26=676 alternatives. As a bitset this would require 11 u64 elements. With 520 computers in my input this would use about 50 KB.

(b) Allocating 1024 bits for each set would make the logic a bit easier, (name\[0\] & 31) << 5 + name\[1\] & 31. Memory use would increase to about 70 KB, so still not too bad.

(c) Growing a clique means AND'ing a new candidate with the current set, then check that all the bits are set (XOR results in zero?)

(d) We measure clique size with bitcount instructions.

(e) Turning the largest set into the answer is just a scan through the final bitset, converting each set bit back into the two-letter name.

There are almost certainly lots of ideas I haven't considered yet! :-)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xd5xs9/2024_day_23_in_review_lan_party/19riwg90x2dya/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19riwg90x2dya)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Oct 23, 2026, 09:27 UTC
>
> The "is this vertex connected to all vertices in the current set" test does seem like one of the critical components to accelerate, so if you can do that with bitsets and logical ops then you should be in pretty good shape.
>
> Looking at my solution I didn't do much beyond a naive DFS, recursing on each vertex both added to the set (if it's connected to all current set elements) and not added. Memory growth was fine as far as I remember, the current candidate set was modified in-place using a standard add-recurse-remove pattern.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xd5xs9/2024_day_23_in_review_lan_party/19riz9zxvkzky/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19riz9zxvkzky)</sub>

---

**[u/TheZigerionScammer](https://www.reddit.com/user/TheZigerionScammer/)** · Oct 24, 2026, 04:41 UTC

For [my solution](https://www.reddit.com/r/adventofcode/comments/1hkgj5b/2024_day_23_solutions/m3g3r7g/) I basically did what you did for Part 1, but after tinkering around a bit (which I explained in my post) I settled on what I called the Katamari method, where I took the giant list of triangular cliques fro part 1 and tried to merge each one into each other if all of the members of each triangle clique were also in a clique together using set intersection, then turn one of the triangles into a larger clique and delete the second one. This gets the answer decently fast, within a couple seconds.

What interesting is that couple days after I finished this problem I thought "Oh wait, my method is flawed, it's possible it might not find the biggest clique." My reasoning was that if you constructed a graph that's a clique of 4 and a clique of 5 with one common element (For example, you could have clique {A,B,C,D} and clique {D,E,F,G,H}, with D as a common point) then it's possible the program could detect the 4 clique and then prevent the program from detecting the 5 clique because it already used point D as part of the 4 clique and couldn't use it to detect the 5 clique. Your post here inspired me to finally test it, so I constructed an input that followed the format I described and tested it on my program, and it turned out I was wrong, my program could detect both cliques just fine and the method was sound all along.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xd5xs9/2024_day_23_in_review_lan_party/19rkeqpjq7mlc/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rkeqpjq7mlc)</sub>
