# \[2025 Day 7\] In Review (Laboratories)

`Other`

Exiting the trash compactor, we find ourselves in the research wing.  Where we discover that they are working on teleportation.  Throwing caution to the wind we decide to try it out... and are lucky that when we rematerialize that the it's only the teleporter that's leaking magic smoke.  Since this room has no doors, we'll need to fix it to get out.

The input for this one is a grid of 142 lines of 141 characters.  The key points are the `S` in the middle of the top row, and splitters (`^`) every other row after that.  Since splitters only split the tachyon beam into two that are on the immediate left and right sides, these fan out in a triangle.  Not all splitters in the triangle are present however... and this leads to part 1.

We're asked for how many times the tachyon beam split.  Looking at the example now, I see that the ASCII art is a bit noisy so it took a while for me to figure out that one of them got missed (I counted them) and which one it was.  Some people could have been confused about what to do here.  Back in 2025 it's very likely I didn't think much about the example though... as for getting a quick answer, I just did the thing:

    while (my $row = shift @input) {
        my @splitters = indexes { $_ eq '^' } @$row;
        next if (!@splitters);

        my @splits = grep { exists $beams{$_} } @splitters;
        $part1 += @splits;

        foreach my $split (@splits) {
            delete $beams{$split};
            $beams{$split-1}++;
            $beams{$split+1}++;
        }
    }

The beams are tracked in a hash (used as a set).  If I get a line with splitters, grep out the ones with beams.  Add those to part1, and split them (as the instructions say, the old beam is stopped and the new beams start).

Having finished part 1, part 2 reveals that this is a quantum tachyon manifold... where a single tachyon is sent through, and takes both paths at splitters, by creating separate timelines.  And so now we're tasked with working out the number of timelines that this single tachyon ends up on.

Which is going to be something huge... and so this problem is about dynamic programming.  The task is leaf counting on a binary tree, and so recursion with memoization was my first go to (I also skipped the non-splitter lines when reading):

    sub recurse {
        my ($loc, $depth) = @_;
        state %memo;

        return (1) if ($depth == @split_table);

        $memo{$loc,$depth} //= do {
            if ($split_table[$depth]{$loc}) {
                &recurse( $loc - 1, $depth + 1 ) + &recurse( $loc + 1, $depth + 1 );
            } else {
                &recurse( $loc, $depth + 1 );
            }
        }
    }

This could also be done without the `do` block using a `?:` trinary operator, but I felt that was getting a bit too dense.

Of course, you can also work from the top down (like in part 1) using tabulation.  Which is how I initially thought of my Smalltalk:

    beams := Bag with: start.
    table do: [:row |
        beams keysAndValuesDo: [:beam :num |
            (row includes: beam) ifTrue: [
                part1 := part1 + 1.
                beams removeAllOccurrences: beam;
                      add: beam + 1 withOccurrences: num;
                      add: beam - 1 withOccurrences: num.
            ]
        ]
    ].

