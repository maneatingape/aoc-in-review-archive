# \[2019 Day 12\] In Review (The N-Body Problem)

`Other`

At Jupiter we find ourselves needing to track the Galilean moons.  And so we get to work with a discrete physics model again.  This time we're not given a value for acceleration, but a method to calculate the current gravitational acceleration of an object in the system.  Not a realistic one, but it provides the same functionality of holding the system together.

The title alludes to the fact that there typically isn't a nice general formula for the orbits of objects in a system, and so this sort of simulation is a common thing to do.  I remember having code for an N-body simulator on the C=64.  Put in the values for a model of the Solar System, and after a year, Jupiter rips through the inner system, flinging itself and all inner planets out.  You need high precision and processing power (to do tiny steps), and this lacked both.

As for this problem, it's not much different than the last problem of this type (apply acceleration to velocity, then velocity to position), except that we need to work out the gravitational effects between all pairs.  I did speed up my Smalltalk solution by pre-building a list of the pairs of Moon objects as I read the input and created them (instead of the triangle loop of indices and doing look-ups all the time, just make the list once of all pairs of object references).  You calculate the gravitational acceleration between them, and add it to one and subtract it from the other (because symmetry).

Part 2 comes along and nicely warns you not to brute force it (my answer is 48-bits).  My first solution made the easy jump to the fact that the dimensions are independent.  They'll each have a cycle, and the lcm will get us the answer.  But I didn't think further than that to start... so I looked for loops on each dimension with position and velocity.  I did conveniently print out the states when I found a cycle, though.  Which lead me to noticing that there was a column of 0s in the velocity vector at the dimension that was looping.  Leading to thinking a little bit more and realizing that the system is invertible.  Since any state can run backwards, it must loop at the start.  Reducing the check to look for just 0s in a velocity column revealed the final detail when I didn't get the correct answer.  That the system reverses half way through the cycle (momentarily stopping before the symmetry reverses things), so you can find the "half-loops".  Which for lcm means that all the values have additional common factor of 2 that was missing.

And so, this is a nice little problem.  Discrete physics is always a little weird, in that physics is normally Applied Math and Calculus, but we end up finding ourselves getting into Pure Math and Number Theory territory.

⇧ **2** ⇩ (100% upvoted) · 💬 **3** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1tayrls/2019_day_12_in_review_the_nbody_problem/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1tayrls>

---

**💬 Comments** (3 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 12, 2026, 11:45 UTC

Here's [my contribution](https://www.reddit.com/r/adventofcode/comments/sg1k2v/2019_day_12_part_2_when_moons_collide/) to the lore of this day - a discussion about the Chinese Remainder Theorem and non-coprime moduli, followed by a determination that the second example doesn't actually cycle if your simulation includes collision detection, since at least one pair of moons has at least one time where they occupy the same location in all three dimensions.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tayrls/2019_day_12_in_review_the_nbody_problem/olcqzmt/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_olcqzmt)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · May 13, 2026, 11:57 UTC
>
> Nice find re. moons colliding [u/e\_blake](https://www.reddit.com/user/e_blake/) !
>
> Looking at my own code there are three sets of looking for either x, y or z being the same as the starting position, noting down the first time it happens for each of them. In theory I could have unrolled this code so that after (say) x was found, only look for y & z etc, but that would have required 6 permutations of the code. It is more likely to speed it up with SIMD style programming so that (x,y,z).signum could be calculated in parallel, possibly by extending both position and velocity with an dummy item. This way a single 128-bit SIMD operation could handle four 32-bit values.
>
> I guess I could test in Godbolt to see if simply working with four i32 value would be enough to auto-vectorize the code, currently my very straight-forward code doesn't do anything funky at all except in the final determination of the potential energy.
>
> BTW, it uses almost 3 times as long as [u/maneatingape](https://www.reddit.com/user/maneatingape/) to solve the puzzle so I'm leaving a lot on the table...
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tayrls/2019_day_12_in_review_the_nbody_problem/oljunkt/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oljunkt)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · May 13, 2026, 22:26 UTC
>
> Or you could assume that the scale is such that space is big, and the moons are tiny compared to the boxes, and so they'll fly by each other.
>
> This made me curious about how big the area is... for my input it goes from -1780 - 1785 in two of the dimensions and -1149 - 1139 in the other.  
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tayrls/2019_day_12_in_review_the_nbody_problem/olnk8yc/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_olnk8yc)</sub>
