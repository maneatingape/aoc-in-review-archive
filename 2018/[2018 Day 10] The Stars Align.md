# \[2018 Day 10\] In Review (The Stars Align)

`Other`

Today we're calculating the positions of stars to get a message.  And so we've got another classic AoC puzzle type, the creation of ASCII art letters, this time with some simple discrete physics.

And you could just do it step by step, output, and page through until you see the message.  But it's not too hard to put some heuristic on it, like at least only printing messages when the bounding box is small.  For my initial solution, I went a little further, I took the first one read in, and used it against the others as read them, to calculate the range of times when the difference in y coordinates (the smaller axis that will be one letter high instead of an unknown number wide) was small (I used a threshold of 12, in case the letters were bigger than the test).  Combining the ranges, and after about 5, it's already down to two (and it wouldn't feel safe to get less than that, because you'll want to check both floor and ceiling).  So I just calculate the points for each of those, and accept the one with the smaller bounding box.

For a Smalltalk solution, I mixed it up a little bit... I sorted the points, and took two at opposite corners to calculate a range from.  Then I accepted the time with the lowest variance in y.  Here's a list of stats around the solution for my input:

    [10365] 523.16 (345) => Bag(1:318 2:27 )
    [10366] 445.756 (349) => Bag(1:326 2:23 )
    [10367] 389.826 (338) => Bag(1:308 2:26 3:4 )
    [10368] 355.37 (316) => Bag(1:266 2:44 3:6 )
    [10369] 342.389 (180) => Bag(2:58 1:55 3:67 )
    [10370] 350.882 (321) => Bag(1:277 2:39 3:4 5:1 )
    [10371] 380.849 (343) => Bag(1:315 2:27 3:1 )
    [10372] 432.29 (352) => Bag(1:332 2:20 )
    [10373] 505.205 (348) => Bag(1:326 2:20 3:2 )
    [10374] 599.594 (356) => Bag(1:341 2:14 3:1 )
    [10375] 715.458 (356) => Bag(1:341 2:14 3:1 )

First number in brackets is time, second is variance (converted to a Float... internally it's a Fraction, because that's what Integer division promotes to in Smalltalk), third in parens is the number of visible stars (ie positions treated as a Set), and the last bit is a Bag of the counts of stars at a position (ie how many stacks of various sizes are there).
                                                                                                        As you can see here, not only is the variance at a minimum at the solution, but there's a dramatic drop in points to 180 with many double and triple stacked.  Note that one tick later there's a collision of 5, but most stars are back to unstacked.  The test case doesn't exhibit this though... you still get the minimum variance, but it is one of the positions without any collisions, whereas the ones around it all have a few.  That's something to keep in mind if you want things to work for both.

⇧ **3** ⇩ (80% upvoted) · 💬 **9** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1shf0oj/2018_day_10_in_review_the_stars_align/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1shf0oj>

---

**💬 Comments** (9 archived) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 10, 2026, 08:42 UTC

Looking back at my solution I'm wondering how much I was relying on luck with the input here, or whether Eric was nice in the input generation.

I started off finding an approximate time by averaging all of the times it would take for the particles to cross the X axis, and for all of the particles to cross the Y axis, which gives a rough estimate of when the particles are nearby the origin. Then I search +/-10s from that value and look for the frame where the bounding box height is at its minimum.

