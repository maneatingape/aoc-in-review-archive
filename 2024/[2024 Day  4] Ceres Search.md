# \[2024 Day 4\] In Review (Ceres Search)

`Other`

Next stop is the Ceres monitoring station, where instead of shooting asteroids, we're asked to help with a word search.  In this case it's to find all occurrences of XMAS in an 140x140 grid.  For part 2, we find out that we misunderstood the instructions, and want all the X-MASes (MAS that form an X).

For part 1, I didn't do anything fancy. I coded the standard word search algorithm of scan for the first letter, than scan outward from there to see if there are any matches.  You do need to check them all, an X can start multiple XMAS in different directions... as the description says, "overlapping other words" is fine (one of my Xs has 5).

For part 2, I got a little bit fancier.  I scanned looking for As (the middle of the X).  Then grab the corners and check that the ones opposite are different (and M or S).  Which is an XOR thing, and so:

    my @Grid = map { chomp; y/MS/01/; [split(//), '~'] } <>;

    ...

    for (my $y = 0; $y < $#Grid; $y++) {
        SQUARE:
        for (my $x = 0; $x < $#Grid; $x++) {
            my $coord = V($y,$x);
            next SQUARE if (&grid_at($coord) ne 'A');

            my @corners = map {int} grep {/[01]/} map {&grid_at($coord + $_)} @Diag;
            next SQUARE if (@corners < 4);

            $part2 += ($corners[0] ^ $corners[1]) & ($corners[2] ^ $corners[3]);
        }
    }

Using the Vector module again.  What I do is translate M and S into 0 and 1 when reading in the grid.  When I get an A, I grab the diagonal corners that are 0 or 1, if I get a full set of four, I apply XOR to test that we have proper MAS/SAM and not SAS/MAM.  The implementation is a bit hacked together, but it expressed the basic idea I had of using XOR (call it Art).  My Smalltalk solution just did the testing with the letters:

    part1 := ((grid selectPoints: [:chr | chr == $X])
                    collect: [:pt |
                        TextGrid dirs count: [:d |
                            (1 to: 3) conform: [:i | (grid at: (d * i + pt)) == ('MAS' at: i)]
                        ].
                    ]
             ) sum.

    part2 := (grid selectPoints: [:chr | chr == $A])
                   count: [:pt |
                       corners := TextGrid diags collect: [:d | grid at: pt + d].

                       (corners conform: [:c | (c == $M) or: [c == $S]])
                         & (corners first  ~= corners fourth)
                         & (corners second ~= corners third)
                   ].

Of course dc doesn't have bitwise operators like XOR, so I needed to do something else to keep the streak up (in 2024, in the first 14 days, I did dc solutions for at least one part... except for day 12).  And that came from converting the entire grid into numbers (1-4) so that dc could understand it (as 140-digit bignums).  The M and S are 2 and 4 respectively, so the test is to multiply opposite corners and see if it's 8 (because that's unique, except for symmetry, and backwards is find in word search).

    tr 'XMAS' '1234' <input | dc -e'?dZdsn2+r[[A~3Rd3Rr:g1+rd0<?]ds?x1++?z1<L]dsLx[q]sQ[r2[_3Rrd3R+d;g4Rd3R!=Q1+d5>+]ds+x5/ls+ss+s.]sD[d_1lDxd1lDx2[dln+d_1*4Rd3RlDxd3RlDxr1-d_1<I]dsIxs.]sS[d;g1=S1-d0<M]dsMxlsp'

    tr 'XMAS' '1234' <input | dc -e'?dZdsn2+r[[A~3Rd3Rr:g1+rd0<?]ds?x1++?z1<L]dsLx[ls1+ss]sP[dln-;grdln+;g3R*8=P]s/[dln2+-;grdln2++;g3R*8=/]s\[d;g3=\1-d0<M]dsMxlsp'

And so, this will be my last post for a while.  I still don't know when I'll be able to do daily posts...  [u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/) has offered to do the next few days, so we'll at least have continuity for a while longer (and day 5 was pretty fun day with its "topological" sort).

⇧ **5** ⇩ (100% upvoted) · 💬 **6** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1wx3foy/2024_day_4_in_review_ceres_search/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1wx3foy>

---

**💬 Comments** (8 archived; Reddit counted 6) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Oct 4, 2026, 07:32 UTC

I'm at an age where I appreciate a good dad joke, and the part 2 pun for this one was absolute top tier. A proper groaner, no notes.

Solution-wise the early days are still very much in the realm of being able to throw CPU cycles at a problem to save programmer time, so I popped just the horizontal and vertical offsets into a table and rotated the whole search grid 4 times for part 1. Using the same technique part 2 comes out even smaller because there's only one offset pattern to encode.

<sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wx3foy/2024_day_4_in_review_ceres_search/pdrk56h/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pdrk56h)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 4, 2026, 08:26 UTC

I think this was a good puzzle because the concept is so clear, familiar and understandable, and there are lots of ways to get to the solution. The difficulty seems mostly in the implementation, so for me this was another valuable lesson in applying the KISS-principle. Yesterday I violated that by moving from a 2D-grid with easy & clear indexing to a 1D-array with borders, where I defined the offsets for 6 of the 8 directions:

    #define F (COLS - 1)  // index offset direction NE / SW = "Fwd slash"
    #define V (COLS)      // index offset direction N  / S  = "Vertical"
    #define B (COLS + 1)  // index offset direction NW / SE = "Backslash"

But the loop is still as simple as possible:

    int sum = 0;
    for (int i = BEG; i < END; ++i)
        if (g[i] == 'X') {
            sum += g[i+F] == 'M' && g[i+F*2] == 'A' && g[i+F*3] == 'S';
            sum += g[i-F] == 'M' && g[i-F*2] == 'A' && g[i-F*3] == 'S';
            // etc., one more sum for every other of the 8 directions
        }

For part 2 I did not translate the input in any way, I just add all four corners and see if it that is equal to 2x M plus 2x S. And also check that one pair of corners isn't identical (so the other pair will be different as well):

    #define X (('M' + 'S') * 2)  // X-MAS corner values for part 2
    for (int i = BEG + B; i < END - B; ++i)
        if (g[i] == 'A')
            sum += g[i-B] + g[i-F] + g[i+F] + g[i+B] == X
                && g[i-B] != g[i+B];

Turns out it was a little faster to keep the loops separate because the second one avoids the outer rim. All-in-all, this made it much faster than [/u/maneatingape](https://www.reddit.com/user/maneatingape/) 's [77 µs on an M3](https://github.com/maneatingape/advent-of-code-rust#2024): M4 18 µs, M1 34 µs, Pi5 177 µs. [Source code in C](https://github.com/ednl/adventofcode/blob/main/2024/04.c)

(Important difference might be the parsing step which I completely avoid by directly reading the file into the array without any translations or border defining. Not quite sure how that's treated in the Rust version.)

<sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wx3foy/2024_day_4_in_review_ceres_search/pdrr3d7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pdrr3d7)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 4, 2026, 15:07 UTC
>
> That's sneaky!
>
> You are effectively betting that no input will have any other random characters that would add up to the same X sum, but as long as AMSX & newline are the only alternatives, then you'll be fine.
>
> I do read the input into a string, then during the times execution I first determine the line length, then I fill a buffer with that many guard chars (anything except AMSX, I picked '\*' but newline would have been equally fine), then a memcpy() of the input, followed by another copy of the guard. This overhead should be a very small part of my total execution time.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wx3foy/2024_day_4_in_review_ceres_search/pdtk5n8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pdtk5n8)</sub>

> **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Oct 17, 2026, 20:41 UTC
>
> Thanks, this inspired [a similar approach](https://github.com/maneatingape/advent-of-code-rust/blob/main/src/year2024/day04.rs) using Rust's iterators. Decent timings at 14µs on an M2, because Rust can elide the runtime bounds checks and auto-vectorize.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wx3foy/2024_day_4_in_review_ceres_search/phdgmip/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phdgmip)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 18, 2026, 03:24 UTC
> >
> > That's great, thanks for the mention. I guess I should dive into vectorization, why it will or won't be applied, e.g. https://llvm.org/docs/Vectorizers.html#diagnostics
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wx3foy/2024_day_4_in_review_ceres_search/phfhtio/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phfhtio)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 4, 2026, 05:56 UTC

(This was originally intended as a post, but I'll just reply to [u/musifter](https://www.reddit.com/user/musifter/) 's post instead!)

This one I originally brute forced in Perl, by loading the input into an array of lines, with a guard line ('\*' x width) and the same guard character before and after every line.  
  
Part1 processing iterated over all the lines, then for each line I looked for 'X' chars with substr(), it would have been much faster to at least use index() instead.  
  
For each 'X', check all 8 directions with a bunch of substr() operations to extract and compare single letters against the 'M', 'A' and 'S' targets.  
  
Part2 did the same, only now I looked for the central 'A' char and tested forward/backward diagonals. This code needed 27 ms, so still not horribly slow.  
  
For Rust I knew I needed to be faster, so I did both parts in a single scan, after first padding the input with guard lines before and after, then I treated this as a linear buffer, pre-calculating the left/right/up/down/upleft/upright/downleft & downright offsets.  
  
Since both parts needed 'A' chars, I used that as my anchor: For each 'A' look along both diagonals, if found add the test for a preceeding 'X' to increment part1.  
  
If both diagonals were found, increment part2:   
  
if board\[p\] == b'A' {  
// Diagonals: dnrt, dnlt, uprt, uplt  
let mut fslash = false;  
let mut bslash = false;  
if board\[p+uplt\] == b'M' && board\[p+dnrt\] == b'S'{  
//drt = 1;  
fslash = true;  
if board\[p+uplt+uplt\] == b'X' {  
part1 += 1;  
}  
}  
if board\[p+uprt\] == b'M' && board\[p+dnlt\] == b'S'{  
//dlt = 1;  
bslash = true;  
if board\[p+uprt+uprt\] == b'X' {  
part1 += 1;  
}  
}  
...  
part2 += (fslash & bslash) as i32; //(drt | ult) & (dlt | urt);  
// Try 4 remaining directions  
for dir in \[up, dn, lt, rt\].iter() {  
if board\[p+dir\] == b'M' && board\[p+dir+dir\] == b'X'  && board\[p-dir\] == b'S' {  
part1 += 1;  
}  
}  
  
  
I have one remaining issue at this point: It is only half as fast as 's solution, which is a bit of a mystery.  
I expected the compiler to notice that the diagonals are loaded twice, and the same for the horizontal/vertical directions, maybe I can gain something here?  
  
EDIT: I tried to preload the surrounding characters and that gained me almost 30 us, from 155 to 127. I still have 53 us down to his 74 reference.   
When I run cargo bench year2024::day04, his code needs 94 us on my Intel machine, but that still leaves me with 33 us to find...

I will try your idea to remap 'M' & 'S' to 0/1 and XOR them, I'm thinking about doing that while scanning for and noting the offset to all 'A's, combined with adding guards!

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wx3foy/2024_day_4_in_review_ceres_search/pdr7wvo/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pdr7wvo)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Oct 4, 2026, 12:51 UTC

This one was another interesting m4 golf. I ended up with a runtime of 4m8s due to running 32k iterations (instead of the minimum needed 19740) just because 8\*\*5 is one byte shorter to type, and every iteration is parsing the entire grid for each call to \_(). 260 bytes:

    define(_,`ifelse($#,1,`eval($1)',$1$3,!0,`) _(',$1,!,`_(1,$@)_(
    141,$@)_(142,$@)_(140,$@)_(!,$2,_($3-1))_(142,$@,.)*_(140,$@+2,
    .)',$4,....,,$2,!,`+!!~index(-XMAS-SAMX-.MAS-.SAM-,-$5_($4,$1,$3,
    $5)-)',`substr($3,_($1),1)`'_($2+$@.)')')_(_(!,@include(I),8**5))

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wx3foy/2024_day_4_in_review_ceres_search/pdss0dj/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pdss0dj)</sub>

---

**[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Oct 4, 2026, 11:05 UTC

While packing this morning, the thought occurred to me that if I did part 1 backwards, I could detect the MASes.  And with that, I could increment a hash table at the coordinate of the A (if the direction is diagonal), and then count the number of 2s as values in the hash.  Thus getting a nicely combined solution.

Basically, when scanning, I find an S and look for SMAX, and then:

    $mas{$coord + $Dirs[$d]}++  if ($i >= 3 and $d > 3);

Where i is the length we matched (so a MAS is both SAM and SAMX), and the diagonals are at the end of the Dirs array.  That makes getting part 2 into:

    say "Part 2: ", scalar grep {$_ == 2} values %mas;

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wx3foy/2024_day_4_in_review_ceres_search/pdsbjqr/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pdsbjqr)</sub>
