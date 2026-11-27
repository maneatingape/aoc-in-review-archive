# \[2020 Day 12\] In Review (Rain Risk)

`Other`

Finally on the ferry, and the aforementioned storm arrives to turn us around and make us circle back up the map.  But first we need to evade the storm.

And so we've got another standard type of problem... a set of directions to follow on an infinite grid.  This time the directions are both absolute and relative.  Turns are given in degrees, but the input file only uses 90, 180, and a handful of 270 for those.  And so that part doesn't add much that hasn't already been seen.

Part 2 is where things get interesting, as we find out that only the forward command moves the ship.  And the direction of that movement is a relative waypoint that's moved by the other operations.  And the key is that the waypoint is relative to the ship, and the ship's position is absolute to the starting location (origin).

It also means that the vector you're rotating isn't just changing a NSEW facing now.  But it's still only increments of 90 degrees.  If you're using complex numbers for your coordinates, that means multiplying by `i`.  And if not, then `(x + yi) * i = -y + xi`... or "swap the coordinates and negate"... that's your widdershins turn.  Or you could use a rotation matrix and be ready for non-90 degree turns.

But once you understand what it wants, it's a simple adjustment.  This is easily seen with my Smalltalk solution using subclassing.  Having declared a Position class to handle part 1, I subclass it for part 2.

    Position subclass: WayPoint [
        | boatPos |

        WayPoint class >> new [ ^(super new) init ]
        init [
            pos     := (10 @ 1).    " Starting position of waypoint "
            boatPos := ( 0 @ 0).    " starting position of boat "
        ]

        " Changes needed: "
        " 1) Rotation now rotates the waypoint pos, not rotating the facing "
        rot90: quarterTurns  [ pos rot90: quarterTurns ]

        " 2) Going forward is the only thing that moves the boat "
        go_F: mag  [ boatPos := boatPos + (pos * mag) ]

        " 3) Return the position of the boat, not the waypoint "
        pos  [ ^boatPos ]
    ]

That's all it is.  The `pos` is the variable in the superclass which is now the waypoint, so we initialize it appropriately.  After that, we override the three methods that need changing.

I also see I also decided to call it a boat... even though it's given the ship designation in the description.  Maybe I should fix that.

⇧ **3** ⇩ (81% upvoted) · 💬 **9** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1u3npjd/2020_day_12_in_review_rain_risk/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1u3npjd>

---

**💬 Comments** (9 archived) · Sort by: **Top**

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 12, 2026, 20:21 UTC

Another new Rust solution, nothing really tricky at all, just parse and execute all the commands as they arrive: I used x,y,d for part1 and x2,y2,wx,w2 for part2, together with a pair of four-entry DX and DY tables.

Here's the core of the solution, just after parsing the single-letter dir and the count n:

            match dir {
                b'N' => {y -= n; wy -= n;},
                b'S' => {y += n; wy += n;},
                b'E' => {x += n; wx += n;},
                b'W' => {x -= n; wx -= n;},
                b'L' => {
                    let mut ddir = n/90;
                    d = (d + 4 - ddir as usize) & 3; // Add 4 to avoid underrun!
                    while ddir > 0 {
                        (wx,wy) = (wy,-wx);
                        ddir -= 1;
                    }
                },
                b'R' => {
                    let mut ddir = n/90;
                    d = (d + ddir as usize) & 3;
                    while ddir > 0 {
                        (wx,wy) = (-wy,wx);
                        ddir -= 1;
                    }
                },
                b'F' => {
                    x += DX[d]*n;
                    y += DY[d]*n;
                    x2 += wx*n;
                    y2 += wy*n;
                },
                _ => {panic!("Bad direction {d}")},
            }

Notice that I didn't even try to rotate by more than 90 degrees left or right, just iterated until I got the specified amount. The four multiplications for each 'F' movement are fully pipelined and overlaps with the next iteration, while the division of angle by 90 to convert to quarters use reciprocal multiplication, so about 5 clock cycles.

