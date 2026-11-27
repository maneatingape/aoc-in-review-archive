# \[2023 Day 22\] In Review (Sand Slabs)

`Other`

We have enough sand, but it's not usable yet, because it's compacted into bricks in a large tower.  We do have a picture of the bricks as they were falling.  Our goal is to figure out which bricks we should disintegrate.  For part 1, we consider doing it safely, by only targeting bricks that won't cause others to fall.  For part 2, we consider less safe options, and want to know how many bricks are in the chain reactions.

The input is a list of bricks (mine in 1430 lines).  They're listed as the 3D coordinates of the ends.. the bricks being 1x1xn in some orientation at some height (which is the z coordinate, mine go up to 324... x and y are all single digit, \[0,9\]).

They form a tower which can be considered as a graph, with edges between bricks that are directly above and below (touching top and bottom).  Since the bricks are sticks (1x1xn), if we consider the relation in one the directions (supports or supported), it forms a DAG (directed acyclic graph).  So there are no non-transitive support situations.  A brick cannot be indirectly supporting itself.

Our goal is to work out [dominators](https://en.wikipedia.org/wiki/Dominator_(graph_theory)).  For part 1, it's the bricks that aren't dominators.  Part 2 wants us to get the counts of the number of bricks dominated by others.  These are the bricks that all their support paths, must go through, and so will fall it disintegrated.

For this one, I did things a bit stream of consiousness... I read in the bricks, calculated a bunch of things I thought would be useful, and put them in a structure (later I rip out anything that wasn't).  For this is was:

    push( @Piece, {height => $height, block => \@block, bottom => \@bottom, top => $top} );

The height of the piece, the "top" is how tall it is (1 or n), "bottom" is the (x,y) profile of the brick (what it looks like from below, the (x,y) coordinates it will rest on), and "block" is a relative mapping of the blocks making up the brick (shifted down by height)).

After which I sort them by height, and proceed to use this information to build the tower by ing the bricks into place and building the support graph:

    push( $Support[$i]{below}->@*, @supp );
    push( $Support[$_]{above}->@*, $i ) foreach (@supp);

Where `@supp`, is a list of the Piece indexes that the bottom touched when it came to rest.  To know that, I tracked the height of all 100 (x,y) locations.  Here's the final heights (one corner is a rather deep hole compared to the rest):

    158 170 166 166 166 160 161 169 161 102
    166 165 165 159 160 165 159 169 158 171
    163 165 165 171 163 165 171 176 170 171
    163 161 166 171 174 164 169 176 170 171
    164 164 166 176 174 165 169 176 167 162
    168 158 166 176 176 175 175 176 167 175
    168 167 173 176 176 174 174 174 174 175
    168 173 173 175 175 168 176 176 176 176
    163 165 174 175 175 175 175 175 175 158
    173 173 173 173 175 168 155 155 154 157

With the graph in hand, we now completely ignore the bricks.  Part 1 is just scanning the bricks and finding those with nothing above, or the bricks immediately above them have another support:

    if (!$Support[$i]{above} or (all {$Support[$_]{below}->@* > 1} $Support[$i]{above}->@*)) {
        $part1++;
        next;
    }

For part 2, I tried to do some fancy stuff to get dominators (not remembering any real algorithm for it).  I was messing around with tabulations and sets and stuff.  And as I went, I kept thinking of and spotting complicated situations of supports.  So I'm drawing graphs with lots of `...` sections for indirect relationships and trying to nicely deal with that in a single pass.  And it just got to the point where things were a mess and I didn't have situational awareness of the code and realized I was essentially randomly poking things hoping for something good.  The algorithm on the Wikipedia page is sort of what I was going for at some point with the sets, but I was trying to be too fancy and never got it right.

And so, I scrapped that... things were getting clear that I was heading towards something that wouldn't be efficient anyway.  That in order to deal with all those `...`, I'd ultimately be tracing them.  And so, I shifted to brute force:

    my %falls = ($i => 1);
    my @queue = $Support[$i]{above}->@*;
    
    while (my $p = shift @queue) {
        if (all {$falls{$_}} $Support[$p]{below}->@*) {
            $falls{$p} = 1;
            push( @queue, $Support[$p]{above}->@* )  if ($Support[$p]{above});
        }
    }
    
    $part2 += %falls - 1;       # -1 for the block we removed

And with the size of the input, it takes a few seconds, which is fine for a brute force solution.

I do notice that the Wikipedia page also points to an almost linear algorithm in ACM Transactions of Programming Languages and Systems.  I looked forward to that arriving at the CS club (which was an ACM chapter and so got it) in University.    But 1979 was before my time, so I wouldn't seen that article.

This one was a nice little break in the heavy puzzles.  All the heaviness was me making a mess instead of doing the programmer efficient solution first and working on other solutions after.

⇧ **2** ⇩ (67% upvoted) · 💬 **7** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1wn1s77/2023_day_22_in_review_sand_slabs/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1wn1s77>

---

**💬 Comments** (7 archived) · Sort by: **Top**

---

**[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Sep 22, 2026, 09:11 UTC

As [u/sifter](https://www.reddit.com/user/sifter/) mentions, [my solution](https://github.com/maneatingape/advent-of-code-rust/blob/main/src/year2023/day22.rs) treated this as a graph problem and each brick searches for [dominator](https://en.wikipedia.org/wiki/Dominator_(graph_theory)) bricks below them.

This a simple `O(n²)` approach but the input seems to be constructed nicely so that performance is reasonable at 40µs.

If anoyone would like to take a shot, the fancy ACM algorithm paper [is here](https://dl.acm.org/doi/epdf/10.1145/357062.357071).

<sub>⇧ **5** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wn1s77/2023_day_22_in_review_sand_slabs/pbby4qo/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pbby4qo)</sub>

> **[u/herocoding](https://www.reddit.com/user/herocoding/)** · Sep 22, 2026, 09:32 UTC
>
> Thank you very much for the reference to the paper!!
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wn1s77/2023_day_22_in_review_sand_slabs/pbc0jht/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pbc0jht)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 22, 2026, 07:53 UTC

I was at NTH (The Norwegian Institute of Technology) in 1979 (77-81 actually, plus 3 years at a uni research institute), but I also failed to read that ACM article. :-(  

Anyway, I used part1 to parse and build up a hash containing all the individual blocks, ending with a call to do\_not\_support(), while part2 went on to check each brick and finding those with no support.

It was fast enough for Perl, at about 1/10 of a second for each part, but it could obviously be speeded up a \_lot\_, even if I can't think of any obvious way to get down to Ape speeds. Maybe [u/edln](https://www.reddit.com/user/edln/) has some even faster C code?

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wn1s77/2023_day_22_in_review_sand_slabs/pbbp920/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pbbp920)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Sep 22, 2026, 08:40 UTC
>
> Alas no, I skipped a lot of puzzles in the second half due to circumstances and lack of interest. Disadvantage of doing these in a low level language is that it's often quite a lot of work and it might start to resemble actual work. I did a year in Python too, that was definitely more "fun" (but not always as rewarding).
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wn1s77/2023_day_22_in_review_sand_slabs/pbbulfb/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pbbulfb)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 22, 2026, 10:47 UTC
> >
> > That actually mirrors my own experience in Rust vs Perl, some of them are just so much easier in a higher level language, with much less nitty-gritty coding. :-)
> >
> > OTOH, the feeling of satisfaction when you've wrestled a very long-running puzzle down to almost nothing is very rewarding. For the current day I looked at the dimensions and realized that a 10x10 layers fits in 2 u64 bitmap variables, allowing overlaps between layer a and layer b to be determined very cheaply:
> >
> >   
> >   `((a0 & b0) | (a1 & b1) != 0)`
> >
> >   
> > That's just two clock cycles, including a following branch if correctly predicted.
> >
> > My input has z values from 1 to 307 and 1232 input bricks, so it seems reasonable to save each brick as a horizontal bitmap plus low and high z values, for exactly 3\*8=24 bytes per brick or less than 30 kB for the full vector. I would put the Z values first to simplify sorting:  
> >
> >
> >     struct Brick {
> >         z0:u32,
> >         z1:u32,
> >         a0:u64,
> >         a1:u64,
> >     }
> >
> > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wn1s77/2023_day_22_in_review_sand_slabs/pbca50c/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pbca50c)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 22, 2026, 08:06 UTC