Which uses a Bag (with #keysAndValuesDo: and #removeAllOccurrences: extensions, which hide some tinkering with the underlying Dictionary) to store the state of the current line... and so looking at it now, I first saw Lanternfish.  At each level we're just moving all stuff in a state to that state's products.  I also see that I could have just done this for Perl with minor adjustments to its part 1 (it was still my second fastest part 2 of the year, not counting day 12). 

I also used tabulation or my dc solution:

    perl -pe'print pos()." "while(m/[S^]/g);$_="\n"' <input | grep -v '^$' | dc -e'[lp1+spd1+d;tln+r:td1-d;tln+r:t0r:t0]sB?1r:t?[[d;tdsn0<Bs.z0<L]dsLx?z0<M]dsMxlpp0*F0[d;t3R+r1-d0<L]dsLx+p'

This is using the v1.4.1 `?` functionality to parse the lines one at a time in order.  The Perl is just a quick dirty thing to turn the lines into just a list of splitter indices.  I had already done grid parsing in dc this year, so I let myself have that preprocessing.

I'm sure there are other creative ways to do this one... like other Lanternfish approaches.  And the very nature of this problem screams Pascal's Triangle (but with pieces missing), so there's probably a way to turn the input into an expression involving binomial coefficients.

This is a bit more advanced than the earlier stuff, because it involves dynamic programming and the structure is a binary tree with parts missing.  Still I think this qualifies as a decent beginner exercise for it.  It's not the most complicated table to build or recursive function to write (leaf counting one of the basics).

⇧ **4** ⇩ (70% upvoted) · 💬 **7** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1xpzrju/2025_day_7_in_review_laboratories/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1xpzrju>

---

**💬 Comments** (7 archived) · Sort by: **Top**

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Nov 7, 2026, 09:36 UTC

My initial Perl used hashes to remember which colums had a beam going down them, unlike you I did not remove anything, instead I alternated between two hashes for current and next line. I did notice that my solution was a bit lower than the count of '\^' splitter chars, so I knew that some of them had to be hiding underneath other splitters.

  
Later on I considered removing those during part1, this would have been in preparation for a final rewrite of part2.

Initially Rust was once again a pure port, including multiple FxHashMap faster than default hash maps, but it was still quite slow:

First rewrite was to replace the two part1 hashes with simple byte arrays, plus a (left, right) pair that tracked how far out the triangle had reached up to that point, this got rid of almost half my runtime.

Next was part2 where I did more of the same, replacing the memoization hash with a simple array, keyed by (line\*150+pos): (Notice that I skip all the odd lines since those are all blank)

    fn ways(line:usize, pos:usize, lines:&Vec<&str>, cache:&mut Vec<u64>) -> u64
    {
        if line+line >= lines.len() { return 1;}
        let key = line*150+pos;
        if cache[key] != 0 { return cache[key]; }
    
        let bytes = lines[line+line].as_bytes();
        if bytes[pos] == b'^' {
            let w = ways(line+1,pos-1, lines, cache) + ways(line+1,pos+1, lines, cache);
            cache[key] = w;
            return w;
        }
        let w = ways(line+1,pos, lines, cache);
        cache[key] = w;
        w
    }

I did those last steps yesterday, dropping my time from 240 to 16 us which is reasonably fast but still leaves about 3 x on the table compared to the usual suspects, Ape and [u/ednl](https://www.reddit.com/user/ednl/).

I have two more obvious ideas:

a) Use a bitmap representation of the active beams and use that to sweep past the grid in part1, in order to only count active splitters. Alternatively, a SIMD representation, but that makes sideways shifts more complicated...

b) Instead of recursive memoization for part2, fill up the cache from the bottom, starting with a 1 in all columns, then discard the reverse beams that hit the underside of a splitter, instead taking the sum of the counts from either side. This would also work with just two alternating counting arrays, while the active left..right extent could be used to speed up the horizontal traversal as we go up the triangle.

Any other tricks I'm still missing?

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xpzrju/2025_day_7_in_review_laboratories/19s9r3q0vaa03/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s9r3q0vaa03)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Nov 7, 2026, 10:12 UTC · edited Nov 7, 2026, 10:50 UTC
>
> Part 2 can be done with a line sweep from top to bottom as well (https://github.com/codewhippet/AdventOfCodeWhippet-Public/blob/main/AoC2025/Puzzle07.cpp), so you can probably do part 1 and 2 at the same time.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xpzrju/2025_day_7_in_review_laboratories/19s9sosx76vj4/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s9sosx76vj4)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Nov 7, 2026, 10:32 UTC
> >
> > Ha, yes, see my other reply which I was still writing while gathering links, and coffee.
> >
> > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xpzrju/2025_day_7_in_review_laboratories/19s9tkudp8so4/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s9tkudp8so4)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Nov 7, 2026, 10:29 UTC

What we have here is a https://en.wikipedia.org/wiki/Galton_board also called bean board which may be how this puzzle was born: "What if it's a beaM?" There are indeed lots of publications around modified Galton boards where some pegs, or splitters, are missing: https://www.google.com/search?q=galton+board+missing+pegs+mathematical+theory but it even has practical implications: https://www.researchgate.net/publication/344780372_A_nano-magnetic_Galton_board

