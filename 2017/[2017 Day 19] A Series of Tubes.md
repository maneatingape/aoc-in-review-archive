# \[2017 Day 19\] In Review (A Series of Tubes)

`Other`

Today we help a lost network packet and find that the Internet really is a series of tubes.  Well, one big tube.

The problem today is to just follow the ASCII art line.  It goes over and under itself and through letters (which obscure the path) and takes the occasional corner.

It reminds me of the 3D mazes I'd doodle as a kid... looping viney paths that branch occasionally while going around, around, around, over, under, and through.  And one thing I quickly learned in doodling them, is that you need to be clear where things are going at all times.  Otherwise, you could assume that whenever you go under a path, instead of going straight through, it turns or branches... and you can sneak around underneath and pop out anywhere you want.

What does that mean for this puzzle?  It means that you shouldn't overthink it... things are going to be clear.  You won't be turning on letters, only at +s... and all of those are visible.  Also when you turn, one of the two directions will be a space, so there's only one option.  Putting anything on the other side (even a parallel line) leads to ambiguous madness (you could theoretically have turned and gone underneath).   And so the tracing becomes simple... follow your current direction until you get to + (turn) or space (done... you probably don't need a sentinel ring, but I added one for safety).  When you turn, you take the non-empty square at 90 degrees.

For part one, it only wants you to grab the letters you run into along the way.  For part two, it wants a count of the steps.  You could add a counter for that... or, since I was doing Perl, I just changed it to grab every character I walked over instead of just letters.  Part 2 is the length, part 1 is the string with non-letters removed.

So this is a pretty simple problem for day 19... it was a Tuesday.  And it is a good place to take a break, to help people catch up if they haven't finished things like multi-tasking Duet, before heading into some bigger puzzles in the last few days.

⇧ **1** ⇩ (67% upvoted) · 💬 **5** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1rxwgj4/2017_day_19_in_review_a_series_of_tubes/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1rxwgj4>

---

**💬 Comments** (5 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 19, 2026, 12:56 UTC

For part 2, it is also possible to count the path length without following the maze.  While reading in the input, count the number of non-spaces, as well as the number of grid points that have both a left and upper neighbor (since the overlap points will be visited twice during the path walk).  But since you already have to follow the path for part 1, it isn't going to save you much to do part 2 with an alternative solution.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rxwgj4/2017_day_19_in_review_a_series_of_tubes/obao823/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_obao823)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Mar 19, 2026, 15:00 UTC
>
> That and the fact that the the input was probably read in line by line.  That's what I'd do even in C for this.  So there really isn't a place to simply add this without rewriting the whole thing.  It's going to be a bit of work.
>
> But, yeah, the fact is that part 2 can be done by making the code you have for part 1 simpler, by removing an `if`.  Even just incrementing a counter it is a small mindless change.  That's really simple in comparison to redoing the input processing.  So much of my AoC templates and structures are designed to minimize time to get data loaded to work on.  I'm really resistant to revisiting it.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rxwgj4/2017_day_19_in_review_a_series_of_tubes/obbca7j/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_obbca7j)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 19, 2026, 15:26 UTC
> >
> > My grid, including a full border of spaces, was 201x201. If you're OK with ogling that from the input and hardcoding, you could do:
> >
> >     #define N 201
> >     static char grid[N][N + 1];  // +\n
> >     int main(void) {
> >         fopen("input.txt", "rb");  // binary mode for fread
> >         fread(grid, sizeof grid, 1, f);
> >         fclose(f);
> >         // etc.
> >     }
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rxwgj4/2017_day_19_in_review_a_series_of_tubes/obbhm1a/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_obbhm1a)</sub>
> >
> > > **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Mar 19, 2026, 15:47 UTC
> > >
> > > I typically don't even ogle.  I just use buffers that are more than enough.  I don't waste time on the I/O until I have to for AoC.  I prefer to think of the I/O as a necessary evil... the job doesn't begin until it's in memory.
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rxwgj4/2017_day_19_in_review_a_series_of_tubes/obbm66u/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_obbm66u)</sub>
> > >
> > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 20, 2026, 00:27 UTC
> > > >
> > > > But that's exactly what that does: the absolute minimum of IO, immediately ready for the job.
> > > >
> > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rxwgj4/2017_day_19_in_review_a_series_of_tubes/obegv1o/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_obegv1o)</sub>
