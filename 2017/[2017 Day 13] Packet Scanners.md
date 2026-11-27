# \[2017 Day 13\] In Review (Packet Scanners)

`Other`

Today we're navigating through a firewall of cyloning scanners.

Part 1 lays some ground work for what's going on... figuring out which scanners would detect you if you started across immediately, leads to working out how the size of the scanner relates to it's cycle length.  As well as how the timing of the arriving at a layer is done.  Because there are always questions on how phases work, that you should be thinking and asking about.  And the description gives a good example to clarify, and makes sure to highlight (although, with the default stylesheet I often miss highlighted text) that it's "as your packet enters it, you are caught", with an additional parenthetical clarification immediately after that "scanner moving onto" doesn't count.  Part 1 gives you a simple way to confirm that you've understood and got things right before moving on.  So this is all good puzzle design here.

For part 2 we get a "how long must you delay?" question.  And as this one goes, it brute forces reasonably fast (because it just calculates scanner position is doesn't simulate).  And my initial solution did that, with a slight optimization... I noticed that the top two lines of my input were the same as the test, so assuming that that might be true of all inputs, I used that to reduce the search space to numbers 2 mod 4.   Jumping by 4, it takes Perl on old hardware 4 seconds.  But I didn't really stop there, I added my third line in to the heuristic to see how much it would do, and it reduced things to 2 mod 8... now it runs in 2 seconds.  Which is plenty good for script and I left it there with a TODO now in the code to fully extend to what I was doing to the rest.

Which I finally got around to now.  And it really wasn't hard to implement (especially with the nice comment I left myself on how).  It's more of a statement to how fast I went through the problems of 2017 and haven't revisited them as much as other years.

It's pretty simple... we're filtering out invalid residues, in the full cycle of the scanners.  And we can take that and inductively build to covering the full list.  If we're valid at a point with a particular modulus and a list of valid residues, we can add another scanner by extending the modulus to the lcm of of the old modulus and its cycle length.  In doing that, when things increase, we get higher copies of the valids (if a number is true 2 mod 8, and things get expanded to mod 24, then 10 and 18 must be considered).   But we also need to toss out any that are invalid by the scanner we're adding (basically the check from part 1).  Which keeps the number of residues in check.

The end results has the modulus going up to just over 29 bits for my input (good sign that this was intended)... with 352 valid residues in that range (so very sparse).  The number of valid residues does go just over 1400 at one point, but quickly comes back down.  The answer, of course, is the lowest valid residue left at the end... which, since I keep things in order, is just the first item in the list.

So, this could a tricky problem for a beginner to do well, but it does allow for brute force.  Removing the heuristic from my initial Perl solution and going 1 at a time still only takes just over 15 seconds on old hardware (simulating all the scanners on each tick, though... that might take a good while).  I don't know if my input is lucky (answer is about 3.9 mil)... this year does seem to have some wild variance in answers at times... and brute force will be most strongly effected.

⇧ **2** ⇩ (75% upvoted) · 💬 **1** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1rsji59/2017_day_13_in_review_packet_scanners/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1rsji59>

---

**💬 Comments** (1 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 13, 2026, 12:10 UTC

Compiled languages are fast - but this problem is not that complicated. Based on my git comments, my initial C solution in 2017 just brute forced every incrementing integer across the entire path until finding a score of 0, completing in 1.05s; I then "optimized" it to short-circuit on the first collision rather than a full score while still checking every integer, completing in 56ms.  It wasn't until I implemented this puzzle in m4 in 2021 that I had to consider the notion of filtering out viable residues to take advantage of the sparseness of the problem, but once that is done, even m4 is able to complete it in under 20ms.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rsji59/2017_day_13_in_review_packet_scanners/oa7mbin/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oa7mbin)</sub>
