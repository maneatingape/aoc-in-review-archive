# \[2017 Day 11\] In Review (Hex Ed)

`Other`

Today we're following directions on an infinite grid again to find a child process.  And although it says it's "unfortunate" that it's a hex grid.  That was far from true for me... I've worked with hex grids quite a bit.

Fore example, I used to play a board game called Hard Vacuum... an alternate WWII space dogfighting with Newtonian physics on a hex grid (it is an example of "stealth in space" as valid for an SF setting).  Part of that was the ships have thrusters on different sides that you can fire at different strengths as part of your turn, and to keep the board sane (in number of pieces and readability), you always reduce the vectors.  If a ship ever has more than 2 thrust vectors in it (and they must be no more than 60 degrees apart), it needs to be fixed.  You get very good at reducing things following the two basic rules... opposite thrust cancels (the 180 rule) and thrust that's 120 degrees apart pair up to the middle (which is to say, if you have a 7 and 5 that are 120 degrees apart, the 7 becomes a 2 and the 5 goes to the spot in between).   And once things are simplified the distance is just the sum of the two.

So that's what I did for part 1... just add all the input into 6 vectors, and then single pass to reduce.  And for part 2, the same approach works... and things even simplify.  You don't need to compare sizes of things because the thing you're adding is always size 1.

But being a hex grid lover, I went and did an alternate version too.  Simply because I thought it would be cool to use cubic coordinates, because I know they have a particularly nice feature for this.   With cubic coordinates for a hex grid, the hexes are represented in 3D (x,y,z) coordinates.  But not all sets of (x,y,z) are valid.   The basic idea is that the three different axis of the hex grid handled by vectors in the planes (x,y,0), (x,0,z) and (0,y,z).  But there is an addition trick to know, and it's that you want the vectors to be of the form (1,-1,0) in some order.  This makes allows us to easily preserve the symmetries of the hex grid, and provides a nice parity preserving property (always good, with Groups like this and with twisty puzzles... Group theory is very much involved under the hood if you look).  All the vectors and any sum of them will have coordinates that sum to zero (that's how you know if an (x,y,z) is valid).  And that means, since there are 3 dimensions, that (with a little induction proof) you can get the distance of a hex from the absolute largest value (or alternatively, sum up the absolute values of all three and divide by 2).

How do you determine what exactly those magic vectors are?  I haven't memorized them, nor do I look them up.  I know the properties I need and derive them.  And the properties are the 180 and 120 rules above to make sure you have the hex grid symmetry.  So I take three adjacent directions (n, ne, se) and I know that the three opposites will just be -1 * those (they have to be inverses and sum to the (0,0,0) identity).  To work out those last three, I assign one (`n`) as (1,-1,0).  Then `n + se == ne` is the key, with zeros in different spots for all three.  That's a simple logic puzzle to solve (not much of one though... it falls out pretty much immediately).

Which gets you a table like this:

    my %Dirs = ('n' => [ 1,-1,0], 'ne' => [ 1,0,-1], 'se' => [0, 1,-1],
                's' => [-1, 1,0], 'sw' => [-1,0, 1], 'nw' => [0,-1, 1]);

And the code ends up just being:

    my @vec = (0,0,0);
    foreach my $step (split( ',', $input )) {
        $vec[$_] += $Dirs{$step}[$_]  foreach (0 .. 2);
        $part2 = max( $part2, max( map {abs} @vec ) );
    }

Hex grids are always fun for me.  I could do this problem in any of a number of other coordinate systems if I wanted.  For people that haven't worked with hexes, that's why this is called Hex Ed.

⇧ **3** ⇩ (80% upvoted) · 💬 **16** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1rqqrv8/2017_day_11_in_review_hex_ed/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1rqqrv8>

---

**💬 Comments** (17 archived; Reddit counted 16) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 11, 2026, 11:37 UTC

I used axial coordinates as explained on https://www.redblobgames.com/grids/hexagons/

And I found a fun way to update them without specifying all six options where four of them have two letters, which is awkward in a switch:

        int d = 0, max = 0;  // last and max distance for part 1, 2
        int q = 0, r = 0;  // axial coordinates
        int c, p = 0;  // current and previous character
        while ((c = fgetc(f)) != EOF) {
            switch (c) {
                case 'n': --r; break;
                case 's': ++r; break;
                case 'w': --q; if (p == 'n') ++r; break;
                case 'e': ++q; if (p == 's') --r; break;
            }
            p = c;
            d = (abs(q) + abs(q + r) + abs(r)) / 2;
            if (d > max)
                max = d;
        }

