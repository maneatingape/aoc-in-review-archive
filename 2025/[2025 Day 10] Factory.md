# \[2025 Day 10\] In Review (Factory)

`Other`

The North Pole must have some very good noise reduction materials and technology, because across the hall from the movie theater is a large factory.  Where we find Elves decorating, but only because none of them can figure out the initialization procedure for the machines.  This is because a Shiba Inu (another Spitz-type breed, which are popular among our many Aunt Sues) ate that part.

The input for this one is 195 lines (for me at least).  These lines have three sections, each with it's own type of brackets.  The first is a light indicator diagram in square brackets (used for part 1).  The second is a bunch of lists of numbers in parentheses, each a button with a list of what it's wired to.  The final section in curly braces are the joltage requirements, which are used for part 2.

Part 1 is essentially a [Lights Out](https://en.wikipedia.org/wiki/Lights_Out_(game)) game (although I associate it with the Merlin).  For this type of problem, the lights toggle (ie XOR) and order doesn't matter... no button will need to be hit more than once, and so the set of buttons that must be pressed will be the minimum number to press.  Even if the problem text tries to suggest otherwise.

So my quick solution for this was just to convert the lights and buttons into binary numbers for XORing:

    $lights = oct( '0b' . reverse join('', map {int($_ eq '#')} split(//, shift @$mach)) );
    ...
    
    $bits |= (1<<$_) foreach (split /,/, $butt);
    push( @button, $bits );

And then just brute force all the bit combinations to find which works (XOR together the buttons for each set bit) with the least set bits:

    for (my $combo = 0; $combo < 2 ** @button; $combo++) {
    ...

That allowed me to see part 2.  Later I redid the search as a faster recursive search. Which is what I also did for the Smalltalk version, and for a dc version:

    sed -e'y/.#(){},/01[][] /' <input | dc -e'[rs.q]sQ[F++q]sX[r]sr[Frx[d;c1r-r:cdF>I]dsIxs.]s^[0d[d;c3RA*+r1+dll>C]dsCxs.lp=Qrdln<Xd;bdl^x_3R1+d3Rd3Rr1+lRx4Rl^x_3RlRxd3Rd3R>rs.]sR?[0[1+d4Rr:bz3<L]dsLxsnrxspxzslc1 0lRxls+ss?z0<M]dsMxlsp'

A really fun part of this was in minimizing the translation with sed to a form dc can understand.  By converting the ASCII art lights to binary digits (although everything is done base 10, so 101 is a hundred and one) and the non-brackets to brackets (and getting rid of the commas).  This made in input a bunch of dc strings (which are `[]` delimited) that I could manipulate on the stack and `x` to extract the contents when needed.  Since dc does not have XOR I need to implement it, and here I do it by having the bits in an array, passing in the button string and using `x` to extract the button's wiring list, and then toggle those values of the array.

For part 2, we pull a level to switch the buttons from manipulating the indicator lights to increasing joltage levels.  Now our goal is to solve a linear system... the buttons describe a matrix A for what button adds to what wires, and we want a vector `x` (number of presses for each button) such that `Ax = j`, where `j` is the target joltage vector.  The optimization requirement of 'minimum' becomes important because many of these problems don't have enough equations to fix all the values, leaving some variables "free".  The parameterization of those variables still needs to fit the solution and be minimal.

So I knew [Gaussian Elimination](https://en.wikipedia.org/wiki/Gaussian_elimination) was an option (as an aside, the "chasing lights" method of solving Lights Out is similar to it).  But first, I attempted to avoid coding that with dynamic tabulation.  Which worked great on the first few in my input.  But then froze.  And so I looked closer at my input and found machines like this puppy:

    [#.....##] (2,4,5,6) (0,1,2,4,5,6) (0,1,2,5,6,7) (0,1,4,5,6) (0,2,5,6) (0,1,2,3,6,7) (0,1,2,3,4,7) (3,7) (0,3,4,5,6,7) {258,230,249,33,60,262,266,225}

So I accepted that this was the "big problem" (day 10 => day 20, so about right) that I was going to have to dig in for... and coded a messy Gaussian Elimination.  For the free variables, I brute forced over them using the joltage requirements as caps (its quick on most of the machines, just a few of the three variable ones take a little while... my input has 9 of those).

In looking again at these problems at the end of October, [this "Halloween" video came up on Youtube, which covers some issues with Gaussian Elimination](https://www.youtube.com/watch?v=T7qQzQsYb_c).  

Of course, afterwards I saw the ["Bifurcation" post](https://www.reddit.com/r/adventofcode/comments/1pk87hl/2025_day_10_part_2_bifurcate_your_way_to_victory/) by [u/tenthmascot](https://www.reddit.com/user/tenthmascot/) , and coded that method (and that post is well known and does a great job already of describing that approach).  Which is much faster.  I coded it as recursion with a memo to do the bifurcation, and noticed that thinking about it the other way as tabulation... it's essentially finding ways to jump over large chunks of table making things manageable.

This was easily the most intensive piece of coding I did in 2025.  I'd been thinking of Gaussian Elimination as an option for problems before but always avoided coding it... this was the one that got me to do it.  That alone isn't too bad, but the addition of the free variables made it quite a bit rougher.

⇧ **4** ⇩ (83% upvoted) · 💬 **12** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1xsf9t5/2025_day_10_in_review_factory/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1xsf9t5>

---

**💬 Comments** (12 archived) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Nov 10, 2026, 08:56 UTC

Hoo-boy, *this* one! My nemesis/obsession for the 2025 puzzles.

I made this one very hard for myself with my "no 3rd party libraries beyond standard" rule. I ended up solving it 3 ways and made posts about each:

1. [\[2025 Day 10 (Part 2)\] Solution without using a 3rd party solver](https://www.reddit.com/r/adventofcode/comments/1pp98cr/2025_day_10_part_2_solution_without_using_a_3rd/) \- using Gaussian elimination with recursion for under-specified systems (my first solution)
2. [\[2025 Day 10 (Part 2)\] Bifurcation search graph](https://www.reddit.com/r/adventofcode/comments/1qb7hi4/2025_day_10_part_2_bifurcation_search_graph/) \- visualisation of the search graph produced by the bifurcation method
3. [\[2025 Day 10 (Part 2)\] All the problems to avoid when writing a Simplex solver](https://www.reddit.com/r/adventofcode/comments/1qmqiac/2025_day_10_part_2_all_the_problems_to_avoid_when/) \- Simplex solver with branch and bound

I can't say that I *enjoyed* it as such, in the same way you don't actually enjoy a walk in the hills when you're going up a steep bit, but it was a really good challenge for me and I'm glad I did it.

For my Pico revisit (which will probably be spring next year at the rate I'm going) there's no question about which method to go with; bifurcation will win hands down.

<sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xsf9t5/2025_day_10_in_review_factory/19sf1z7uferfm/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sf1z7uferfm)</sub>

> **[u/Boojum](https://www.reddit.com/user/Boojum/)** · Nov 10, 2026, 11:38 UTC
>
> a.k.a "Type 2 fun"
>
> <sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xsf9t5/2025_day_10_in_review_factory/19sf978qhdp43/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sf978qhdp43)</sub>

---

**[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Nov 10, 2026, 08:12 UTC

A fun insight is that [Gaussian Elimination](https://en.wikipedia.org/wiki/Gaussian_elimination) or [Hermite Normal Form](https://en.wikipedia.org/wiki/Hermite_normal_form) also works modulo 2 to solve part 1. This speeds things up by reducing the search space from up to to 2¹⁴ to one of 1, 2, 4 or 8 possibilities.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xsf9t5/2025_day_10_in_review_factory/19sf00si3tr37/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sf00si3tr37)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Nov 10, 2026, 12:40 UTC
>
> Your post and the discussion underneath it are also instructive https://www.reddit.com/r/adventofcode/comments/1plzhps/2025_day_10_part_2_pivot_your_way_to_victory/
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xsf9t5/2025_day_10_in_review_factory/19sfbz1fue4pw/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sfbz1fue4pw)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Nov 10, 2026, 11:46 UTC · edited Nov 10, 2026, 11:50 UTC

This one flat-out stumped me on getting the second star. My initial approach was to try and set up some form of an A\* search, but there were just too many intermediate states possible on some of the lines for this to ever complete. It wasn't until the 13th that I gave in and glanced at the bifurcation post for a hint, although that post was well-written enough that I did write my own code solution along those lines without needing to read anyone else's actual code. It still takes the longest runtime of any of my 2025 solutions, around 20 seconds, and part of my delay in getting a final star was debugging an issue where I inadvertently reused the same variable across two nested array walks, corrupting the first by the actions of the second. I have since started writing a Gaussian solver that was much faster at the one- and two-free variable lines, but have not yet completed it for solving the three-free lines. At this point, I may just transcode someone else's Simplex solution just to compare the speed differences.

But one thing I did have fun with (at least for part 1, since I solved that on the 10th) was the Red(dit) One megathread challenge for the day. I ended up writing an alternative solution that used [no digits and no letter e](https://www.reddit.com/r/adventofcode/comments/1plpm09/2025_day_10mfour_a_solution_without_digits_or/) (a rather difficult task since m4 macros generally need to refer to $1, $2, and so on for positional parameters), by heavily abusing sysval() for 0 and incr() for adding 1 anywhere the original solution used digits. Eric even tweaked the "Upping the Ante" post flair to also match "Bar Raising" when he saw my level of ridiculousness. It's only in hindsight that I realize I could have named it dayfourplussix instead of daytwobyfourplustwo.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xsf9t5/2025_day_10_in_review_factory/19sf9k3teyt0l/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sf9k3teyt0l)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Nov 10, 2026, 14:43 UTC
>
> Turns out I did have a memoized bifurcation solution kicking around in a private repo, so I resurrected that for a quick test: \~7ms, same as the Simplex solver. The bifurcation solution was there as a reference implementation to cross-check correctness and has been written pretty inefficiently, so there's definitely scope to more than halve that time, whereas the Simplex solver has already had a pass minimising data structures and copying.
>
> That's probably the best apples-to-apples comparison for the relative performance (same language, same libraries, same PC, same programmer), but you'll I'm sure know that [u/maneatingape](https://www.reddit.com/user/maneatingape/)'s solution uses Gaussian elimination and his is significantly faster than mine.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xsf9t5/2025_day_10_in_review_factory/19sfhh0woyf6r/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sfhh0woyf6r)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Nov 10, 2026, 13:04 UTC
>
> As a very rough reference time-wise, my Gaussian solver takes \~13ms for part 2 and my Simplex + branch and bound solver takes \~7ms. It's possible I've just written an inefficient Gaussian solver though!
>
> I don't have a memoized bifurcation solution handy to compare that, but I might have some time to take a look tonight.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xsf9t5/2025_day_10_in_review_factory/19sfd2myuazqc/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sfd2myuazqc)</sub>

---

**[u/Boojum](https://www.reddit.com/user/Boojum/)** · Nov 10, 2026, 08:20 UTC

I'll admit that this was a night where I gave in and just used Z3 for Part 2.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xsf9t5/2025_day_10_in_review_factory/19sf0dyq6lu1v/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sf0dyq6lu1v)</sub>

> **[u/jeffstyr](https://www.reddit.com/user/jeffstyr/)** · Nov 10, 2026, 15:53 UTC
>
> I’ve never used Z3 but I’ve been curious and wanted to ask: is there a good overview of how to use it (in particular, some non-language-specific explanation of the overall idea of what it does, and how to encode problems to hand to it)?
>
> I’ve looked into it a couple of times but not found anything that started at the beginning, rather than just diving into examples.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xsf9t5/2025_day_10_in_review_factory/19sfklljknxic/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sfklljknxic)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Nov 10, 2026, 12:34 UTC

This, along with day12 (still to come...) was my hardest solves in 2025. I ended up with a recursive memoizing solve\_recurse() function, working with bitmaps, and it was still horribly slow. The Perl version needed a printout for every input line just to see that something was happening!

As usual, there were just a few "bad" inputs that took orders of magnitude more time than most of the rest.

I looked at reducing the search space with a partial Gaussian elimination but when the version above gave me my second star after 25 seconds I was happy to just claim it.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xsf9t5/2025_day_10_in_review_factory/19sfbq8t6qoo4/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sfbq8t6qoo4)</sub>

---

**[u/TheZigerionScammer](https://www.reddit.com/user/TheZigerionScammer/)** · Nov 10, 2026, 15:03 UTC

For Part 1 I implemented a fairly simple BFS. It was the first thing I thought of and easy to code, I hadn't considered that each button could only be pressed once but the BFS would detect duplicate states. Worked perfectly.

For Part 2 I broke for the first time since 2022 and had to look up a solution. My initial attempt was basically to brute force it but to optimize it as much as possible. First it would sort the buttons based on how many lights they each flipped (buttons with more lights going first) then calculate the max number of times you could press that button without going over the limit, then simulate pressing that button the max number of times subtract the joltages, then move on to the next biggest button, etc recursively until a solution was found. The assumption was that if you want to minimize the number of buttons pressed, then you'd want to press the buttons with more lights attached more often than buttons with fewer lights attached. The logic was sound and it worked for every line in the input that had fewer than 10 buttons, it struggled with any line with 10 or 11 buttons, and you could forget about it if it had more than that. After a day of trying to optimize it further to break the most complex lines in the input I broke, found the bifurcation post, coded that into my program, and got the answer finally.

Eric has been known to use the Part 1 of the problem to guide us to finding the solution for Part 2, and I think the bifurcation solution is what Eric was trying to lead us to discovering with the Part 1 to this problem. I doubt the intended solution was for everyone to learn Gaussian elimination lol.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xsf9t5/2025_day_10_in_review_factory/19sfid8c9im3m/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sfid8c9im3m)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Nov 10, 2026, 18:30 UTC
>
> Guassian Elimination would be the "easy" way, just not the smart solution.  Anyone that's done a course in linear algebra has learned you can remove cruft from a system of equations by putting it in a matrix, at which point it's just a cleaner abstraction.  Given any line of this input, it's not hard to do by hand... it's very systematic to remove and isolate variables from the equations/rows (the trick to keeping it nice is in the pivoting, which is an extra thing to consider that you might not do when coding it and get into problems like the video shows).  
>
> Then the free variables and the minimize condition come in... and it becomes like Simplex, but I didn't remember the details for that off the top of my head (I do know where it is in my 3rd year linear programming textbook).  So I just made the simple approach work with brute force... which the problem keeps at a reasonable level (thus my impression that this was the "easy approach", for people that didn't want to use things like Z3 solvers).
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xsf9t5/2025_day_10_in_review_factory/19sfrm5l2t940/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sfrm5l2t940)</sub>
