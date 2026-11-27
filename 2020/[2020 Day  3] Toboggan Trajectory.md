# \[2020 Day 3\] In Review (Toboggan Trajectory)

`Other`

Having got the toboggan, we now head to the airport.  The toboggan apparently has a steering system based on Intcode, but we don't get to see or use it.  All we can do is point and go down the hill in a straight line.

As an early problem, this one is a simple problem involving a grid input and a repeating pattern.  My input is 31 wide (a prime), so any x gradient value will be relatively prime to it (and this is the direction the grid repeats).  The length doesn't have that feature, but the y gradient value just determines how many lines we stop at.

Which means that gradients going with y=1 are going to be the slowest and hit the most trees.  The tree density in my input is about 25%, and with number of lines, that means I should expect around 80 tree hits on those paths.  And I did do a script to explore the various gradients back in 2020, and output for all unique gradients with x and y in [1,31].  The top 31 are all the y=1 cases.  The largest being the one for part 1... by far.  I did write a stats module for Perl years ago, and running the values through that, I see that other than that one, it's a pretty normal distribution (although the sampling is small).  But the case asked for by part 1 of `right 3, down 1` is more than 17 deviations out.  It is not normal.

And for part 2, again we see mostly y=1 gradients asked for... along with one at y=2 (but not the largest of those).  All values that hit a good number of trees.  It you want avoid trees, you want to go fast... the slowest one for my input is at y=19 (in terms of y, in terms of the sum of both, it'd be `right 2, down 21`).

I suppose another feature of this as an early problem is that it presents a list of cases in the problem text to do and combine.  It's not given as part of the input, or something to calculate.  It's outside data... and the suggestion would be that it'd be nice to take part 1 and turn it into a function that you can then call multiple times to do part 2.  Something I even did in my dc solution for this one.

My Smalltalk and C solutions didn't though.  The C one has an array of structs for the paths, which track the state of each.  And so in reading the input, it just advances all the state machines as it goes:

    if (paths[i].y == depth) {
        if (buff[ paths[i].x ] == '#') {
            paths[i].trees++;
        }

        /* Now that we've checked, advance to next position */
        paths[i].x = (paths[i].x + paths[i].inc_x) % width;
        paths[i].y += paths[i].inc_y;
    }

And when the input is done, it multiplies the tree counts... all in the `main()`.  And so it doesn't actually bother with a 2D grid either... just 1D slices at a time.   My Smalltalk version did the same, but it's done with a class instead of a struct.  GNU Smalltalk doesn't do 2D arrays well, so it's not surprising to avoid them.

I remember people having lots of fun this one, with golfing and regular expressions.

⇧ **4** ⇩ (100% upvoted) · 💬 **21** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1tvh86v/2020_day_3_in_review_toboggan_trajectory/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1tvh86v>

---

**💬 Comments** (21 archived) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 3, 2026, 07:30 UTC

As an aside, in C: If you find it acceptable to define the width (and height) as a fixed value instead of determining it from the input, you can still use a 2D grid with zero extra effort:

    #define COL 31  // characters per line (excl. newline)
    static char map[ROW][COL + 1];  // +newline
    // [snip]
    FILE *f = fopen(FNAME, "rb");  // fread requires binary mode
    fread(map, sizeof map, 1, f);  // read one block of fixed size

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tvh86v/2020_day_3_in_review_toboggan_trajectory/opgzvso/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opgzvso)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jun 4, 2026, 05:36 UTC
>
> I try to be more flexible than that.  With the state machine approach I only needed to make sure that I had a buffer big enough for any input's lines, and then it would stream over any length of input.  Making it capable of handling hills that are too long to store.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tvh86v/2020_day_3_in_review_toboggan_trajectory/opnp8dz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opnp8dz)</sub>

---

**[u/miran1](https://www.reddit.com/user/miran1/)** · Jun 3, 2026, 10:21 UTC

For AoC 2020, one of three languages I used is "one liner-y Python", so here's my solution in it:

    traverse = lambda right, down: sum(grid[y][x % len(grid[0])] == '#'
                                       for (x, y) in zip(count(0, right),
                                                         range(0, len(grid), down)))

And the solutions are then just:

    print(traverse(3, 1))

    slopes = [(1, 1), (3, 1), (5, 1), (7, 1), (1, 2)]
    print(reduce(mul, (traverse(*s) for s in slopes)))

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tvh86v/2020_day_3_in_review_toboggan_trajectory/ophjx3f/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ophjx3f)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 3, 2026, 07:04 UTC

One notable property of my input was that the answer of part 2 doesn't fit in a signed 32-bit int, it fits in 32-bit unsigned though. Early days for such a thing! It probably was the case for everyone? Python and Javascript people wouldn't have noticed I guess.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tvh86v/2020_day_3_in_review_toboggan_trajectory/opgwt61/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opgwt61)</sub>

