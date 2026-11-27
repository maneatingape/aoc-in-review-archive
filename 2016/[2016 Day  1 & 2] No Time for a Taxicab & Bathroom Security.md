# \[2016 day 1&2\] In Review (No Time for a Taxicab & Bathroom Security)

`Other`

And so we move onto year 2 (2016).  In this year, we get the revelation that the North Pole has a rivalry with the Easter Bunny.  Who has stolen the stars needed to regulate the clock on Santa's sleigh.  And so we'll be doing a heist to get them back.

The first two days are both 2D grid pathing problems, but the first is unbounded with relative directions, and the second is bounded with absolute directions.

For day 1, we're given directions to find the Easter Bunny HQ in the city.  As the title alludes to... this is a taxicab geometry and will use that for the distances for the solutions.  Part 1 is just finding the end, part 2, is the first crossing.  The unbounded nature and the having to find the second time we reach a coordinate suggest set/hash/dictionary type approaches.  Of course, you don't actually need to use grids at all here... part 1 just needs to calculate the end point, and part 2 can be done as intersection of the lines.  But for a simple solution that's going to work first time for part 2... step-by-step is pretty solid.  And so looking at my solution to this one, I see that I went for a "best of both worlds".  Basically, until part 2 is found, we do step-by-step and check the hash... once it has, we finish up with jump movement.  So if the puzzle was much larger, we might actually get away with it (providing the cross is early enough).  If the problem was huge, then line intersections it is.

As for relative movement, if I have a list of directions for the problem anyways, I'll often just put them in rotational order and then I can +/-1 modulo the number of directions.  It's simple, and works with any geometry... like a hexgrid (and I could even easily change the coordinate system).  If you're using complex numbers for coordinates... rotation by 90° is multiplication by `i`.  Then there's also the `(x,y) = (-y,x)` method... which is just what you get from multiplication with the rotation matrix:

    [ cos(90°)  -sin(90°) ]  => [ 0 -1 ]*[x] = [-y]
    [ sin(90°)   cos(90°) ]     [ 1  0 ] [y]   [ x]

But since we're always turning and changing axis, there are other things can also be done.  For dc, what I did was this (transforming L moves to negatives):

    tr "LR," "_ \n" <input | dc -e'0d1?[dd*vd3R/3R*d3R*3R+_3Rr_1*r?z3<M]dsMx*d*vrd*v+p'

The pseudocode would sort of be like this:

    - face = 1
    - foreach move
        - (x, y) = (-y, x + move * face)
        - face *= sign(move)

dc is an concatenative stack language, so swapping the order of x and y is just stack management.  The facing here "face" is the representative of which way you're coming in (1 or -1), and adjusts the move appropriately on the current axis.  

For day 2, we need to use the bathroom, and it requires keypad access codes.  Keypads will always be fun, right?  Being bounded, especially the irregular pattern for part 2, suggests using a sentinel system.  Which I've discussed before (lots of ways... you can add then to edges, use a table with a default value, exceptions for wandering off the table, etc).  One thing I did notice about this one, is that the keypad doesn't have a 0 key... probably to make things a bit easier (its good for a sentinel, and won't clash with sentinel checks (ie you won't have to worry about 0 as a key versus 0 as null/nil/false/undefined)).  For absolute movement, I just use a lookup table of letter to its direction.  Then it's just some sort of try-catch approach... try the move, catch when it's invalid (hits sentinel) and back out.

And so we see that the first couple problems of year 2 are setting a more refined tone that year one.  Which is to be expected... this year has the advantage of being designed with feedback from the audience.  It is interesting to see grid problems up front instead of a simple number or string problem, but those come next.

⇧ **5** ⇩ (78% upvoted) · 💬 **2** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1qsousl/2016_day_12_in_review_no_time_for_a_taxicab/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1qsousl>

---

**💬 Comments** (2 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 2, 2026, 13:24 UTC

Huh. While revisiting my code for day 1 to see if I could speed it up, I noticed a typo that has been in there for years, which did not affect my stars, but would have gotten the wrong result on another input where the first intersection was found while heading south (using copy-and-paste to write similar code between four directions requires vigilance).  I do see that for my m4 solution I went with line intersections even for part 1, because of memory constraints (less memory to store a list of line segments than to hash every single point visited), but agree that this problem is small enough that hashing every point is going to be nice and easy.

Day 2 mentions D as both a direction in the input file and a button in part 2 - I found it easier to write my button code in lower case and keep directions in upper case to tell the two usages apart.  Thankfully, as far as I can tell, EVERY one of Eric's puzzles that includes letters in the expected output accepts case-insensitive entries.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qsousl/2016_day_12_in_review_no_time_for_a_taxicab/o35g7r6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o35g7r6)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Feb 2, 2026, 15:38 UTC
>
> When defining the pad from the puzzle description as an array in my code, I translated the numbers and letters as hexadecimal values, so from 1 to 13. I collected and printed the code for part 2 essentially like so:
>
>     if (ch == '\n')  // newline
>         p2 = p2 * 16 + pad[y][x];  // shift in new keypad value
>
> and printed the result like so with capital letters:
>
>     printf("%X\n", p2);
>
> C was helpful for a change :)
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qsousl/2016_day_12_in_review_no_time_for_a_taxicab/o365mmu/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o365mmu)</sub>
