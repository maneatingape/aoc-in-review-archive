# \[2023 Day 8\] In Review (Haunted Wasteland)

`Other`

Today we get lost in an sandstorm and need to use "maps".  There's also the possibility our maps were made for ghosts.  And so we get a graph transversal type problem.

The input is in two sections.  A line at the top of R and L directions (in order, and repeat as long as needed), followed by a list of nodes.  The connections of the nodes are a pair, left and right. My input has just under 800 nodes, and the length of the directions is 293 (a prime number).

This puzzle was my quickest "start to part 2" solution of the year.  I really didn't do anything fancy.  In fact, for part 2, I didn't even code it until later the next day.  I know this because I still don't have a Smalltalk solution in the directory (but did do a quick dc for part 1)... which was curious enough, that I looked up in the Megathread to see if I commented on why.  And the answer was, it was nice a day so I took the opportunity to get out and do stuff.

As for what I did, I loaded the graph as a hash of hashes:

    foreach ($section[1]->@*) {
        my ($label, $left, $right) = m#(\w+)#g;
        $graph{$label} = {L => $left, R => $right};
    }

The second layer keys on L and R so I can just use the input string directions directly to move:

    while ($loc ne 'ZZZ') {
        $loc = $graph{$loc}{ $dirs[$steps % scalar(@dirs)] };
        $steps++;
    }

For part 2, I modified the script to verify that things were nicely looping for the ghosts.  Testing for each of the 6 starts, I "discovered the horrible secrets of desert ghosts".  Namely that the cycle lengths are all numbers with two prime factors: a two digit one and 293 (the length of the direction string).  So I just fed the 7 primes to dc to multiply them (to get the lcm) and pasted the result.  Later I wrote a script to do that work automatically.

The dc solution for part 1 was a quick job.   I think part of the reason I decided to do this one was because of 2021 day 12, where I did a graph transversal problem to maintain a streak of dc solutions.  This is a simpler graph to do and an easier walk:

        perl -pe's/[^A-Z\n]//g;s/(.)/ord($1)." "/eg' <input | dc -e'?zdsn[1-d3Rr:dz1<L]dsLx[0r[r256*3R+r1-d0<I]dsIx+]sN??[6lNx_4R3lNx:h?z1<L]dsLx[r]sr16i414141[rdln%;d3R;h10 6^~3R4C=rs.r1+rd5A5A5A!=M]dsMxrp'

So this was apparently a day off for me.  Checking weather history, the temperature got to 10C early and stayed there until after midnight.  Given some of the early problems, I was probably thinking that this was a good day to get a lot of stuff done before the actual harder days arrived.

⇧ **3** ⇩ (81% upvoted) · 💬 **9** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1wag2v9/2023_day_8_in_review_haunted_wasteland/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1wag2v9>

---

**💬 Comments** (9 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 8, 2026, 12:50 UTC

The inputs this day are nice. Before reading the megathread, I wrote my solution to be robust and detect all cycles assuming that there might be a prefix of unrelated steps before the cycle is entered.  Put differently, I had worried that the size of the cycle could be smaller than the size of the path from \_\_A to its corresponding \_\_Z, because the cycle would return to a point mid-path rather than to the \_\_A.  If so, finding the step where those loops still converge despite the unrelated prefix is still possible (the Chinese Remainder Theorem comes to mind); but my git commit mentioned being pleasantly surprised that all 6 of my paths ended up detecting a cycle that included the \_\_A node and therefore no prefix, and even better that each such cycle was a prime number multiple of iterations through my left/right steps (also prime at 307), making the LCM computation nicer (no 64-bit divisions necessary). I later confirmed it by the megathread that everyone's input is this nice; which meant that I later simplified my code to just run each \_\_A node until it first hits a \_\_Z node, divide that step count by the length of my direction line to get the prime number, then multiply those 6 numbers and the direction line length, with all my cycle detection ripped out.

<sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wag2v9/2023_day_8_in_review_haunted_wasteland/p8jcskf/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8jcskf)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Sep 8, 2026, 15:38 UTC
>
> Yep.  I just did a Smalltalk version, and before putting in loop detection I ran a test as a baseline without.  It gets the right answer, because there's no prefix and the first Z an A finds is the correct one at the correct number.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wag2v9/2023_day_8_in_review_haunted_wasteland/p8kcaed/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8kcaed)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 8, 2026, 19:34 UTC
> >
> > That did worry me quite a bit when I wrote the code originally, I'm pretty sure I started out looking for loops that got to the same node while at the same offset in the direction list, but then realized that the Z was in fact found after an integral number of direction loops.
> >
> > Instead of looking for loops (since the input is so nice), would it be possible to simply look for any Z located on a direction wraparound? It would of course run significantly faster!
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wag2v9/2023_day_8_in_review_haunted_wasteland/p8luvki/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8luvki)</sub>
> >
> > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 8, 2026, 19:57 UTC
> > >
> > > Yep - I just sped up my answer from 400ms (follow the actual left/right path one node at a time until hitting a Z node) to 20ms (follow both nodes at a time - this expands to 4 candidates for the next round of the BFS, but after reducing duplicates, that collapses 2 and 2 or 3 and 1 back into just 2 unique candidates for the next round). Which means I never even check left vs. right, only for the length of the first line.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wag2v9/2023_day_8_in_review_haunted_wasteland/p8m0871/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8m0871)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Sep 9, 2026, 08:01 UTC