I like the Tetris/sand heap/flowing water type puzzles like these. For later-day puzzles they feel nicely accessible, with part 2s that can still be brute forced once you've got the simulation rules correct.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wn1s77/2023_day_22_in_review_sand_slabs/pbbqqs5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pbbqqs5)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 22, 2026, 12:51 UTC

I had a blast with this one. I solved it on release day, with only one hiccup: on part 2, my initial answer solved the example but was too high on my input. I eventually determined that the problem was that in the example, no two bricks touched in more than one position, but in my input, it is possible to have two horizontal bricks both in the x or both in the y orientation with an overlap of more than one unit. My code had been counting the upper brick once per each square of overlap, rather than deduplicating the overlap and counting the upper brick just once when the lower brick dominated.  It was not hard to use a radix sort along the z axis and a 10x10 height+id map to set up a graph where every brick knows the id of all brick(s) that it immediately touches both above and below.  Once the graph is created, part 1 is then O(n): for each brick, if it has only one brick below, then tag that support brick as being unsafe, and count how many were tagged.  My part 2 dominator algorithm is a naive O(nm) scan: for each of the n bricks, I simulate pulling that brick, then chase through as many as m children links towards the top of the tower (leaves of the graph) for each path that ends when there are no more children bricks above or when the child brick being visited rests on more than just the current parent brick being pulled, and counting the bricks visited along those searches; but at 1.5s runtime, I didn't feel the need at the time to try any algorithm more efficient.

And then, since it was the final day of the Allez Cuisine challenge prompts in the megathreads, I went to town munging the code into something [crazy](https://repo.or.cz/aoc_eblake.git/blob/HEAD:/2023/ayday22tway.m4yay). I pulled in as many of the other prompts from the month as I could, such as writing my code without any fifthglyphs, rewriting all words into Pig Latin, including an ad for Spam in the middle (written with both Morse code and Unicode braille glyphs), avoiding all if conditionals (control flow done completely by macro concatenation), and forking out to the shell to perform the more complicated math. That last one slowed runtime to 3.2s runtime, `m4 -Dataday=day22.input ayday22tway.m4yay`

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wn1s77/2023_day_22_in_review_sand_slabs/pbculv6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pbculv6)</sub>
