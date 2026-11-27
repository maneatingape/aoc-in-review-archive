# \[2023 Day 10\] In Review (Pipe Maze)

`Other`

Gliding up to metal island we find signs for "Hot Springs".  Which we will see in a couple days, because decide to go there for directions.  We also notice that everything on this island really is metal, including the plants and animals.  One of which runs into a pipe that makes one big loop (not a maze at all)... although there are a lot of separate pieces of pipe lying around, making the input a real mess of ASCII art. 

My input is 140x140, the use of L7FJ for right angles along with |- for the straights, plus the extra bits lying around,  does not make this easy on the eyes.  Fortunately, we're writing code to look at it for us instead (I suppose you could print it out and do it by hand... but the loop is over 13k in my input).  Looking for `.` in the image, I see that those are mostly around the edge, although there is a circular area in the middle with a bunch.

Part 1 wants us to find half the length of the loop.  Part of the fun of this is that starting location is covered with an 'S' and we need to solve the underlying pipe there.  Building a table of the pipes with their exit directions not only does this, but it helps with quickly moving around the loop.  Because when we move in a direction we know where we came from, and so we just immediately use the other direction to leave.

Part 2 is where the fun begins.  Part 1 is useful for it because it tells us what pipes are in the loop so we can remove/ignore the others... because we want to know the amount of tiles enclosed by the loop.  Telling if something is inside a polygon was one of the first tasks I had as programmer... it was the task that also involved the 2D cross product stuff I used for asteroid shooting on 2019 day 10.  For that I was counting the number of crossings from the point until "infinity" (the bounding box).  But on this day, I decided to save that for the Smalltalk solution.

And that Smalltalk solution is pretty simple because of that.  It's basically a scan of the grid after part 1 finds what's not in the loop.  You start outside, and every time you cross a line of the loop, you toggle that.  Any squares you run into when "inside" you count.  There is one potential case to look out for, and that's travelling exactly along a line... in which can you'd only toggle if the segments some in from one side and go out the other.  There's a little trick that can be used for that, of pretending to be slightly off center (not being exactly on the line, you end up crossing 0, 1, or 2 times and it works out)... and with discrete tiles, we can definitely use that (no need to be anywhere in particular in the tile).  In my case, I choose to be a little above center (and so it was `L`, `J`, and `|` I cross; `F`, `7` and `-` I slip over top of):

    (chr = $|) | (chr = $L) | (chr = $J) ifTrue: [inside := inside not].

For my initial Perl version though, I figured that since it's the more friendly language, I'd be a bit fancier.  I like doing Nikoli pencil and paper puzzles... there's lots of different kinds, and some of my favourites are the ones with the invariant that the solution be one big loop (things like Slitherlink and Masyu).  And when doing these, I like to colour the inside of the loop as I go.  Because as you walk around the loop, if the inside is on your right, it's always on your right (unless you turn around and walk around the loop the other way).  And so you can tell which side is outside at the edge, and lightly shade the inside and propagate it.  When two lines are approaching in the middle, this gives important clues on how you can hook them up (plus it makes the solution look like abstract art at the end).

And so I decided to use that property, because I just think it's cool (and would be different).  Basically, I create a list of tiles to the right hand side as I walk around for part 1.  Then I flood fill from each of those... the outside being guarded by two rings of sentinel `.` and `~`, because we don't know if RHS is the inside yet.  All we know is that when we get to the end, we can check if a known outside point on the edge (in the . sentinel ring) got hit by the flood fill.  If so we output `$count - $rhs_count` instead because we filled the outside.  It's sort of like the lava droplet of 2022 day 18.

I recall that some people did this type of flood fill approach by doubling the grid, so that the narrow paths become real paths they easily could flow through them.  With that you can easily start your flood fill from outside exactly like the lava droplet.  And I'm sure lots of people also did counting line crossings, because that's a really standard approach to this sort of thing.  But I don't think many people did what I did for my Perl solution.  Which is part of why I did it.

⇧ **3** ⇩ (81% upvoted) · 💬 **17** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1wcb5dx/2023_day_10_in_review_pipe_maze/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1wcb5dx>

---

**💬 Comments** (17 archived) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Sep 10, 2026, 07:59 UTC