I landed on the same concept as your Smalltalk:

    u32 col = HALF, end = HALF + 1;                  // start/stop columns of Pascal's triangle
    for (u32 i = 2; i < N; col--, end++, i += 2)     // peg row on grid (N=141=last valid index empty line)
        for (u32 j = col; j < end; j += 2)           // only look at triangle, not whole square
            if (grid[i][j] == SPLIT && galton[j]) {  // splitter and beam in this column?
                splits++;                            // part 1: beam has hit a splitter
                galton[j - 1] += galton[j];          // (may already have value)
                galton[j + 1] += galton[j];          // (may already have value)
                galton[j] = 0;                       // peg shadow
            }

where part 2 is the sum of the `galton[]` array. I made a note that bottom-up for part 2 is simpler "and faster" but you can't integrate part 1 with it. I'm not sure about faster now, theoretically yes but I think the difference is minimal:

    for (int i = 0; i < N; ++i)
        galton[i] = 1;
    for (int i = N - 1, col = 1, end = N - 1; i > 0; col++, end--, i -= 2)
        for (int j = col; j < end; j += 2)
            if (grid[i][j] == SPLIT)
                galton[j] = galton[j - 1] + galton[j + 1];
    // Part 2 result is in galton[HALF]

In the first version there's an extra condition (but probably always true) and a reset of the peg shadow (but already read so available in cache) and the nested loops can't be vectorized in either form. Runs in 1.87 µs on an M4, 2.41 µs on an M1, 4.31 µs on a Pi5. Exact same algorithm as Maneatingape so the difference (5 µs on an M3) is parsing vs. hardcoding the input file dimensions.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xpzrju/2025_day_7_in_review_laboratories/19s9tgksgi691/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s9tgksgi691)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Nov 7, 2026, 16:59 UTC
>
> Since I'm doing the recursive memoization top down for part2, I integrated the part1 counting into it, that made it a couple of microseconds faster, but still far from what you are getting with the (b) idea I had about going bottom up while accumulating.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xpzrju/2025_day_7_in_review_laboratories/19saave6yiqe9/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19saave6yiqe9)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Nov 7, 2026, 17:23 UTC
> >
> > I clarified in an edit: I'm not using that second, bottom-up version, because I couldn't integrate part 1 into it. So even if it is a LITTLE faster for part 2 alone; combined it isn't.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xpzrju/2025_day_7_in_review_laboratories/19sabxk8lirdv/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sabxk8lirdv)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Nov 7, 2026, 12:07 UTC · edited Nov 7, 2026, 12:33 UTC

With a top down accumulation and a single row of storage, it was easy to compute both parts in a single pass over the input. The hardest part of my golf was cramming in 64-bit math on top of 32-bit primitives (tracking a high and low half for each position in the row). I got it down to 373 bytes and 210ms runtime for my golf; my non-golf version goes even faster under 50ms.

    define(d,$0efine($@))d(e,$0val($1 10**6))len(translit(_(,include(I)/),.
    d(n,def$0($1))d(a,`d(-$1,e(n(-$1)+$2 +(n($1)+$3)/))d($1,e((n($1)+$3)%))')d(
    o,`,n(-$1),n($1)')d(_,`ifelse($1$4,~,`n(-)eval(n,,6)',$1,~,`a(,$3,$4)_(~,
    0$2o($2))',$2$3,0,,$#,3,`.a($@)a(00$@)d(-0$1)d(0$1,0)',$2,//,`) _(~,00o(0)',
    $2,S,`d($1,1)_(,',$2,/,`_(,',$2,^,`_($1o(0$1))_(00$1,',`_(0$1,')'),`)/'))

I also did a golf variant that used a single define: no intermediate storage (all sums passed as parameters), so much heavier parse effort; that took 496 bytes and 23 seconds of runtime. This was also an easy day to do in Forth; with only one row of intermediate storage, it was my excuse to finally implement gforth's rec-number in my henceforth engine, at which point I was able to compile my solution in either gforth (10ms) or in intcode (my C intcode engine ran it in 2.8s). Then for grins I ran the intcode solution in my barem4 engine (an intcode interpreter written using only m4 define, since that is Turing complete) and got the correct answer after 9 minutes of runtime.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xpzrju/2025_day_7_in_review_laboratories/19s9xuo289nog/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s9xuo289nog)</sub>