<sub>⇧ **5** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rqqrv8/2017_day_11_in_review_hex_ed/o9u4ox4/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9u4ox4)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Mar 11, 2026, 23:12 UTC
>
> [u/ednl](https://www.reddit.com/user/ednl/) Thanks! I saw from that link that I reinvented doubled horizontal coordinates. The distance math is a bit more awkward than the very elegant cube coordinates you guys all employ, but otherwise it did work for me and the final running speed also seems to be comparable.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rqqrv8/2017_day_11_in_review_hex_ed/o9xzlaa/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9xzlaa)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Mar 12, 2026, 08:04 UTC
>
> Something about your code bothered me, until I realized that for the compound moves (NE,NW,SE,SW) you are actually doing the distance math twice: First for the N/S part and then for the combination.
>
> It does work because the intermediate move can never result in a value which is larger than the global max!
>
> I intend to combine my perfect 4-op hash with cube coords and a lookup table:
>
> let (dr,dq,ds,len) = DELTA\[hash(input\[i\],input\[i+1\])\]
>
> r+=dr; q+=dq; s+=ds; i+=len;
>
> At this point it is \_very\_ tempting to use some form of 4x16-bit SIMD, if I can figure out a nice method:
>
> It could work to bias the (r,q,s) values by 32768, then mask that bias away while taking the abs?
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rqqrv8/2017_day_11_in_review_hex_ed/oa04uoe/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oa04uoe)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 12, 2026, 08:13 UTC
> >
> > Yes, I knew it was double the work for the 2-letter ones. Worse, it also calculates the distance needlessly for every comma. So I also made a faster version with naughty multichar constants:
> >
> >     for (const char *c = input; *c & 64; ) {
> >         switch (*(const int16_t *)c) {
> >             case ',n':      r--; c += 2; break;
> >             case ',s':      r++; c += 2; break;
> >             case 'en': q++; r--; c += 3; break;
> >             case 'es': q++;      c += 3; break;
> >             case 'wn': q--;      c += 3; break;
> >             case 'ws': q--; r++; c += 3; break;
> >         }
> >         if ((d = dist(q, r)) > max)
> >             max = d;
> >     }
> >
> > (had to make sure to append a comma in case the last entry was 'n' or 's')
> >
> > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rqqrv8/2017_day_11_in_review_hex_ed/oa05ryk/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oa05ryk)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Mar 11, 2026, 12:31 UTC

I really enjoyed this one; it's a perfect example of a problem that becomes trivial once you've got the right types in place. I went with cube co-ordinates and wrapped them behind a value type that has all of the usual operations that you'd expect from a regular Cartesian vector:

        static const map<string, Hex> hexIndices =
        {
            { "n", Hex::North() },
            { "ne", Hex::NorthEast() },
            { "se", Hex::SouthEast() },
            { "s", Hex::South() },
            { "sw", Hex::SouthWest() },
            { "nw", Hex::NorthWest() }
        };
    
        Hex currentPosition;
    
        int64_t answer = 0;
        char* token = strtok(line.data(), ", ");
        while (token)
        {
            currentPosition = currentPosition + hexIndices.at(token);
            token = strtok(nullptr, ", ");
            answer = max(answer, MahattanDistance(currentPosition, Hex{}));
        }

I ended up doing both flat and pointy flavours but haven't had cause to use the pointy variety yet. Fingers crossed for 2026 :)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rqqrv8/2017_day_11_in_review_hex_ed/o9uczok/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9uczok)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 11, 2026, 18:47 UTC
>
> What is flat vs. pointy?
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rqqrv8/2017_day_11_in_review_hex_ed/o9wgp4t/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9wgp4t)</sub>
>
> > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Mar 11, 2026, 18:58 UTC
> >
> > In general you can either orient the hexagons in a grid so they have flat faces north and south (what I'm calling flat) or flat faces east and west (what I'm calling pointy).
> >
> >
> > I decided to do both types at the same time even though this puzzle only uses one of them.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rqqrv8/2017_day_11_in_review_hex_ed/o9wj361/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9wj361)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 11, 2026, 19:01 UTC
> > >
> > > Ah ok yes, I had to tilt my head as well for the flat version in the puzzle.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rqqrv8/2017_day_11_in_review_hex_ed/o9wjtas/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9wjtas)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Mar 11, 2026, 22:28 UTC

Afair, we had another hex puzzle more recently, when we had something like Conways Game of Life implemented on a hex grid?

  
Anyway, it was easy to fix the hash function so that it returns (0..5) for the six combinations:

    fn hash(a:u8, b:u8) -> u8
    {
        return ((a - 0x6e + 1)>>1) + // n=0, s=3
               (((b & 31) + 11 ) >> 4); // e = 1, w = 2
    }

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rqqrv8/2017_day_11_in_review_hex_ed/o9xr8cv/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9xr8cv)</sub>