This does rely on some of the particles on the top and bottom rows to have velocities away from the letters, which is more likely than not if the velocities are totally random, but you can also construct plenty of failing cases where particles on the top all go down and particles on the bottom all go up.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1shf0oj/2018_day_10_in_review_the_stars_align/ofcgrsy/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ofcgrsy)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Apr 10, 2026, 10:14 UTC
>
> For my initial guess I went with a time where the lines of any two points cross, so t0 = dx/dv and be careful that neither dx nor dv is zero. I just took points 0 and 1. Then step up and down to minimise the bounding box. Turned out that up was the wrong direction for my input, so 1 step in vain, after that 13 steps down to find the optimum. So, maybe t0 wasn't such a good guess, could have gone better with two other points if they ended up closer together. Still runs in less than 2 µs.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1shf0oj/2018_day_10_in_review_the_stars_align/ofcr6r7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ofcr6r7)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Apr 10, 2026, 10:50 UTC
> >
> > Hah, turns out (0,1) is the second worst combination out of the first ten points... (0,2) is spot on. Ah well.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1shf0oj/2018_day_10_in_review_the_stars_align/ofcvtu8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ofcvtu8)</sub>
> >
> > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 10, 2026, 11:26 UTC
> > >
> > > From [u/musifter](https://www.reddit.com/user/musifter/) 's observation that there's a significant number of points overlapping for the correct frame, it should be possible to find the correct frame just by counting occurrences of intersection times. Doing all O(n\^2) pairs (\~55k intersections) is probably going to be slower than searching for 10 frames (\~3k projections). But if it's possible to pick up on the most common intersection time using just a subset of the points then it might be possible to find the exact time without doing any searching at all. O(n\^2) on 25% of the points is a comparable number of intersections compared to projections, assuming a 10 frame search.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1shf0oj/2018_day_10_in_review_the_stars_align/ofd0yct/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ofd0yct)</sub>
> > >
> > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Apr 10, 2026, 14:53 UTC
> > > >
> > > > Right now, by using just one pair to get to an approximately right time, and then checking the bounding box per time step, it's an O(n) algorithm with an unfortunately large constant because the guess wasn't great. But like I said, runtime is already less than 2 microseconds. So I don't think checking all pairs will help! But I tried taking the average time for every intersection of the first 5 points, so 5x4/2=10 pairs and that got me the right time immediately. So that would require only 2 time steps: 1 up, nope not better, 1 down, also not better, done. I think that will be a little faster by saving 12 time steps (for my input file). But I couldn't test it right away because my stupid checks depend on the time not being right at first :)
> > > >
> > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1shf0oj/2018_day_10_in_review_the_stars_align/ofe4q60/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ofe4q60)</sub>
> > > >
> > > > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 10, 2026, 20:26 UTC
> > > > >
> > > > > Because the number of intersections could be reduced to roughly the same number of projections I got curious and tried out a [\[very rough proof of concept\]](https://topaz.github.io/paste/#XQAAAQDUCAAAAAAAAAAEnctTpUH7z0Fh0IIr9HgzPLO/etDHpYgzZ00sWT9LeJZ9bxwX7HG6DkMQRBgk3al95GdmJ3/EfYVzFunGptqTk3b5u+8Ok/NRdYH11HMC1WeDzcOPEDpjERcLXt4PTdVkgr/iwSufgZZLwZ1PgBoQvlQTwaIKQykhy83vseobwSqG9yD8TkmAnQs5S1gE5m/hcYB4fZA90Bg2MuuyXQLxQcYzTW2Og5F9S6N7pddB48hAxIFNE0awL4QF2OmmtRKS7K0Mfx5c7kK1Y5H29Xq+FyjEJF4N3EN/UrUkB3WG3vwjuM/L2MjTQnNWaiH/d98yAaGfHxv43xxM2qTZG/gzIH8BC5iN092i+nhn6RonGoS9PSp6RKNe90K/nejjZDYW/ZH6vRUvRSKQgIIWIfqbqC3yTFW6ew2v/FFLOBsM2kD+FSabS0vb/WXWsQvi+SiL6yET7fr7xQcWlulqbw3pA5Frs2O/HlUtbRqdJnyqfCgbzi+Ei9xOXslttNb12Owsr31pa3QOhSx0uSDA0loaosd/pWo1Xi1QuY4Da308EO0M9jrqzGhniBXzvO2a/y1q03jpUdojzGzrLnASPDo9/FhQSf9OSNPfOCx0JAK04f+1kWjKf0C4AnFSRGq5bRCxinsfKQ87eFy9aIYEq/blhL5/SdLwte7aR1q6KRD+ee+vrvKTe4TKMBcZAk6HWxG6x3tMbZa4WlKvLbbdpEx5uzbrs5R69Fz/LLMrr05UuG3r0hU7TY97jJN3YA7bZpoa1XIp0BAiDRql2F33i87r7jwNpVJQoFZca5dCogwQIfMo6qqUtkTTf+SC+tUSRRHEAQjX9m8inNchwL9nH1JdwKw30C5kGAFQSaNauYyKdIe/qG1lzI0yLZZRnUlwdBE2IB4WKgdjtp9okaTuVa56m5PtnqbMVEFDgrmdQQoMfAP6c+DiRcl8n5W3WkHbA1OI/Znh38YJ5Jj7sixPYvKXeDMqJvlSZ6pNlLm/6fGBrDJuzab6RltSeChFoBH3wTVmg98pos/UY/d8TBqwqeiNurD0QP6F0XnACR3R38a4i2zBR/TQFyG+JrRMQ4WUczp4EwsFh+D2ZxMSHRly7VAdT9wz1u/ehf+6GXG7Bgde0M0zHKJX0pSU14a8myqQ5WEl2YGnQbT7jxOJOBCf1gMTVEFWWLMl7KKU/JURJCPyrc7acYyThz/gDeIlx4F/L1C9euF+2lJZCHrLAdgAom29WZLSmI3/99Pleg==).
> > > > >
> > > > > For my input the right answer doesn't get lost in the noise until you start skipping as many as \~14-15 particles at a time in the all-pairs test, so doing every 10th particle should be relatively robust. The *theoretical* numbers seemed promising, with \~200 integer divisions and \~500 integer mods versus \~1,000 multiplies and \~1,000 adds, but it turns out mods and divs are even slower than I thought on modern hardware.
> > > > >
> > > > > * Counting intersections: \~1.5us
> > > > > * Running 3 simulations: \~0.6us
> > > > >
> > > > > Additionally I think my input is on the lower end of particle counts (330) so the difference will be even greater for a lot of people.
> > > > >
> > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1shf0oj/2018_day_10_in_review_the_stars_align/ofg6knr/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ofg6knr)</sub>
> > > > >
> > > > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Apr 11, 2026, 12:33 UTC
> > > > > >
> > > > > > I cleaned up my code so now it always works regardless of the initial guess. Previously, I used the x-coordinate of the points to calculate the intersection, but y is better because the final range is much smaller, so a better chance that they are close. Still, the intersection time for the first 2 points of my input was 1 off the answer for part 2. The average of all 3 combinations of the first 3 points was exactly right, though. So I used that :) This sped up my solution from 1.9 µs to 1.58 µs with the way I measured that: https://github.com/ednl/adventofcode/blob/main/2018/10.c
> > > > > >
> > > > > > I also tried simply using the first estimate which was 1 off (using y coordinates of points 0 and 1) and that gave 1.67 µs so probably a tiny bit slower. I have 324 points in my input file.
> > > > > >
> > > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1shf0oj/2018_day_10_in_review_the_stars_align/ofk5gaj/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ofk5gaj)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 10, 2026, 10:21 UTC

Part 2 was a freebie once part 1 is solved. Of all the puzzles with grid letter outputs, this was the only one to use a 6x10 font instead of 4x6. I originally solved this in C and just read off the grid, but when I wrote my m4 solution in 2021, I took the time to write an OCR engine to recognize the grid patterns of all characters present in any of the solutions, that other programmers scraped off the megathreads. The bottom of https://hackage.haskell.org/package/advent-of-code-ocr-0.1.2.0/docs/src/Advent.OCR.LetterMap.html was my reference for which letters to expect.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1shf0oj/2018_day_10_in_review_the_stars_align/ofcs3uv/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ofcs3uv)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Apr 11, 2026, 05:44 UTC

My solution was similar:

I took the extremes of all points where abs(vel.y)==1 to get an approximate time location t0, (about 10K in my case), then I tested 12 values around t0

 for t in t0-6..t0+6 {

}

while looking for the smallest Y bounding box, and that gave the answer.

More general than needed, it uses almost half a ms!

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1shf0oj/2018_day_10_in_review_the_stars_align/ofirqos/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ofirqos)</sub>
