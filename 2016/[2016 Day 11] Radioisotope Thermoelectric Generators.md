# \[2016 Day 11\] In Review (Radioisotope Thermoelectric Generators)

`Other`

Today the mystery of what the Easter Bunny is up to just grows... as we find out that one of the uses for the microchips involves experimental RTGs with poor radiation shielding.  Even with a hazmat suit this does not sound safe.  But we'll have to overlook it, because we knew the job was dangerous when we took it.  We just need to get all the chips to the fourth floor and we'll be able to make a shielded computer, which we'll need going forward.

The description for this problem is long, with lots of explanation.  The job is sort of like one of those "get a wolf/chicken/grain across a river" problems.  Only with four floors, and the unsafe condition is having an unconnected chip on a floor with other generators.

My solution for this was quick and dirty (and I haven't really looked at it since).  But it runs in 5 seconds for part 2 on old hardware.  Which is why it's still a mess... it was good enough.  It's still just BFS and the state is in a hash table.  Clearly bit arrays could make doing the checks much faster (even just arrays could be faster and cleaner).  And as for using BFS... I don't ever really go into a search problem thinking if I want BFS/Dijkstra/A*.  They're largely the same thing.  I just start writing a search and the code evolves into one of them.

What made BFS work well here is in how I checked for spots that have been visited.  The key is that instead of just taking where all the specific devices are as your state, you want the pattern of them.  There are a lot of symmetric positions that don't matter to moving things.  Basically, if you take a position and permute the element names, it's the same job.  So what I did  was to take each element and concatenate the floors for it's chip and generator together.  Then I sort the list of those pairs (which forces any permutation to the same order) and add the elevator floor at the beginning (because that's important to the state too.  The result is a string of 15 digits for part 2... which I just used as the key for a hash table.  But, if you treated it as a base-4 number, it would fit exactly 30-bits... and that's big, but would certainly be a doable size for a bit array even back in 2016.

When you strip the symmetries the search space becomes quite small.  Without that, a quick test of using a signature that's just the devices sorted alphabetically has part 1 taking 24 seconds with a queue that goes over 50k states in the middle (instead of less than 1 second and a queue that tops at 1.5k).  Testing part 2, and it didn't take as long as I thought... 37 minutes with the queue topping 1.2M (normally it tops around 3500 in the queue).  So this one isn't as far out of reach as I thought... weak solutions don't have to take weeks.

I also seem to recall that someone pointed out that if you just add just one pair at the bottom for part 2, it takes 12 steps more.  And the two pairs take 24 more.  And in testing it myself... there were also two pairs already at the bottom in my starting input, and removing one of them resulted in taking 12 less.  And if you think about it, if you just had the elevator at the top floor with a chip/gen pair and another pair on floor one to bring up, it would take 12 steps.  Three steps bringing the elevator down (with a generator so you can do that) and then 3 steps to move that group of three up one floor (repeated 3 times).  And so the input from part 1 is already at a state where adding additional pairs is stable.  There's no additional savings or penalties for adding new pairs, just repeated dragging them up one at a time.   Which makes a lot of sense because you can only move 2 items at a time.  Certainly, if you assert or prove this, you can just do the problem removing a pair and adding 12 and 36 for the parts.

So, this is the Sunday problem of the first real weekend of 2016.  And a search like this that can get a bit out of hand makes for a heavier problem, so this probably a good place for it.

⇧ **3** ⇩ (80% upvoted) · 💬 **8** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1r1u4zb/2016_day_11_in_review_radioisotope_thermoelectric/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1r1u4zb>

---

**💬 Comments** (8 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 11, 2026, 11:12 UTC

You can pack the state even smaller. 2 bits for the elevator, plus 6 bits for each floor, gives you 26 bits total. Why 2 bits for each floor? Because it is only the count of generators (0-7) and chips (0-7) that matter per floor, not the names. For once, I actually found octal numbers useful while debugging how the search was progressing.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r1u4zb/2016_day_11_in_review_radioisotope_thermoelectric/o4s45gp/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o4s45gp)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Feb 11, 2026, 11:46 UTC
>
> I think I thought about that and came to the conclusion that it required more proof that I was willing to do at the time.  Because (AM,AG,BG,BM,E=2) is different than (AM,BG,AG,BM,E=2)... in the first you can go up or down, but in the second you can only go up.  Which results in the second case taking 2 extra steps (to make it to the first position and then do the same solve).  You'd need to show that this sort of thing can't be arrived at from starting positions in the input (my input does not have this sort of interlocking pairs, and probably any shortest solution will not create such a thing... but it needs proof).  It's much easier to just rest on the fact that you can just swap the As and Bs... (BM,BG,AG,AM,E=2) is definitely the same job.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r1u4zb/2016_day_11_in_review_radioisotope_thermoelectric/o4s88dp/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o4s88dp)</sub>
>
> > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 11, 2026, 14:41 UTC
> >
> > Hmm. Your layout does not directly correspond to a starting position given by one of Eric's puzzles.  But a similar situation can arise if you have a wall of 3 generators on floor 1 and 3 microchips on floor 2 that you must get past when starting on floor 1 - and in scraping the megathread, I see that at least SOME coders did get such a starting input file.  So merely counting items per floor is not quite enough state.  And it's a bummer when Eric's inputs are inadvertently more challenging for some users than for others.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r1u4zb/2016_day_11_in_review_radioisotope_thermoelectric/o4t0x5a/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o4t0x5a)</sub>
> >
> > > **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Feb 11, 2026, 15:51 UTC
> > >
> > > Yeah, it's just an example I quickly thought up... it's not so much about it being a starting position, but a position you could potentially create while searching.  The existences of one such pattern makes me wonder about other patterns I might be missing and how to numerate all of them.  And I can see how the three generators under three microchip situation can be another problem.  
> > >
> > > In general, it's kind of unavoidable to occasionally have inputs that end up less challenging than others.  You can't predict every heuristic people might throw at something that might just work for them.  Things are going to get missed, and people will get lucky.  From the solver side, it's sometimes hard to tell if a solution coded on assumptions for your input would work for all inputs.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r1u4zb/2016_day_11_in_review_radioisotope_thermoelectric/o4tf3rg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o4tf3rg)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 11, 2026, 15:32 UTC

>Three steps bringing the elevator down (with a generator so you can do that) and then 3 steps to move that group of three up one floor (repeated 3 times).

No, you can't quite do that - the chip left behind on floor 4 would fry. Running the scenario of starting on floor 4 with 2 gen/chip pairs and trying to go retrieve a gen/chip pair from floor 1 requires a minimum of 14 steps (12 steps is only possible if you start on floor 4 with 1 gen/chip pair).  But you DO have a correct observation that every addition of a new gen/chip pair to floor 1 only adds 12 more steps to the overall solution - it's just that those 12 steps are NOT consecutive among the overall winning configuration.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r1u4zb/2016_day_11_in_review_radioisotope_thermoelectric/o4taxb0/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o4taxb0)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Feb 11, 2026, 16:03 UTC
>
> Yeah, it's more that that's the minimum required, so when you see it repeating you know for sure that it's being managed somehow.  The exact implementation is left to the schmuck in the hazmat suit.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r1u4zb/2016_day_11_in_review_radioisotope_thermoelectric/o4thmz5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o4thmz5)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Feb 11, 2026, 15:32 UTC

Yes, I used BFS and a 30-bit hash of the state, but lots of pruning (it's too long ago so I can't immediately tell what & why...) and compiled in C, so it runs in 3.6 ms on an M4 chip.

    // State hash value from floor numbers of elevator + all devices (sorted).
    // Elevator + max. 7 elements, 2 bits per element = 30 bits.
    static uint32_t hash(const State s, const int elms)
    {
        uint32_t h = s.elevator;
        for (int i = 0; i < elms; ++i)
            h = (h << 4) | ((uint32_t)s.pair[i].generator << 2) | ((uint32_t)s.pair[i].microchip);
        return h;
    }

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r1u4zb/2016_day_11_in_review_radioisotope_thermoelectric/o4tb1ov/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o4tb1ov)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Feb 11, 2026, 15:36 UTC
>
> Would probably be a lot faster by using a real hash function. I mean the hash itself is fine but I made a quick & dumb binary-search-insert function to store them in order.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r1u4zb/2016_day_11_in_review_radioisotope_thermoelectric/o4tbskw/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o4tbskw)</sub>