> **[u/andrewsredditstuff](https://www.reddit.com/user/andrewsredditstuff/)** · Jun 3, 2026, 09:01 UTC
>
> Not for me; only 1.3x10<sup>10.</sup>  I'm surprised that I used int in this solution though; I've been burnt enough times that I use long by default now.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tvh86v/2020_day_3_in_review_toboggan_trajectory/opha9nj/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opha9nj)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 3, 2026, 21:47 UTC
>
> part2 for me was 7.8e9, so 33 bits needed...
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tvh86v/2020_day_3_in_review_toboggan_trajectory/opli0e1/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opli0e1)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 3, 2026, 10:28 UTC
>
> My part 2 answer fit in 31 bits, but I marked in git where I had to drag in a 64-bit multiply to solve another input that took 34 bits.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tvh86v/2020_day_3_in_review_toboggan_trajectory/ophkvtt/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ophkvtt)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 3, 2026, 10:32 UTC
> >
> > Ah! Remarkable that it varied so widely per input; I thought there was usually a moment around day 6, 7, 8 where requirements go deliberately from i32 to i64.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tvh86v/2020_day_3_in_review_toboggan_trajectory/ophlgcm/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ophlgcm)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jun 4, 2026, 05:40 UTC
>
> Mine was about 31.5 bits... so it'd be bad news for a signed 32-bit accumulator.  But after 2019, I typically just automatically use 64-bits in languages where I have to declare.  
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tvh86v/2020_day_3_in_review_toboggan_trajectory/opnprr8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opnprr8)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 3, 2026, 10:59 UTC