I know it's "solve the puzzle with the input you got" but I didn't figure out that a L/R walk wasn't even necessary. So that does feel a bit disappointing. Runtime was already around 150-200 µs with full generality but now it's just ridiculous: 2.3 µs on an M4: https://github.com/ednl/adventofcode/blob/main/2023/08.c

That's almost 10x as fast as [/u/Maneatingape](https://www.reddit.com/user/Maneatingape/) 's [solution](https://github.com/maneatingape/advent-of-code-rust#2023). Aside from an M4 vs M2 which should account for about 25-33% of the gains, the differences are: no hash sets but wildly space-inefficient direct index arrays, bit array for "seen", no LCM because all numbers are prime, very fast queue without e.g. overflow checking, and hyper-specific parsing. Otherwise it's exactly the same BFS.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wag2v9/2023_day_8_in_review_haunted_wasteland/p8pf4o4/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8pf4o4)</sub>

> **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Sep 9, 2026, 08:30 UTC
>
> This is neat! Using the third character as the MSB in the hash, to make detecting trailing 'A' or 'Z' faster is a nice touch.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wag2v9/2023_day_8_in_review_haunted_wasteland/p8pihb3/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8pihb3)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 8, 2026, 09:03 UTC

I did more or less the exact same thing as you, Perl does lend itself very nicely to using hashes for almost anything. :-)

I did actually optimize it a little bit by doing a transliterate on the direction string, turning LR into 01, and saving the two paths in a two-element array: This way I replaced two hash objects with a single array.

When I reread my code yesterday, with the intention to write a fast Rust version, I decided early on that would use the same model, except that when I looked at my code it seemed as if the direction length wasn't part of the individual loop detections. (I was wrong here of course!)

This means that the Rust is still just pseudocode:

A fast hash to convert all the node names into indices, with a flag bit to mark all target nodes, then each line ends up as a struct { lr:\[u16;2\], curr:u16, seen:u8, target:u8 } so that traversing the directions becomes

      d = directions[pos] as usize; pos += 1;
      curr = node[curr].lr[d] as usize;

This could compile into

This would be 3 clock cycles/iteration, with the direction wrapping around handled on the outside of the inner loop.  

      movzx rdx, byte ptr directions[rsi]
      inc rsi
      add rdx,rdx ;; or shl rdx,1
      movzx rax, word ptr node[rax*8+rdx]
    

In order to avoid the need for a left shift of rdx, it would be easy to instead turn LR into 02, or by having the lr\[\] array loaded with offsets (index\*8) instead.

     movzx rdx, byte ptr directions[rsi]
      inc rsi
      movzx rax, word ptr node[rax*8+rdx]

  
This could drop the time to just two clock cycles, but then we need to add the time to check for a previously seen node.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wag2v9/2023_day_8_in_review_haunted_wasteland/p8ifqbn/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8ifqbn)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Sep 8, 2026, 15:46 UTC
>
> Yeah, when I did my Smalltalk version, dictionaries are expensive, so I did change the left/right to an Array (in Perl it's pretty painless and that sort of thing makes for pseudo-structures that can make things easier to read and debug).  My translation for the letters is:
>
>     dirs  := sections first first asArray collect: [:chr | chr value // 41].
>
> Because Smalltalk arrays are base-1 indexed, and this makes L (76) and R (82) the correct values.  I also got reminded that streams are base-0 indexed, because I decided to not deal with "mod with residue on [1,N]" on the directions, but just put a ReadStream on it, and reset the position on `atEnd`.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wag2v9/2023_day_8_in_review_haunted_wasteland/p8ke4ma/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8ke4ma)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 9, 2026, 02:17 UTC

Since the inputs were nice, I did another code golf today. 20ms runtime and 329 bytes for `m4 -DI=file day08.golfm4`:

    define(d,$0efine($@))d(b,`$2_(*(_(,1,c$1A,2)),$1)$3)')d(s,$0yscmd(bc<<<"$1$2
    $1$3"))s(translit(i(include(I)),.d(_,`ifelse($2,AA,`$1,$1',$#,2,`,$1',$1$#,1,
    `)',$1$4,$5,`_(,$2,$3,$5,$7,$6,$8)',$3$6,22,`_(,1+$2,c$4,c$5)',$#,1,`translit(
    `d(cABC,index(JOZ,Z)`,HIJ,MNO')_(AB,,C)_(',A-P,$1)',$3,A,`b($1,',$2)')
    ,()d(i,`len($1),_(d('))

Okay, I ended up using bc to do the final 64-bit multiply (I could have used $(()) instead, but that is more bytes); and this depends on GNU m4's translit ranges. But the reason it is so fast is that I coded up a BFS of two nodes at a time, with \_(,steps,idx,left,right,idx,left,right) doing deduplication among the 4 entries of the two current nodes to find the next two unique nodes; there are no mentions of L or R in the solution, because breaking down the first line does not change the answer. The final syscmd looks like this (truncated to avoid revealing the rest of my answer):

    m4trace: -1- syscmd(bc<<<"307*(1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1)
    307*(1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1)*(1+1+1+1+1+...

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wag2v9/2023_day_8_in_review_haunted_wasteland/p8o31o2/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8o31o2)</sub>
