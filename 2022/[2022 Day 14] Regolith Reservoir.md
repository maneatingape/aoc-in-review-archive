# \[2022 Day 14\] In Review (Regolith Reservoir)

`Other`

The distress signal lead to a waterfall, and as the trope goes, there's a large hidden cave behind it.  Following the signal into the cave, we find ourselves threatened by falling sand.  And we have a sand physics simulation to go along with the water simulation from 2018 (Reservoir Research).

The general idea is similar... sand is falling down from a point at (500,0) like before.  There are a bunch of walls that going to form obstacles to redirect the flow.  The format of the input this time is different, in that the lines cover chains of walls, and it's up to us to spot which way the walls go,

As for the simulation, it's actually a bit simpler.  Sand falls straight down, then diagonally to the sides, and eventually when it comes to rest, the sand piles back up.  The description was very suggestive of a stack to me so that's the first solution I did... push the locations to fall down, and when things are blocked, fill and pop back up.   For part 1 you need to know where go below the max Y coordinate, and for part 2 you put a floor there and run it again... it was one of the faster part 2s in this year (and I didn't gain that many positions for it, so it looks like many people were similarly well positioned for part 2).
                                                                                                    Of course, that's just the stack version of the recursive approach, so I followed up with the actual recursive version later that day.  Which would be the first solution in 2022 that required turning off deep recursion warnings in Perl (it spawns about 200 of them).  The recursive version is actually a little bit faster.  It's certainly a lot simpler than the mutually recursive functions I did for the water in 2018.

⇧ **2** ⇩ (100% upvoted) · 💬 **9** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1vnz16d/2022_day_14_in_review_regolith_reservoir/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1vnz16d>

---

**💬 Comments** (10 archived; Reddit counted 9) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Aug 14, 2026, 08:45 UTC

For [my solution](https://github.com/codewhippet/AdventOfCodeWhippet-Public/blob/main/AoC2022/Puzzle14.cpp) I ran the simulation exactly as described, simulating each grain of sand until it came to a rest. It's a small area, so even with the brute force approach it completes in less than a second for part 2.

I remember seeing an exceptionally neat idea in a megathread for this one (or one of the larger variants of the puzzle?). Each horizontal line casts a 'shadow' of an upside down triangle underneath that carves out a section of the sand pile.

I haven't tried this out as an approach, but when I come to revisit it I think I'll use that idea and do part 2 as:

* Fill in a full sand triangle
* Rasterise the lines on top
* Line-sweep down the area removing sand that doesn't have any sand in the 3 slots above

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vnz16d/2022_day_14_in_review_regolith_reservoir/p3lz43a/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p3lz43a)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Aug 14, 2026, 23:03 UTC
>
> Okay, I have an [absolutely dog-awful proof of concept](https://topaz.github.io/paste/#XQAAAQAyDQAAAAAAAAAxm8oZxjYXrgHM6lvSpwgOpqcXPWjwLLjDo2K34nYFrxZ3RgyWX+w/vjXrfjJi1kunxRj3eTKko3OJ9EU06BGIp/uwP87FmWLSQ+/YzsL64lYHfmnHBEOaHxhWTUJnbCt7q2fqMCYId+m/80nvviuzWtA0MqFZ0cy2d88Pg8JKmWcdgr8EFionkT+t0KpLwTt/pebMF+uEfPS4FJwi7Qid8UOPXTa9XuiGj60IeTewLZ6nC6xqCqYjxIF2z7QNFv7pDMxanI/9N7n001tjZbAi4bbcbbtXMEUHFVeCRniJSPEOW6xyAJkMv11D2E6TlxGXEx9tEIerlAuag+0JZAcyC2apFxtaEJFD4x9LKSoW3zLa3EilFPBS1EmwQ17d83wZh8vuOwavRLZvDiST0O9C8AqqWFr44tISkZS1lStAC7vsBljtJHIKuvHOHJ5Ufwd8b6PEU1V+vQ1+M3UdzuTl7tJDyD/YZzjVoo/+yrfjsSzLiOlw0Fjotz+gp/DAaz37YU7nuW/EkBW9ojTY41HN4ko+9W8GRveZAel4CZ6u7qDU4c/SayXwa1x+LAq1HlhOm57ISjw1a1U44COgc6vlH7WpNonBORDv/Y08JUuykZz4BOZqCLWq4kh3Lt8GcrdRlihTxvUGqnLtLKCSTk13bByAcgMIgHEd3h5sxeqxydFW11Hv3vwyjtyPBem9JgaObWvxUEJE4SSz6+5sPaiNHDosVvEXtnOsf/Ia9Zll/fxBNKQ6RHAXaK3EXFfG+Ei89me0SYWrbZO47BE81YjFVecDIshnWr8UC2KYvkcZ6gyzdkfDbgxaCx0Aejh2io9gUlnTiGQa7pZqb7/CaFsLKtExyAXCu1WIOnudX2WcrtiGVGhD/8BIBg3xNFCJQh6G5Q8CNumEn5/9I6nd8QGB0UOQbJtqUycns2nRoQz8rv6UoSfdGLGHZGO9vi9e+Qd7BZuzM4dkVNFUpPJWXO6kogFkL5bIPqza3HoH5BOPRhkGBTGKfGDBV9GWKPPRW9DtrIiHeNiO4G44dbPUluvPJ95Mns4MGr6k5VBIXsPYcDMW5HiyUwQ4+RnAZjKRO9HDUq8x9igKlOcd482NcFt8kh0TLqAudIMPzNoXOeh8zIuGVn4L0vbqOQX4Uz5rEwSMPO0MPXecf7bGeijdUN+do6BVni+ljq7YxiyGWQN/zSH0opmTfNzyFazkWrhRPjHJi0usi5iFXXnubLwlqaLsgom1hap1SvWU9tuMc/pdW/joGKH8me2sajL/C6S65bhVlyvfOlt8HeDTTgDou6SNFJL1+r1rPycQBBriUOLNZ531ZXfA2gGHK/9tlGOVabHP6LnIK6hMIHjTG+Y9u7e2y0wTKiawar3jHehp745UWAUaChg5KRKMg+aSseDQt/nYiKUDRZMc6ZSh63lr77XaAcwTRU2X50p9T+Me2y1zKvWhHjz+f57214v+Gpi0hlrn+aU/CdL5CsMybL+dEey7b1BzoUqrcpCcSLUqZHwExhDP1a7LDYAgUmfLz1auwnGWiGpxy1FEyKKBWBd5g/VSeO/gvv4TsUSkcmz4tFSq4v8tetMA) which solves part 2 in \~74us, which compares favourably to [u/maneatingape](https://www.reddit.com/user/maneatingape/)'s benchmark of \~146us at least in principle.
>
> Ape's solution does both parts in that \~146us and there's an element of re-use as well, so it's not clear if part 1 could be solved in <70us in isolation. But there's a further optimisation lever I haven't pulled yet on the proof of concept: a lot of the input won't be as wide as the full pyramid, so you can clamp the removal scanning to a narrower band in the middle and it should still work. At a rough guesstimate that might get it down to the \~65us range.
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vnz16d/2022_day_14_in_review_regolith_reservoir/p3qqai5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p3qqai5)</sub>
>
> > **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Aug 15, 2026, 00:00 UTC
> >
> > Part 2 of my solution take 115µs/146µs or 78% of the total time, so this is very promising if your part 1 can scale proportionally.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vnz16d/2022_day_14_in_review_regolith_reservoir/p3r0mmg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p3r0mmg)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Aug 14, 2026, 10:31 UTC
>
> Ha, thanks. That wasn't anything special, was it? The only smart/tricky thing was to NOT add a border on the left, instead reuse the newlines from the input file as a single border column which also catches steps to the left from the start of a line.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vnz16d/2022_day_14_in_review_regolith_reservoir/p3mcmz8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p3mcmz8)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Aug 14, 2026, 19:03 UTC
> >
> > [u/ednl](https://www.reddit.com/user/ednl/) I'm guessing you are commenting on day12?
> >
> > I first got the idea for single shared buffers on a linearized map when I wrote the winning entry in an international Pentomino solver competition: I could handle a 6x10 map with 7x11=77 bits, with the border pre-filled with 1 bits.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vnz16d/2022_day_14_in_review_regolith_reservoir/p3pbpo7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p3pbpo7)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Aug 14, 2026, 20:09 UTC
> > >
> > > Yes it was about day 12 because DCW linked to my comment on day 12.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vnz16d/2022_day_14_in_review_regolith_reservoir/p3pqi1f/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p3pqi1f)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Aug 14, 2026, 09:11 UTC
>
> I think you might be able to skip out the sand rasterisation as well. The full sand triangle has a closed-form solution, so you can clip the rasterised lines to within that region only. The line sweep then goes down adding in new areas of shadow wherever there are 3 non-empty blocks above. The answer is then just the calculated area of the full triangle minus the swept shadow area.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vnz16d/2022_day_14_in_review_regolith_reservoir/p3m2a65/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p3m2a65)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Aug 14, 2026, 18:58 UTC

