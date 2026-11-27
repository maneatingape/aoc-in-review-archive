# \[2017 Day 20\] In Review (Particle Swarm)

`Other`

Today we're helping the GPU with particle effects.  And so we delve into the strange world of discrete physics using Manhattan distance.

We've got a list of particles with position, velocity, and acceleration.  And things apply on ticks in the expected ways... velocity gets modified by acceleration, position gets modified by velocity.

Part 1 wants to know which particle stays closest to the origin the longest.  Which is to say we're considering the limit as time -> infinity.  In the long term, acceleration is king, with velocity being only a tie breaker.  And since there is no jerk in the system, the accelerations are constant.  And so, we can toss out all particles not at the minimum acceleration immediately.  That leaves 3 in my input.

Of course, they might still be going in any direction, so I simulated them until they were all are diverging so that I could easily compare which is moving away faster.  And I use the fact that acceleration dominates in the long run... so the signs of the velocity and positions vectors will align with each other and it (with 0 counting as both +0 an d -0... so I just used multiplication for my alignment check `$a * $b >= 0`).

Part 2 wants us to find all particles left after collisions.  I used the simulator from part 1 and a hash table to detect collisions. And simulating until all particles are diverging from the origin (like in part 1) was enough for my input.  But I did check further, because just because particles are moving away from the origin doesn't mean that they aren't still on a collision course with another particle (ex. a fast particle catching a slow one).  But in my input that never happens.  It could happen, as not all particle pairs are diverging from each other at the point they're all diverging from the origin... the last pair has its final closest approach about 300 ticks after.

So this was a fun little bit of discrete physics simulation.  You could just simulate a long time for both answers if you wanted to brute force (more ticks means more potential to be correct).  Or you could play around more with the math if you wanted.   I did some of both.

⇧ **1** ⇩ (100% upvoted) · 💬 **8** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1rysmly/2017_day_20_in_review_particle_swarm/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1rysmly>

---

**💬 Comments** (8 archived) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 21, 2026, 07:06 UTC

For part 1, there is no need to simulate once you know the full (discrete) equation of position. Two tricks: acceleration gets added in steps, and once you rearrange to collect the same powers of `t` you will see that the velocity decider has a half acceleration added:

    p(t) = p + v.t + a.t.(t+1)/2
         = p + (v + a/2).t + a.t.t/2

Turns out that wasn't even needed for my input and I expect all inputs: the velocities alone were different enough. For example, two of the three particles with minimum acceleration in my input:

    1: p=<...>, v=<33,103,78>, a=<2,0,0> => mh(v)=214, mh(v+a/2)=215
    2: p=<...>, v=<36,105,-25>, a=<0,2,0> => mh(v)=166, mh(v+a/2)=167

So particle 2 wins either way. This way it WOULD have mattered, now particle 1 wins:

    1: p=<...>, v=<-105,36,-25>, a=<2,0,0> => mh(v)=166, mh(v+a/2)=165
    2: p=<...>, v=<36,105,-25>, a=<0,2,0> => mh(v)=166, mh(v+a/2)=167

<sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rysmly/2017_day_20_in_review_particle_swarm/obmmmtz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_obmmmtz)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 20, 2026, 10:45 UTC

On this puzzle, I was surprised to see maneatingape's solution hard-coded 40 iterations for part 2 rather than checking for divergence from the origin - but based on what I could scrape from the megathread, I was unable to find any inputs that failed that hard-coded limit. Your formula for divergence (foreach dimension: acc\*vel >= 0 && acc\*pos >= 0) was cleaner than mine (velold.manhattan() <= velnew.manhattan() && posold.manhattan() <= posnew.manhattan()).

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rysmly/2017_day_20_in_review_particle_swarm/obgpbnb/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_obgpbnb)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 20, 2026, 12:52 UTC
>
> >Your formula for divergence (foreach dimension: acc\*vel >= 0 && acc\*pos >= 0) was cleaner than mine (velold.manhattan() <= velnew.manhattan() && posold.manhattan() <= posnew.manhattan()).
>
> That said, I just tested; my input file requires over 200 iterations for every surviving point to reach alignment into the same octant (each dimension has the same sign across p/v/a), vs. 46 iterations with my construct of just merely insisting that both velocity and distance are moving in the right direction (Manhattan distance is finally growing, even if the point has not yet crossed the axis into the right octant).  And still longer than hard-coding to 40 iterations when the last collisions happen barely before then.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rysmly/2017_day_20_in_review_particle_swarm/obh881o/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_obh881o)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Mar 20, 2026, 11:08 UTC
>
> Sure enough, my input has it's last collisions at tick 39 (ten particles collide at that point).
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rysmly/2017_day_20_in_review_particle_swarm/obgsdrx/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_obgsdrx)</sub>

> **[u/andrewsredditstuff](https://www.reddit.com/user/andrewsredditstuff/)** · Mar 20, 2026, 11:22 UTC
>
> I found the following comment in my code:
>
> // This is a bodge - run the simulation until we haven't had any collisions for a while and hope it's long enough to represent the final state.  (But it turns out it only actually needs 10).
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rysmly/2017_day_20_in_review_particle_swarm/obgu8dt/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_obgu8dt)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Mar 20, 2026, 11:27 UTC
>
> I guess I can lower my hard-coded 1,000 iteration count then :)
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rysmly/2017_day_20_in_review_particle_swarm/obguvuj/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_obguvuj)</sub>
>
> > **[u/Boojum](https://www.reddit.com/user/Boojum/)** · Mar 20, 2026, 21:24 UTC
> >
> > Looking back at my code, I'd used 10000!
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rysmly/2017_day_20_in_review_particle_swarm/obk6mgq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_obk6mgq)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Mar 20, 2026, 23:07 UTC

I was just lucky with my input: The first minimum acceleration value I found was correct for part1, with no check for any duplicates, then for part2 I just kept going until I had 50 iterations with zero collisions.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rysmly/2017_day_20_in_review_particle_swarm/obkpyh5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_obkpyh5)</sub>