I had fun with this in m4. The entire solution is short:

    include(`math64.m4')define(`e')
define(`prep', `line(1, len(`$1'), `', `', `', `', `', ')
define(`_line', `define(`part1', len(`$3'))define(`part2', mul64(eval(len(
  `$3')*len(`$4')*len(`$5')), eval(len(`$6')*len(`$7'))))')
define(`line', `$9$0(incr($1), $2, `$3'substr(`$8', eval(`$1*3%$2'), 1),
  `$4'substr(`$8', eval(`$1%$2'), 1), `$5'substr(`$8', eval(`$1*5%$2'), 1),
  `$6'substr(`$8', eval(`$1*7%$2'), 1), `$7'substr(`$8',
  eval(`($1&1)*$2+$1/2%$2'), 1), ')
prep(translit(include(defn(`file'))`,_', `.#'nl, `e1)')))

I process all 5 slopes in parallel one line at a time, and instead of incrementing counters, I exploit that m4 rescans the output of substr for macros by using e for empty spots. Then when I reach the \_ sentinel I added at the end of input, using len on the resulting strings gives the count of hits I had along the way.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tvh86v/2020_day_3_in_review_toboggan_trajectory/ophp98u/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ophp98u)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 3, 2026, 11:25 UTC
>
> You can use the failsafe Old Reddit way of formatting code: prefix every line with at least 4 spaces. That way it will work everywhere, including on [Old Reddit](https://old.reddit.com/r/adventofcode/). Sorry if this is redundant.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tvh86v/2020_day_3_in_review_toboggan_trajectory/opht6l8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opht6l8)</sub>
>
> > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 3, 2026, 11:46 UTC
> >
> > I did - but Reddit STILL managed to botch things until I went back in and redid the editing in markdown mode a second time. Pasting code with `` ` `` into a code block tends to confuse the markdown conversion engine. The markdown lets you use```` `` ```` delimiters to work around some instances of inline formatting, but then the wysiwyg editor gets confused by that and messes it up worse.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tvh86v/2020_day_3_in_review_toboggan_trajectory/ophwhq3/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ophwhq3)</sub>
> >
> > > **[u/AutoModerator](https://www.reddit.com/user/AutoModerator/)** `MOD` · Jun 3, 2026, 11:46 UTC
> > >
> > > AutoModerator has detected [fenced code block](https://www.reddit.com/r/adventofcode/wiki/faqs/code_formatting/fenced_code_blocks) (&#96;&#96;&#96;) syntax which only works on new.reddit.
> > >
> > > Please review our wiki article on [code formatting](https://www.reddit.com/r/adventofcode/wiki/faqs/code_formatting) then edit your post to use the [four-spaces Markdown syntax](https://www.reddit.com/r/adventofcode/wiki/faqs/code_formatting/code_blocks) instead.
> > >
> > > ***
> > >
> > >
> > > *I am a bot, and this action was performed automatically. Please [contact the moderators of this subreddit](/message/compose/?to=/r/adventofcode) if you have any questions or concerns.*
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tvh86v/2020_day_3_in_review_toboggan_trajectory/ophwhqp/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ophwhqp)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 3, 2026, 19:48 UTC
> >
> > Thank you! I have fallen back on copying my code from Notepad++ into vscode, then from there into Reddit. Before I started to do this I had to save, then immediately edit and join back together almost every code line which had been split into multiple lines, once for each space? It was horrible!
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tvh86v/2020_day_3_in_review_toboggan_trajectory/opksrga/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opksrga)</sub>
> >
> > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jun 3, 2026, 20:54 UTC
> > >
> > > About \~13 years ago I got fed up with all of the popular mark-up languages around, both because of the lack of rigour in the grammar definitions and because of the various syntax conflicts trying to copy and paste example code into blogging platforms. Fed up enough that I wrote my own mixed-mode parser based around bbcode syntax which allowed you to swap into different grammar modes for code and tables. You could write:
> > >
> > >         Check out [i]this[/i] code:
> > >         [%code]
> > >         for (int i = 0; i < 10; i++)
> > >         {
> > >             *_ptr_++ = someArray[i]*10*someVariable;
> > >         }
> > >         [/%code]
> > >         Isn't it _great_?
> > >
> > > and the parser would (unambiguously!) be able to determine that 'this' and 'great' in the non-code text needed emphasis, but would leave the code constructs like '\_ptr\_', '\[i\]' and '\*10\*' alone.
> > >
> > > I had the happy-path working for everything, but totally lost momentum when it came time to add in all of the error messaging. Sometimes I wish I'd have stuck with it enough to see if it could gain any community traction, and we could finally have something out there that didn't outright suck for copying code snippets!
> > >
> > > Maybe when I'm retired I'll kick Claude Opus 38.9 or whatever into finishing it off for me 😄
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tvh86v/2020_day_3_in_review_toboggan_trajectory/opl720p/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opl720p)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 4, 2026, 01:13 UTC
>
> The same, golfed down to 267 bytes, for an input file named I:
>
>     define(p,`define(s,`+0substr($'`1,eval($'2%len($1)`),1)')l(1,,,,,,
>     ')define(l,`$8l(incr($1),$2s($7,$1*3),$3s($7,$1),$4s($7,$1*5),
>     $5s($7,$1*7),$6s($7,$1%2*50+$1/2),')p(translit(include(I),.#:
>     ,01()define(_l,`eval($2) syscmd(echo $((($2)*($3)*($4)*($5)*($6))))')),_))
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tvh86v/2020_day_3_in_review_toboggan_trajectory/opmjhhl/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opmjhhl)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 3, 2026, 21:21 UTC

Code golfing via lookup tables to get rid of if or % constructs?

At least with my inputs I could construct a small table that mapped all x values to (x+dx) % width, as well as the  position delta, but I suspect that the simple CMOVae option will be faster due to zero table access. Have any of you tried this?

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tvh86v/2020_day_3_in_review_toboggan_trajectory/oplcu2r/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oplcu2r)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 4, 2026, 01:12 UTC
>
> Just tried it, was slower, even with the table as u8. It went from 1.03 to 1.34 µs. I guess it overwhelms the cache. I wrote it like so, 32 instead of 31 to try & help the compiler optimise the indexing:
>
>     static const unsigned char next[4][32] = {
>         {1,2,3,/* etc */,30,0,1},
>         {3,4,5,/* etc */,1,2,3},
>         {5,6,7,/* etc */,3,4,5},
>         {7,8,9,/* etc */,5,6,7},
>     };
>     for (int i = 0; i < 4; ++i)
>         for (int x = 0, y = 0; y < ROW; x = next[i][x], ++y)
>
> with y+=2 as a special case reusing next[0].
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tvh86v/2020_day_3_in_review_toboggan_trajectory/opmjcm5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opmjcm5)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 4, 2026, 05:26 UTC
> >
> > I suspect that a simd cpu/GPU that supports gather() operations could be faster by treating the forest input as a texture and run either 4 or 5 parallel operations.
> > gather() typically has pretty high latency but as long as the collision tests can keep on running it should be ok.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tvh86v/2020_day_3_in_review_toboggan_trajectory/opnnw06/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opnnw06)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jun 4, 2026, 06:15 UTC
>
> I went back to the megathread to see if I could find one of the ones I thinking of and here's a fun one by [u/nutki2](https://www.reddit.com/user/nutki2/):
>
> [https://www.reddit.com/r/adventofcode/comments/k5qsrk/comment/gegzn1n/](https://www.reddit.com/r/adventofcode/comments/k5qsrk/comment/gegzn1n/)
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tvh86v/2020_day_3_in_review_toboggan_trajectory/opnu5ic/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opnu5ic)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 3, 2026, 19:44 UTC

I originally solved this in Perl, then earlier today I made a q&d translation to Rust:

I have a fn count\_collisions(bytes:&\[u8\], width:usize, end:usize, dx:usize, dy:usize) -> usize function which I first call for the part1 case, copying that result as the initial part2 value, then I iterate over the 4 remaining cases and multiply in the part2 results.

I determine the width once after loading the input by scanning for the first newline, after this there are no tables to be updated, just the 5 calls to the counting function.

Total runtime 1.3 us is 6X faster than the 8 us [u/maneatingape](https://www.reddit.com/user/maneatingape/) has listed, the difference must be due to not doing any parsing of the input at all except for the top line scan?

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tvh86v/2020_day_3_in_review_toboggan_trajectory/opkrsg9/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opkrsg9)</sub>