I originally scanned lines inside/outside with "off centre" (I hadn't thought if it like that but I knew I had to make a choice of counting or not counting two sets of pipe elements). Later I saw the famous "Shoelace and Pick" approach according to https://en.wikipedia.org/wiki/Shoelace_formula and https://en.wikipedia.org/wiki/Pick%27s_theorem which [Maneatingape](https://github.com/maneatingape/advent-of-code-rust#2023) also implemented. One thing to look out for with this is that the sign of the area depends on the direction you follow along the contour, so take the absolute value.

I managed a good speedup vs. Ape but I'm not sure where it came from. I also collapse straight pipe segments to one step (repeated horizontal `-` or vertical `|`). I won 2-3 µs by searching for S from the end of the file, ha. Maybe this switch is faster than a `match`? It uses non-standard multichar values but that's only for clarity (does mean it only works with little-endian).

    switch ("_UDLR"[s.dir] << 8 | *p) {
        case 'LL':
        case 'RJ': s.dir = UP; break;
        case 'LF':
        case 'R7': s.dir = DOWN; break;
        case 'U7':
        case 'DJ': s.dir = LEFT; break;
        case 'UF':
        case 'DL': s.dir = RIGHT; break;
    }

Could be optimised a little further by not checking for impossible pipe connections (foregoing the `_` or zero direction). Runs in 18 µs on an M4, 26 on an M1, 91 on a Pi5: https://github.com/ednl/adventofcode/blob/main/2023/10.c

<sub>⇧ **5** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wcb5dx/2023_day_10_in_review_pipe_maze/p8wseuo/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8wseuo)</sub>

> **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Sep 10, 2026, 14:02 UTC
>
> I think the speed bump is from matching the simpler type (mine matches 1+8=9 bytes).
>
> Interestingly this approach:
>
>     direction = match grid[position] {
>         b'7' | b'L' => Point::new(direction.y, direction.x),
>         b'J' | b'F' => Point::new(-direction.y, -direction.x),
>         ...
>     }
>
> Benchmarks faster than the larger switch, but with much higher variance in timings.
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wcb5dx/2023_day_10_in_review_pipe_maze/p8ycswh/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8ycswh)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Sep 10, 2026, 14:20 UTC
> >
> > Thanks for checking.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wcb5dx/2023_day_10_in_review_pipe_maze/p8ygv2b/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8ygv2b)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Sep 10, 2026, 08:54 UTC
>
> I would have never considered Shoelace and Pick for this (that's the later problem).  This is too small and granular to bother.   Shoelace could handle if we wanted the actual area, measuring the narrow passages.  I'd worry too much about if I was missing some key case, because the input could have a huge area enclosed with no actual tile.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wcb5dx/2023_day_10_in_review_pipe_maze/p8wytq6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8wytq6)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Sep 10, 2026, 09:44 UTC
> >
> > Unfounded worry if you strictly follow the formula! Part 2 starts with an example that tests just that. And like DCW says, half the border length is already required.
> >
> > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wcb5dx/2023_day_10_in_review_pipe_maze/p8x4t5a/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8x4t5a)</sub>
> >
> > > **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Sep 10, 2026, 10:32 UTC
> > >
> > > Yeah, but I would have had to look up the formula or derive it.  Shoelace isn't too bad, because of 2D cross product (magnitude is area of a parallelogram with the vector's sides, divide to get triangles to slice up the polygon).  Pick I would have to think about.  It's simple but I don't exactly remember it, so I could guess and test and then prove to myself.   When day 18 came along I derived Shoelace and broke down looked up Pick to make sure it was right.
> > >
> > > Because I like to do solutions just out of my head to test myself... and with this one, I had two solid solutions already that I could completely do off the cuff (and could come up with more before getting to Shoelace and Pick... with day 18, I went straight at them though for part 2).   In fact, I used to write things like my own gcd/lcm functions instead of importing them.  Up until `($a, $b) = ($b, $a)  while ($a %= $b);` became so ingrained that is was like importing them anyways.
> > >
> > > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wcb5dx/2023_day_10_in_review_pipe_maze/p8xaxfe/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8xaxfe)</sub>
> > >
> > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Sep 10, 2026, 10:55 UTC
> > > >
> > > > I understand because that is partly why I like solving in C where I also need to make my own gcd/lcm functions (and many more).
> > > >
> > > > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wcb5dx/2023_day_10_in_review_pipe_maze/p8xe4tv/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8xe4tv)</sub>
>
> > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 10, 2026, 09:05 UTC
> >
> > I suspect there might be a gentle nudge from Eric in the Shoelace + Pick direction. The calculation ends up using half the number of boundary cells, which is exactly the value you're calculating in part 1.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wcb5dx/2023_day_10_in_review_pipe_maze/p8x03xn/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8x03xn)</sub>
> >
> > > **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Sep 10, 2026, 09:30 UTC
> > >
> > > If you want to nudge Shoelace and Pick, make it huge (like happens later).  Something small and wrinkly like this, it's potential trouble so I steer clear (it's a last resort).  Even when I got the solution I'd be worried that the input was being nice and there was some wrinkling that would break it.  
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wcb5dx/2023_day_10_in_review_pipe_maze/p8x32mc/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8x32mc)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 10, 2026, 07:26 UTC

