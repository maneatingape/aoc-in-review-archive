# \[2025 Day 12\] In Review (Christmas Tree Farm)

`Other` `removed (reddit)`

There being no other options to get deeper into the base, we take the ventilation duct.  Which leads us into a cavern full of Christmas Trees, where the Elves have been working to finish decorating before the deadline.  What they need from us is to figure out how many of the areas under the trees can fit the presents that are set to go there.  The presents cannot be stacked... but can be rotated and flipped.  And so we have a [polyomino](https://en.wikipedia.org/wiki/Polyomino) packing problem.

The input is in two sections.  The first is a list of the 6 types of presents (polyominos).  All of these in the example are heptominos that fit in a 3x3 square.  That's also true of my input, except that one is a hexomino, and one a pentomino.  The second section is 1000 lines, with a rectangle to fill followed by six numbers (the counts of each type of present to fit into that rectangle).  All of these numbers are 2 digits.  And so my first thoughts were that polyomino packing is an NP-complete problem, these numbers are looking big for that, and there's a 1000 of them.  There needs to be some sort of cheese.

So I considered the 4x4 example in the text, where 2 U-heptominos get put together... resulting in less fragmentation loss (2/9 to 2/16).  Maybe the game here was just to meet a certain level of efficiency?  So looking at mine I could see ways to put things together to make more efficient rectangles, which would be easier to tile in bulk.  Of course then there's the issue of meeting the counts of presents along side that (with the potential of getting into Gaussian elimination again).

But first, I figured that only a few of the 1000 would be tricky.  So I decided to write a little exploratory script to just sort out the problems that didn't have enough space.  I just quickly got the number of tiles in the presents (making use of `=()=` because it was a while since I'd used in for AoC);

    foreach (@$desc) {
        my $num =()= m/#/g;
        $count += $num;
    }
    push( @sizes, $count );

