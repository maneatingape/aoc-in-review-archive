# \[2021 Day 23\] In Review (Amphipod)

`Other`

A group of amphipods has flagged us down to help us sort out their living arrangements.  They all start in holes, and basically can move twice... once out into the hallway, and then once into their target hole.

One little story I have about this one is that for part of my initial experimentation I started doing things by hand with little colour cubes (I keep these and poker chips in a bucket on my desk as programming aids).  I got an answer, submitted it, and it was wrong... but not because I'd messed up, but because I'd forgotten that I has started from the example case (and got that answer).  Trying my actual input by hand, I did make a mistake.  And then went to coding a search.  I know that all this playing around is part of the reason why my part 1 took about 2h:45.  Part 2 was just making some adjustments, and a  wait.

As my initial solution was a bit of mess and pretty slow.  I did it as a weighted graph with actual stacks that overcomplicated things.  It was hard to read coming back to it, so I just wrote a new one from scratch (not even referencing it) to clean things up and make it faster (its now seconds).  Now I'm just using an array of strings for the map... the ones at the hole locations (because those hallway spaces don't exist except for adding energy cost) can be more than one character (and are the stacks).   This makes the state a lot simpler to manipulate and pass around in a search.  This is the start for the example case:

    ['','','1330','','2213','','1102','','3020','','']

I started with basic Dijkstra: priority queue, generating moves and queuing them.  To make things simple, I just copy-pasta'd the cases for exiting a hole to the left and to the right.  Scanning hall locations in the direction until it runs into something.  Additionally, I made a table of illegal moves to catch and remove them quickly... because there are positions that block each other:

    #############   The A amphipod in the fourth hole cannot move to 5 or 7,
    #...D.5.7...#   because it would block D from its hole, and D already
    ###.#B#C#A###   blocks A.  It can come out if it goes into the alcove
      #A#B#C#D#     to the right.
      #########

For those out of a hole and in the hallway, they have one possible move to check and add (to the bottom their hole, if it's open for business (all amphipods that don't belong there have left)).

Of course, with Dijkstra comes the question of a heuristic for A*.  And I went with a potential energy tracking solution for doing that.  I precompute at the start a total minimum estimate.  For each amphipod (that has to move out of a hole, as the test case starts with an A and C already home), add the cost to move it out to the spot next to its hole.  For its second move, we don't know how far it will go in, but we know the sum for all of them going into the hole (so we add in the total cost for going to all of the depths... and the amphipods can count the one they ultimately use).

Now when an amphipod makes a moves, it adjusts the potential it converted into actual cost (the current potential is part of the state along with the hall array and the actual energy spent).   The basic idea being that when it leaves it a hole subtracts the amount we accounted for that, and when it enters its hole then subtracts that part from the potential for the depth it used.
                                                                                                   But we can do a bit better, because when we move out, if we didn't move to the spot that we costed the amphipod for, we can add in the cost for getting there to the potential.  Thus making that amphipod's heuristic cost in the potential  now exactly equal to the cost of its final move.  Which means, that once there are no moves out of holes anymore, the heuristic is now perfect, the potential is the remaining cost.  So the first state to get to that point can end the search early with it's current `energy + potential` (which is also it's weight in the queue), because all the remaining moves are forced AND we've avoided creating positions that block (so they can be made).                               

As a search, this is an interesting one.  What tends to make these interesting is the little details that are unique to the puzzle that you can play with to get better performance.  And I've managed to get this one to good enough without going into low level stuff that makes the code less elegant.  And that tends to be the sweet spot for me with these.  I know a lot of people like to really dig in there, and I think this one gives a lot of opportunity for that, which is fitting for a problem in the last couple days.

⇧ **1** ⇩ (100% upvoted) · 💬 **0** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1v4c0ht/2021_day_23_in_review_amphipod/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1v4c0ht>

---

**💬 Comments** (6 archived; Reddit counted 0) · Sort by: **Top**

---