Performance is pretty good, rounds down to 1 us on my faster PC.

    // Fastest run (Surface): 2.120 us
    //              Acer:     1.484 us

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u3npjd/2020_day_12_in_review_rain_risk/oraopro/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oraopro)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 13, 2026, 07:15 UTC
>
> Great idea to combine the two parts in this way. I just copy-pasted part1 to part 2 while changing `ship` into `wayp` a few times, so yeah, [that's a little slower](https://github.com/ednl/adventofcode/blob/main/2020/12.c) at 2.26 µs on the M4.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u3npjd/2020_day_12_in_review_rain_risk/ordk5dv/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ordk5dv)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 13, 2026, 08:13 UTC
> >
> > I was actually more worried about having to either parse twice, or create an array of (letter, amount) and reuse that for part2. With my combined solver I have O(1) memory, parse once and suffer the branch misses in the match {} statement just once instead of twice.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u3npjd/2020_day_12_in_review_rain_risk/ordqp3r/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ordqp3r)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 13, 2026, 13:59 UTC
> > >
> > > A switch for the angle was faster than repeated rotation, for me. I also tried reinterpreting L270 as R90 and vice versa during parsing, and adding 'T' as a new command for L180=R180:
> > >
> > >     switch (x) {
> > >         case 180: nav[n].cmd = 'T'; break;  // "turn around"
> > >         case 270: nav[n].cmd ^= 30; break;  // L<->R
> > >     }
> > >
> > > but that was a little bit slower too. Too bad, because that was a fun solution, I thought. Now runs in 1.35 µs on an M4, 4.05 µs on a Pi5.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u3npjd/2020_day_12_in_review_rain_risk/orf1mgu/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_orf1mgu)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jun 13, 2026, 06:47 UTC
>
> Yeah, for my Smalltalk solution the implementation of rot90 was just:
>
>     rot90: num [ ^num timesRepeat: [self x: (self y negated) y: (self x)] ]
>
> Because it was simple.  And because it's OOP, if you want something better, you can go in and replace it later.
>
> My Perl solution, though had fun with List::AllUtils and `pairwise` and `sum` to implement matrix multiplication.  And so it had a table of 2x2 rotation matrices, pulled out the correct one with modular arithmetic, and then:
>
>     @Grad = map { sum pairwise { $a * $b } @Grad, @$_ } @rot;
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u3npjd/2020_day_12_in_review_rain_risk/ordgy3t/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ordgy3t)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 12, 2026, 09:05 UTC

Distribution of all the numbers in my input file: https://i.imgur.com/2vYVDKz.png

So: many of 1-5, single digit counts of 6-100 (only 12 missing), many of 90/180/270.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u3npjd/2020_day_12_in_review_rain_risk/or70y2a/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_or70y2a)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 12, 2026, 10:25 UTC
>
> (That's irrelevant info for solving the puzzle, which I thought was easy if you're not geometrically challenged, certainly for day 12, so just a bit of fun with grep/sort/uniq/libreoffice.)
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u3npjd/2020_day_12_in_review_rain_risk/or7ahjh/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_or7ahjh)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 12, 2026, 11:59 UTC

Most AoC puzzles use positive x as down (traversing a grid in reading order), while this one has positive x going north. It actually caught me off-guard, when doing the rotation from positive x to positive y (east to north) was counter-clockwise instead of clockwise (right to down) as in so many other solutions. All I can suggest here is that you focus on consistent naming, avoiding cardinal direction names except when you really are doing cardinal directions.

My m4 solution solves both parts in 10ms as a side effect of the O(n) parse.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u3npjd/2020_day_12_in_review_rain_risk/or7oe5j/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_or7oe5j)</sub>

---

**[u/miran1](https://www.reddit.com/user/miran1/)** · Jun 12, 2026, 14:57 UTC

One more [Python one-liner of mine](https://github.com/narimiran/AdventOfCode2020/tree/master/python):

    move = (lambda accum, element:
            (lambda part, pos, d, action, value:
                (part, pos, d * actions[action](value))   if action in 'LR' else
                (part, pos + d * value, d)                if action == 'F' else
                (part, pos + actions[action](value),  d)  if part == 1 else
                (part, pos,  actions[action](value) + d))
            (*accum, *element))

    solve = lambda part, starting_dir: manhattan(reduce(move,
                                                        instructions,
                                                        (part, 0+0j, starting_dir)
                                                       )[1])

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u3npjd/2020_day_12_in_review_rain_risk/or8p2xn/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_or8p2xn)</sub>
