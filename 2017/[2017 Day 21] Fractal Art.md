# \[2017 Day 21\] In Review (Fractal Art)

`Other`

Today we find ourselves involved with a program making fractal art.  And way back in high school, I did do a science fair project on using random fractal dithering with scaling of images.  It wasn't particularly great (but it served the purpose of getting me another ticket to nationals... although I didn't have any competition, so any CS project would have worked).

This was involves tiles which can be rotated and flipped.  And one of things you learn in the first couple classes of a Groups course is the [Dihedral groups](https://en.wikipedia.org/wiki/Dihedral_group).  In this case it's the[ one of degree 4 and order 8](https://en.wikipedia.org/wiki/Dihedral_group_of_order_8), which is why some people call it D4 and others D8 (my school was a D8).  The important thing is that there are only 8 symmetries and you only need a single one of the flips.  I used tables against the input strings:

    use constant FLIP_3 => [2, 1, 0, 3, 6, 5, 4, 7, 10, 9, 8];
    use constant ROT_3  => [8, 4, 0, 3, 9, 5, 1, 7, 10, 6, 2];
    
    use constant ROT_2  => [3, 0, 2, 4, 1];

Note the `/`s are still in the string, and so those indexes map to themselves.  Also that for the 2x2 case, we don't actually need the flip here.  I just run the input keys through these covering the symmetries of D8, and fill out the hash table so the actual loop doesn't need to worry about it.

And just brute forcing that with Perl string operations (with counting and printing on every iteration) still only takes 3 seconds on old hardware (and most of that is on the last iteration... the first 17 just fly out).  So at 18 iterations, it's clearly designed to allow brute force (as that was the point where things started to lag).  So I didn't look further at the time.

But there was this old file in the directory:

                             111222333
                   112233    111222333
    111    1122    112233    111222333
    111 => 1122 => 445566 => 444555666
    111    3344    445566    444555666
           3344    778899    444555666
                   778899    777888999
                             777888999
                             777888999

And that reminded me that I was thinking of maybe doing a "Lanternfish" at the time (although that name didn't exist for these problems yet).  I think I may have tried it, and this file was part of revealing the problem with simply doing that (after spotting that stage three here was going wrong), after which I probably reverted to just doing the guaranteed brute force.

At the third stage in this loop, the 6x6 doesn't break into 3x3s like you'd want (making a cycle between non-overlapping 2x2s and 3x3s).  Instead you get 2x2s again and overlaps between your items.  But as [u/blake](https://www.reddit.com/user/blake/) pointed out in [2015's Look-and-Say](https://www.reddit.com/r/adventofcode/comments/1q8vjn0/comment/nysd8mz/) this doesn't have to stop you, you just need to make this a cycle of 2x2 => 3x3 => 4x4 patterns and that problem goes away.  To do that, you need to build the 4x4 rules (taking the results of the 3x3 rules at stage two above, and mapping that to the stage three (a 4x4 pattern made of four 2x2s turns into nine 2x2s).  Once you have this, position doesn't matter as everything now stays separate forever.  And with that, any "Lanternfish" type approach will work very fast to get you 18 iterations (or many more).

Overall a nice puzzle, putting a lot of little things together, but not going so far as to overwhelm.

⇧ **2** ⇩ (75% upvoted) · 💬 **2** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1rzp2ok/2017_day_21_in_review_fractal_art/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1rzp2ok>

---

**💬 Comments** (3 archived; Reddit counted 2) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 21, 2026, 14:12 UTC

My 2017 solution in C just did the brute force (fill out the table of possible expansions using flip/rotations, then 18 iterations of either doing 2x2=>3x3 or 3x3=>4x4 lookups on every point of the current grid, all the way out to a 2187x2187 array). My m4 solution in 2021 indeed used the "lanternfish" style of recurrence relationships to just memoize the expansion of any one 3x3 pattern into a count of its 9 outputs after 3 expansions 3x3=>4x4=>6x6=>9x9, and then applying that code to itself 6 times via sparse vector multiplies, completing in 20ms without ever storing an image grid larger than 6x6.  For example, my input started with the 3x3 pattern that I numbered 56; and its output was 6 copies of pattern 38, 2 copies of 24, and 1 copy of 8.  This expansion matrix is surprisingly small: I only utilized 6 of the 3x3 rows of the input: (for my input, patterns 56, 8, 24, 38, 1, and 43).

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rzp2ok/2017_day_21_in_review_fractal_art/obo34vg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_obo34vg)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Mar 21, 2026, 15:23 UTC

This is going to be a fun one when I eventually get round to doing it on the Pico; I won't be able to be as cavalier with memory as I was with my original solution.

I'm wondering if storing the bit patterns in z-order allows for any accelerated lookup of the subregions. E.g. the 4x4 splits into the 2x2s with consecutive blocks of 4 bits.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rzp2ok/2017_day_21_in_review_fractal_art/obogj5f/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_obogj5f)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jun 4, 2026, 08:40 UTC

Just finished re-visiting this one. On PC Part B went from using \~300Mb and taking \~3.5s down to \~2kb in \~75ms.

I was surprised just how few expansions needed caching. I went with storing 3x3 => 9x9 expansions whenever they were first seen and for my input there were a total of 7 of them. The full solution cache keyed on { pattern, expansions } only needs to store 36 values. You could even do this one with pen and paper!

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rzp2ok/2017_day_21_in_review_fractal_art/opob07e/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opob07e)</sub>