For this day's part 2 I did the scanline crossing approach, expanding out the states to keep track of whether I'm running parallel and inside or parallel and outside. I've used the space expanding approach on a similar puzzle in later years, but it didn't occur to me at the time for those one.

Looking at it again now I'm wondering if using the shoelace formula is a good approach. You have to run around the perimeter to find the loop anyway, so that process is already built in.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wcb5dx/2023_day_10_in_review_pipe_maze/p8woo29/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8woo29)</sub>

---

**[u/Boojum](https://www.reddit.com/user/Boojum/)** · Sep 10, 2026, 06:51 UTC

I took the same "pretending to be off center" approach to counting the winding number in my solution.  And though it was overkill, it really was a winding number and not just a crossing count, since I incremented and decremented the number based on the orientation of the path when crossing it.  (North-bound was increment, south-bound was decrement.)

It never occurred to me, but when I read about it, I did think the whole doubling the grid and flood filling thing was rather creative!

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wcb5dx/2023_day_10_in_review_pipe_maze/p8wke4m/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8wke4m)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 10, 2026, 12:17 UTC

I did the walk to find the only loop (if there were two or more then it would not have a unique solution), then I filled all cells not on the walk with '.'. Finally I just scanned left to right while pretending to be just above the center of the cell. Anything after an odd number of crossings got counted as inside.

I have not tried to optimize this in Rust or any other language.

One idea for part1 would be to start at all the neighbors of S, mark them 0..3 in the lower two bits, then start a BFS: If you see a cell with the same bottom tag, then that's also a bug in the input!

Otherwise mark each newly visited cell with seen\[pos\] = steps\*4 + tag.

When you hit a cell with a different tag, then you have found the loop, as well as the midpoint of that loop, and from the two tags involved, you know the pipe type to place in the S cell.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wcb5dx/2023_day_10_in_review_pipe_maze/p8xrl2i/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8xrl2i)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 10, 2026, 12:33 UTC

Ah, this day. I solved with a scan by row tracing the number of crossings. And then I read the Allez Cuisine challenge, which encouraged cross-language blending, and [went for the gusto](https://www.reddit.com/r/adventofcode/comments/18evyu9/comment/kd0wkfz/?utm_source=share&utm_medium=web3x&utm_name=web3xcss&utm_term=1&utm_content=share_button) \- revising my m4 code to spit out a .csv file, as well as a Makefile that would then run m4 to produce that .csv then open it in LibreOffice where the resulting spreadsheet counted cells for the answer as well as giving a visual representation of the final loop. In other words, one of the rare days where I used m4 as a macro preprocessor, rather than a solution engine ;)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wcb5dx/2023_day_10_in_review_pipe_maze/p8xui1l/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8xui1l)</sub>

---

**[u/TheZigerionScammer](https://www.reddit.com/user/TheZigerionScammer/)** · Sep 10, 2026, 12:39 UTC

>I recall that some people did this type of flood fill approach by doubling the grid, so that the narrow paths become real paths they easily could flow through. With that you can start your flood fill from a known outside exactly like the lava droplet.

My first solution worked like that except it was backwards, I performed a flood-fill travelling from corner to corner in between the squares like how the program describes the animals moving in between the pipes, which required a lot of half measurements being added to the coordinates. After I had a list of all corners the animals  could get to I simply counted all the squares that were neither in the main loop or touching any of the aforementioned corners.

My second solution did the more common scanline method of counting inside squares.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wcb5dx/2023_day_10_in_review_pipe_maze/p8xvotb/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8xvotb)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 10, 2026, 17:05 UTC

I'm thinking that an initial full byte lookup table can extend the map with a guard '.' on all sides (using a flat map of course) while turning every pipe into an 8-bit lookup value: For each incoming direction return two bits showing the outgoing direction. If no connection, return a value corresponding to a U turn.

Is this close to what you guys are doing?

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wcb5dx/2023_day_10_in_review_pipe_maze/p8zjkyu/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8zjkyu)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Sep 10, 2026, 17:36 UTC
>
> Definitely not for me, I'm just interpreting the original pipe char-by-char in combination with the direction.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wcb5dx/2023_day_10_in_review_pipe_maze/p8zr2gc/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8zr2gc)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 10, 2026, 18:00 UTC
> >
> > Have you looked at what godbolt says about the resulting code? I.e can a full 256-byte lookup table be faster than the case/switch/match table approach?
> >
> > With a 256-byte pipe char to direction logic, the code to propagate would be something like
> >
> >  newdir = (pipetable\[c\] >> (dir\*2)) & 3;
> >
> >  newpos = pos + step\[dir\];
> >
> >  if seen\[newpos\] { // have we been here before?
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wcb5dx/2023_day_10_in_review_pipe_maze/p8zwntt/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8zwntt)</sub>