I originally did the same as [u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/) with a straight simulation, then later on during the Cognite-internal discussion several of us saw that all the voids were upside down triangles, the size of which could be calculated directly (n\*(n-1)/2). The only worry was partly overlapping voids.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vnz16d/2022_day_14_in_review_regolith_reservoir/p3pakvt/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p3pakvt)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 14, 2026, 10:47 UTC

Another day where I got both stars by a golfed solution (523 bytes and 17s runtime at the time), and only then rewrote for speed (130ms when I no longer have O(n<sup>2</sup>) effects from carrying everything as a giant parameter list). My latest incarnation of the golf is even better - after a couple of hours of tweaking yesterday, I got down to 391 bytes and 370ms runtime.

    define(d,$0efine($@))translit(_(d(y),0,include(I)),d(l,e($2+($5>$2)-($2>$5)))
    d(d(c,`ifdef(e($1).e($2+1),,`f(e($1),e($2+1))')')e,d(_,`ifelse($2,,index($1,2)
    len($1),$3,,,$1$2,$4$5,`_($4,d(`y',e(y-(y-$2)*($2>y+0)))$5,',$4,,`_($@,',$3,-,
    `_(l(,$@),l($@),-,$4,$5)',`_($3,$4,')d($1.$2)')$0val($d(f,`ifelse($2,e(y+2),,
    `ifelse($2,y,`d(o,2)')c($@)c(~-$@)c(1+$@)d($1.$2)o`'')')1)) >,`))')_(f(500))

Such a nice feeling to fit a punchcard. And good luck if you're trying to figure out where I define my alias `e` for `eval` - shuffling my line lengths to land the newlines at useful spots makes for some odd nesting.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vnz16d/2022_day_14_in_review_regolith_reservoir/p3meszy/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p3meszy)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 14, 2026, 11:39 UTC

My recursive solution makes it easy to do both parts in one pass after populating the rocks into the grid - I check before recursing whether I have reached max_y, but tally visited points after recursing. I tallied by outputting '1' before the check first passes, and '2' afterwards. My answer is then just index(tally, 2) for part 1 and len(tally) for part 2. But part 1 is such a small subset of the part 2 answer that this does not provide the same "cut runtime in half" boost as day 12 did when combining the two parts into one pass.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vnz16d/2022_day_14_in_review_regolith_reservoir/p3mmupi/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p3mmupi)</sub>