**[u/surgi-o7](https://www.reddit.com/user/surgi-o7/)** · Jul 23, 2026, 12:44 UTC

Ha! Loved this one so much I had to convert it to a game ([itch.io link here](https://joseanon.itch.io/troopahs))

<sub>⇧ **5** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v4c0ht/2021_day_23_in_review_amphipod/oz9tedx/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oz9tedx)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 23, 2026, 12:35 UTC

My git notes state that I got my part 1 star with a hand solve (I don't remember if I got it before or after Christmas), but I didn't get a working code solution until the 28th.  My initial solution was just a blind DFS search (there are at most 2 moves taken per amphipod, which I was able to encode in just 28 possible movement patterns; the search space is not THAT large, so a brute force search is possible), taking about 55 seconds per part (1m50s total runtime).  I particularly loved that part 1 and part 2 can share the same search engine if you just treat your initial input letters in positions "1234 5678" across two different patterns: "1234 5678 ABCD ABCD" for part 1, and "1234 DCBA DBAC 5678" for part 2.  Over the next two weeks, I then added additional solutions for Dijkstra and A\* approaches, along with better pruning, getting my DFS solution down to 57s total, but more importantly with my A\* down to 9 seconds.  
  
Still, this is my longest-running solution of 2021, so I still hope to find time to make it run a bit faster.  It was this day that forced me to finally implement a true minheap algorithm in m4, rather than relying on my previous bucket-based priority queue, because the priority ranges were far enough apart (when moving a D amphipod can bump the total cost by 1000) that linear scans for the next occupied bucket were noticeably slower compared to other days where my A\* searches only had to visit buckets within a range of 20.  
  
An encoding of 3 bits per position (including a marker for empty) \* 7+16 positions needs 69 bits; but it is possible to encode the entire state in less than 64 bits: with 21 bits for the hallway, you are left with 10 bits per side room - but since those cannot have any lower gaps, you can encode those in 10 bits each (2 bits for the number of unoccupied slots, and 2 bits per amphipod in the occupied slots)

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v4c0ht/2021_day_23_in_review_amphipod/oz9rllp/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oz9rllp)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 24, 2026, 12:24 UTC
>
> In trying to speed up my solution, I discovered that one of my earlier code optimizations (trying to detect deadlock in order to prune states from the search) had a flaw that wasn't triggered by my input but went into an inf-loop on another input when it over-pruned and thereby underflowed the work queue.  Writing correct pruning code that doesn't add more time to compute than what it saves on avoided paths is tricky!
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v4c0ht/2021_day_23_in_review_amphipod/ozh0xrs/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ozh0xrs)</sub>

> **[u/TheZigerionScammer](https://www.reddit.com/user/TheZigerionScammer/)** · Jul 28, 2026, 13:20 UTC
>
> >An encoding of 3 bits per position (including a marker for empty) * 7+16 positions needs 69 bits; but it is possible to encode the entire state in less than 64 bits: with 21 bits for the hallway, you are left with 10 bits per side room - but since those cannot have any lower gaps, you can encode those in 9 bits each (leading 0s followed by a 1 to tag the start of occupied slots, where the leading 1 can appear in one of 5 positions among your 9 bits; then 2 bits per amphipod in the occupied slots).
>
> [My solution](https://topaz.github.io/paste/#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) does something similar when it encodes each position for the cache, it translates each position into a unique binary integer which it uses to check if a position has been seen before. It encodes the contents of the hallways with 21 bits total for the same reason yours does, but it doesn't track the positions or identities of amphipods in each home column, what it instead does is assigns each home column an integer starting from zero, and every time an amphipod leaves the home or returns to the home that integer is increased by one. A value of 0 means no amphipod has left yet, a value of 2 (or 4 in Part 2) means all the amphipods have left and the home is empty, and a value of 4 (or 8) means that column is full of its own amphipods. Each column is translated into three bits in Part 1 and four bits in Part 2 (although looking at my code I used five in Part 2 for some reason), meaning every possible position could be encoded in 33 bits for Part 1 and 37 bits for Part 2.
>
> This of course assumes that you HAVE to move all the amphipods out of each starting position because the bottom amphipod in each column is not already home. This was true in my input and I believe it's true for everyone else's as well, but if there's an input where that isn't true I'm sure it could be handled with a little more work.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v4c0ht/2021_day_23_in_review_amphipod/p09d50q/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p09d50q)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jul 23, 2026, 13:12 UTC

I really struggled to get good, clean code for this one. [My solution](https://github.com/codewhippet/AdventOfCodeWhippet-Public/blob/main/AoC2021/Puzzle23.cpp) ended up with a mess of special cases and hard-coded constants. I had hoped there would be a neat [Tower of Hanoi](https://en.wikipedia.org/wiki/Tower_of_Hanoi) style solution, but it doesn't seem like there is one.

At least it didn't give me as much grief as [2016 day 11](https://adventofcode.com/2016/day/11)!

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v4c0ht/2021_day_23_in_review_amphipod/oz9ysyu/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oz9ysyu)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jul 23, 2026, 14:19 UTC

Looking at my original Perl code it is totally general so I don't know why I took 6 extra hours before submitting the pert2 solution, but I do suspect some xc skiing got in there.

Regarding efficiency, I must have been totally satisfied with the first version that worked, since there are zero attempts to optimize it, not even a priority queue of upcoming moves which is more or less my default approach.

There is a single heuristic here which is that A and B defaults to moving left first while C and D assume going right is best. Any move which would result in a previously visited configuration with greater or equal energy use up to this point is pruned of course, but a Dijkstra/A\* based search would be orders of magnitude faster!

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v4c0ht/2021_day_23_in_review_amphipod/ozadcdx/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ozadcdx)</sub>