Then just went through the presents testing for if the number of tiles required for presents was more than the area.  This removed about 60%.  Which was great, so I decided to look a bit closer and actually output the leeway to see the wriggle room (ie find the tight ones).  Either an area was 1-3 short or 400-850 over (and the excess is always > 2.4 \* #shapes).  So I figured that was more than enough space to blindly put down presents and just submitted the count (which was correct).

Afterward, I added to the script the placing down (technically this "works" for test, in that it catches that it doesn't handle it... in theory an actual polyomino packing solver goes there):

    my $tileGridSpots = int($width / 3) * int( $length / 3);
    
    if ($tileGridSpots >= $numShapes) {
        $part1++;
    } else {
        warn "Region with potential space we didn't prove found\n";
    }

Since this puzzle is all cheese, it meant that I managed to get a star with dc on every day.  In order to make this one have something to do, I did parse the input (using v1.4.1's `?` extensively... the stack size `z` also gets a lot of fun use).  Then I just do the basic area test:

    tr '.#:x' '12  ' <input | dc -e'[q]sq?[z1<q???0[r[A~2/3R+rd0<D]dsDx+z2<I]dsIxr1+:p??z0<L]dsLx0[0z4-[d;p5R*3R+r1-d0<I]dsIx+4R4R*-d.1+/+?zRz1<M]dsMxp'

For part 2, as there's no global leaderboard to tell me my number, so I took my time and read it before submitting it.  That was a nice consequence of that change.   As for the switch to 12 days, that's fewer puzzles for Eric to make, but as I've said, that's also a lower granularity to put a difficulty curse on.  So there needs to be more thought into that side of things, and I think this year did a good job of making sure there was a good number of puzzles accessible for beginners.

And so we come to the end of the review.   AoC may have been a little bit rough to start (but 2015 was much better than I remembered), but it quickly found its footing and has been consistent ever since.  Which is quite a feat.   I'd like to thank everyone that's come along... it's been fun reading other peoples stories and about their solutions and approaches (and it added a bunch of things to the TODO of things to try and things to fix). I'd especially like to thank [u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/) for stepping in to cover a few days while I was traveling and dealing with things.

All there is now is to wait and prepare for December 2026.

⇧ **8** ⇩ (90% upvoted) · 💬 **7** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1xu5wvk/2025_day_12_in_review_christmas_tree_farm/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1xu5wvk>

---

**💬 Comments** (7 archived) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Nov 13, 2026, 08:01 UTC

Firstly, I'm glad that everything with your account(s) seems sorted, phew. Secondly, congrats on completing all the reviews and many, many thanks. Not only instructive but also lots of fun to revisit all the puzzles. Cheers!

On the topic of today's puzzle: contrary to many reactions I saw at the time, I wasn't disappointed by the "shortcut" and I wouldn't call it cheese. Although admittedly there was some misdirection with the example needing actual fitting. I originally skipped it because I thought it would be way too much work. So I learned a valuable lesson, again!, about structuring the solution and not assuming things would go one way. In the end, even my version that explicitly determines always-fit/never-fit runs in under 2 µs.

    const int blocks = (w / 3) * (h / 3);  // round down before multiplying
    if (sum(tree) <= blocks) {
        // All presents will fit under the tree even with 3x3 block tiling
        always++;
    } else if (dot(shape, tree) > w * h) {
        // Impossible to fit even with perfect, gapless tiling
        never++;
    } else
        // Perfectly interlocked presents will fit under the tree
        // Finding that tiling is an NP-hard problem
        maybe++;  // maybe = TREES - always - never

where `tree` is a 6-vector of the required shape counts per tree, `shape` is a 6-vector of the tile counts per shape, `dot()` is the inner or scalar or [dot product](https://en.wikipedia.org/wiki/Dot_product). https://github.com/ednl/adventofcode/blob/main/2025/12.c

<sub>⇧ **5** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xu5wvk/2025_day_12_in_review_christmas_tree_farm/19skc81grxukk/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19skc81grxukk)</sub>

---

**[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Nov 13, 2026, 10:54 UTC

[u/musifter](https://www.reddit.com/user/musifter/) Congrats and thank you, for the epic achievment of reviewing all 262 previous puzzles!

I learnt something new in many of the discussion threads and used this to improve my solutions.

<sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xu5wvk/2025_day_12_in_review_christmas_tree_farm/19skjy1lqqpz8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19skjy1lqqpz8)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Nov 13, 2026, 10:06 UTC · edited Nov 13, 2026, 11:18 UTC

Glad you're back [u/musifter](https://www.reddit.com/user/musifter/)!

I enjoyed this puzzle, I actually laughed out loud when I realised the twist. I started off with my usual December AoC routine: wake up and read the puzzle through bleary eyes so that I can think about it while getting ready for work. I worked through a fair few ideas in my head about how to accelerate tile placement, but nothing really came to mind that would be easy and quick to code. Arriving at my desk I thought it would be good to get eyes on a concrete example to help the thought process, so I shoved the input into Excel and did a quick calculation to flag up the ones that could be trivially rejected. And there were a heck of a lot more than I expected. "It can't be that easy, can it?" I thought, but decided to at least throw the number into the site for the heck of it. Lo and behold!

I realised this morning that there's a nice symmetry here with my AoC experience. The very first AoC puzzle I solved, I solved by throwing the input into Excel just so I could get to the next part quicker. Then the very first time I solved the final AoC puzzle on the actual day of the puzzle itself, I also (albeit accidentally) used Excel!

Looking forward to this year's puzzles!

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xu5wvk/2025_day_12_in_review_christmas_tree_farm/19skhsbz789a9/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19skhsbz789a9)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Nov 14, 2026, 15:39 UTC

First, really, really glad to see you and all your AoC posts back again: Thank you for all the work you've done over the last 11 months.

Regarding the last day I was very happy to finally figure out how I could persuade rustc/clang to skip 20+ redundant out of range checks for every input line, this doubled my speed and even gave some hints to [u/ednl](https://www.reddit.com/user/ednl/), our resident C performance hacker. :-)

Now is the time to check if any of my Rust ideas are worthy of submitting to [u/maneatingape](https://www.reddit.com/user/maneatingape/)!

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xu5wvk/2025_day_12_in_review_christmas_tree_farm/19smow8wwef45/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19smow8wwef45)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Nov 14, 2026, 16:11 UTC · edited Nov 14, 2026, 19:03 UTC
>
> It's great for us and for the sub that all posts are back but unfortunately it seems that [/u/musifter](https://www.reddit.com/user/musifter/) is once again banned ("not found" if you try to open the profile page). What a mess by Reddit.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xu5wvk/2025_day_12_in_review_christmas_tree_farm/19smqb4ckbev6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19smqb4ckbev6)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Nov 13, 2026, 13:12 UTC

Thanks for your series! And sorry that reddit thinks a quotation about 'Farming' was worthy of a ban and the ensuing headache to get it appealed (I get why they don't want to propagate a culture of game cheats - but a smidgen of context makes it obvious that your series was not about game cheats).

I already mentioned my 50-byte sed one-liner solution in the [placeholder thread](https://www.reddit.com/r/adventofcode/s/NB6WFx7SMm), so here, I'll just give my overall summary of the 2025 year. I liked the shorter format! Even though there were fewer puzzles, I didn't feel quite as frazzled as the holiday season ramped up in intensity, so I'm looking forward to 2026 being the same format.  My m4 solutions complete the year in under 30 seconds; I could probably get it faster if I had more time to revisit various days, but it's been hit-and-miss over this year on which days your threads have aligned with the free time I need to improve my own solutions. And while I didn't get my 24th star until the 14th (day 10 was the culprit for this year), I *still* had enough time before the reddit megathread "Red(dit) One" competition wrapped up to pull off my stunt for the year.

While most of the responses to your threads have been about making solutions run faster, I still get a chuckle out of [my own solution](https://www.reddit.com/r/adventofcode/comments/1pp7b6o/2025_day_12intcode_in_henceforth_in_intcode_in_m4/) that intentionally brags about taking more than 10 minutes of runtime to get the solution being fast, because it consists of solving the problem in Forth, then compiling that Forth into Intcode using a Forth compiler that was itself written using Intcode, then running the compiled Intcode program in yet another Forth program, all on top of an intcode interpreter written in crippled m4 where the ONLY primitive I used was the `define()` macro (no arithmetic, no conditionals, just a pure demonstration of the power of an atypical Turing complete setup).

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xu5wvk/2025_day_12_in_review_christmas_tree_farm/19skq3ifiq3ur/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19skq3ifiq3ur)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Nov 14, 2026, 15:06 UTC
>
> Wow! [u/e\_blake](https://www.reddit.com/user/e_blake/) that's a very impressive example of "why did you do it? To prove that it was possible."
>
> To me it carried shades of the infamous malware which implemented a full 32-bit CPU in the pixel tweaking language of an obscure image format, then used that to run the actual attack.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xu5wvk/2025_day_12_in_review_christmas_tree_farm/19smnff9qq3ut/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19smnff9qq3ut)</sub>