> **[u/Boojum](https://www.reddit.com/user/Boojum/)** · Mar 12, 2026, 07:52 UTC
>
> You're probably thinking of [2020 Day 24 "Lobby Layout"](https://adventofcode.com/2020/day/24).
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rqqrv8/2017_day_11_in_review_hex_ed/oa03oj3/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oa03oj3)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Mar 12, 2026, 08:22 UTC
> >
> > Yes, Thanks!
> >
> > Afair I used a slightly skewed numbering for the usual 8 neighbors, skipping the first and last, mapping the remainder onto a regular grid. I.e I pretended that the rows above and below were really offset by half a cell.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rqqrv8/2017_day_11_in_review_hex_ed/oa06pja/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oa06pja)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Mar 11, 2026, 22:43 UTC
>
> With that 0..5 hash mapping, my time dropped from 54 to 16.5 us for my fastest benchmark run, so at least in the same ballpark as [u/maneatingape](https://www.reddit.com/user/maneatingape/) :-)
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rqqrv8/2017_day_11_in_review_hex_ed/o9xu2jy/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9xu2jy)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Mar 12, 2026, 07:46 UTC
>
> I wrote a program to search through a lot of 8-bit operations and figured out how to convert "n,", "ne", "nw", "s,", "se", "sw" into 0..5 with the least number of operations (two for each letter). I did it this way because I had already decided to add a sentinel ',' char after the input so that I can always grab the next two bytes:
>
>     fn hash(a:u8, b:u8) -> u8
>     {
>         return ((a - b'm')>>1) + // n=0, s=3
>                ((b - b',') >> 5); // ',' = 0, e = 1, w = 2
>     }
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rqqrv8/2017_day_11_in_review_hex_ed/oa03065/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oa03065)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 13, 2026, 04:07 UTC
> >
> > Neat!
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rqqrv8/2017_day_11_in_review_hex_ed/oa627am/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oa627am)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 12, 2026, 12:37 UTC

Huh. I loaded up my 2017 C solution, where I came up with my own way to solve it (before learning about [redblobgames](https://www.redblobgames.com/grids/hexagons/) excellent summary of different approaches).  I tracked 3 dimensions, then had the distance code try to rotate coordinates 60 degrees (nw,n,ne)=(-ne,nw,n) until all three are positive, at which point n+max(ne,nw) is the correct distance.  Except that now that I'm retesting it, an input file as simple as "n,sw,se" puts it in an infinite loop, when all three coordinates are 120 degrees apart.  Somehow I got lucky that my input file didn't ever hit that case.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rqqrv8/2017_day_11_in_review_hex_ed/oa12ga2/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oa12ga2)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Mar 11, 2026, 21:34 UTC

I took a look at my own code, it seem to remember drawing a hex grid on top of a square grid paper, omitting the cells that did not match the hex pattern, I just had to make sure that all moves would skip those.

I used this mapping from the hex directions to steps in the remapped grid:

    for m in moves {
      let mut
    dx
    :i32 = 0;
      let mut
    dy
    :i32 = 0;
      match m.as_ref() {
        "nw" => (
    dx
    ,
    dy
    ) = (-2,1),
        "n" =>  (
    dx
    ,
    dy
    ) = (0,2),
        "ne" => (
    dx
    ,
    dy
    ) = (2,1),
        "se" => (
    dx
    ,
    dy
    ) = (2,-1),
        "s" =>  (
    dx
    ,
    dy
    ) = (0,-2),
        "sw" => (
    dx
    ,
    dy
    ) = (-2,-1),
        _ => println!("Unknown m:{m}"),
      }

    x
     
    +=
     
    dx
    ;
    y
     
    +=
     
    dy
    ;

    p1
     = xy2dist(
    x
    ,
    y
    );
      if
    p1
     >
    p2
     {
    p2
     =
    p1
    ; }
    }

Looking at the code now I could obviously speed it up a bit, the most tempting would be to convert the direction lookups into a small perfect hash for the 6 combinations of the 4 letters: e=0x65, n=0x6e, s=0x73 and w=0x77

Start with &31 to turn them into 5,14,19,23, shift right 2 to generate 1,3,4,5, then for the pairs add the second letter value twice (that value being 0 for a single-letter code):

nw=13, n=3, ne=5, se=6, s=4, sw=14

So all this ends up with a table of just 12 entries, or 15 if we don't want the -3 offset, with each table entry containing two i8 values.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rqqrv8/2017_day_11_in_review_hex_ed/o9xg2yg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9xg2yg)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Mar 12, 2026, 11:44 UTC

My final (?) code switched to 16-bit deltas and full index + (q,r,s) updates, this was sufficient for rustc/clang to autovectorize a bit, using SSE operations on the deltas and abs():

[https://godbolt.org/z/YbKT7Tcz5](https://godbolt.org/z/YbKT7Tcz5)

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rqqrv8/2017_day_11_in_review_hex_ed/oa0ua8c/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oa0ua8c)</sub>
