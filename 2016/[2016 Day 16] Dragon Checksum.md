# \[2016 Day 16\] In Review (Dragon Checksum)

`Other`

Today we need to hide our meddling in the system by overwriting some disks with fractal data.  But the tricky bit is that we also need to provide a checksum for it.

First thing I do with magic numbers (like the space to fill here), is run them through `factor`.  And that shows that both parts factor to and bunch of 2s and a 17.  So the checksum will be 17 digits long.  The personal input is a seed bit string.  Mine is 17 digits long, and there's very good reasons to assume that everyone's is odd length (if not 17).  Mine also has an odd number of set bits... there's a reason that might be consistent too, but that's not as key.

Not that the reason why having an odd number of digits was important to my initial solution anyways.  Perl can easily reverse, translate, concatenate a string up to 40M in a blink.  The big part is in calculating the checksum, and the rules are XNOR applied to adjacent pit pairs, and then pairs of pairs, and so on... until the entire section is done.  Which is to say, it's like how I was calculating a parity bit for day 13, but we're getting the complement of it.  It's fitting... parity bits were originally created for checksums.

And so, basically, initial solution comes down to this for each LENGTH / 17 section:

    my $parity = 1;
    for (my $i = $start; $i < $end; $i++) {
        $parity ^= substr( $str, $i, 1 );
    }

Initiating parity to 1, gets us the complement.  This is programmer efficient... no real thinking, and it runs in just over 6s on old hardware.  So it's not a bad solution... especially if you just want to submit quick and have a script that's guaranteed to work for test and trying other things out.

First thing to target is the bottleneck, which is the parity loop... to see if we cut it down with something simple to start.  And first thing I noticed is that the seed string and it's reversed compliment are inverses of each other.  When they reflect, they turn into the other one.  And so they alternate with pivot bits between them.  But more than that, since they are complements of each other's bits, the total number of bits across a pair of them equals the length (ignoring the pivot for now).  And so, there's a reason for the seed having odd length... each pair toggles parity, and so the total effect on parity depends on if the number of pairs in a section is even or odd.  And so we can easily reduce our parity loop to about 1/18th the number of loops.  You just need to do the initial few in a section to get to pivot, then all the pairs can be quickly done, then you need to do the pivot bits in between (the bulk, but only 1/18 of the string), and finish with the tail (the bit from the last aligned to the end).  And so with that reduction, things run much faster (well under a second)... while still building the entire string to get all the single values we need.

Next experiment was done for my follow up initial Ruby solution (also done in C).  Write a function to return the dragon curve value at an index, instead of creating it.  As stated, the seed and the reverse compliment alternate in the output.  So a table and an index % 36 (twice the seed length + 1 (cause we're including a pivot) of the first iteration can look up everything except the pivot points which occur at indices `17 mod 18`.  So we need to work out that pivot sequence, and it's just the regular dragon curve that begins with a seed of "0" (because the 0 added in the first iteration undergoes the rules and transforms to that).

So we need a way to calculate that.  And what I did was notice that, since this a fractal, there's going to be the same alternating pattern of the "0" seed and it's reverse compliment ("1") on the even indices (0 mod 2).  And when you remove those, you just get the pivots, which is the same "0" dragon curve you started with (self similarity in a fractal, who would have thought?).  And that can be done endlessly.  And the these sequences have a pattern, the first is indices `0 mod 2` (as noted), then `1 mod 4`, `3 mod 8`, `7 mod 16`, etc.  In binary, numbers in these sequences will share the the same length run of 1s in the low bits, then a 0, and then, since the sequence alternates, the next bit up is the value you want.  Which is to say that if you have a number that's "10111101011X011", that's in the "mod 8" sequence, and the X is the value.  So for pivots all we need is to get the bit above the least significant 0.

In C, I did that with:

    return (!!(n & (~n & ~(~n - 1)) << 1));

This works because `n & ~(n - 1)` gives the least significant set bit.  By taking ~n in there, we get the least significant 0.  Then we shift it up 1 and us it as a mask against the original to select the bit we want.  Then `!!` turns that from some power of 2 to just 0 or 1.  (Side note: finding the last set bit also gives you all the 2s in factoring the number... which makes it convenient for calculating the length of the sections in this problem).

So with that in hand, putting it into the Perl solution instead of building the string... results in it taking 1 second longer.  Who would have thought a string manipulation language might be really good at string manipulating?  I could have probably bummed it down, but it didn't seem worthwhile... so I left the Perl solution with building the string and the Ruby/C solutions do it without.

BUT!  The story doesn't end there.  Because there's still those ~2M odd parity calculations tied to the pivot points.  And in revisiting it now, wouldn't it be nice to cut those out?  Like if we could directly calculate the parity of bits of the pivot sequence instead of just the sequence?  If you have that, you can get the parity of the bits in a range by `parity(end) ^ parity(previous end)`.  So you only need to do that calculation once per section (ie 17 times).  How to get that?  I looked at it a little bit, but ultimately just calculated the first bunch and looked things up on OEIS (there's Olympics to watch right now, so I'll save looking for my own function/method later), and found https://oeis.org/A255070, which is the number of right turns (the 1s), and is related to things like the number of runs in the binary expansion.  It also provides a way now to calculate it with hamming weight (aka bit count or popcount).

So we've gotten rid of all those pivot parity cases.  But wait!  There's more!  Because at this point it occurred to me (while watching curling) that I'd been only zooming in on the fractal... what about zooming out?  Because we just care about parity, the seed sections can be compressed to that bit.  And here, the length of the input being odd comes into play again... since that makes the parity of seed combined with its complement odd, that means that they must have different parities... alternating and making the sequence a dragon curve.  And if the seed has a parity bit of 0, then we've just wrote a function for the full data (we've got alternating 0/1s with the standard dragon curve in between them, meaning we've zoomed out to the same curve).  Except... as I stated way up at the beginning, my seed has a parity bit of 1.

So, we have another little problem... we need to relate the parity function of the '0' curve with the curve starting from '1'.  And as we've discovered, we know that they both have the same pivots and alternate the others (with opposite values there).  So the original goes 0,a,1,b and the one we want goes 1,a,0,b... and that repeats every four.  The only difference is that the one we want adds a parity bit on indices `0 mod 4`, but the original delays until `2 mod 4` to add the same bit... but they're both the equal after every four (1+a+b).  And so the change we need is to just add that early parity bit to results that are `0 or 1 mod 4`.

But, what about even length seeds?  They probably don't occur in inputs, but all my previous solutions could handle them.  With even length, the seed blocks and their complement must have the same parity.  So if the seed has 0 parity, we can just toss them all out and compress to the standard curve on the pivots.  But if it's 1, then the blocks keep flipping parity... the combined result alternating 1/0.  Which means the exact same adjustment we make for odd parity seeds works with both even and odd lengths!  We only need to compress the index to ignore the seed blocks when things are even (zoom in).

And so we finally have all the pieces for my current solution.

https://pastebin.com/f06mZ1NQ

This was an excellent little math puzzle to play with.  I really liked revisiting it.  I did skip out on a bit and look up a result from OEIS, but I figure there's probably some recursive/dynamic way to calculate it too (because of the fractal self similarity... which just keeps coming up).  It might not be as good, but I'm adding it as a TODO for later.

⇧ **1** ⇩ (57% upvoted) · 💬 **2** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1r642oc/2016_day_16_in_review_dragon_checksum/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1r642oc>

---

**💬 Comments** (6 archived; Reddit counted 2) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Feb 16, 2026, 08:31 UTC

[/u/askalski](https://www.reddit.com/user/askalski/): "I have no idea *why* it works, only that it *does* work." https://www.reddit.com/r/adventofcode/comments/5ititq/2016_day_16_c_how_to_tame_your_dragon_in_under_a/

<sub>⇧ **5** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r642oc/2016_day_16_in_review_dragon_checksum/o5ngzo1/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o5ngzo1)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 16, 2026, 11:51 UTC
>
> I had askalsi's link as a comment in my m4 solution written in 2021 (my original C solution in 2017 just brute-forced the string expansion, but m4 hits inherent quadratic performance when doing naive iterating over large strings). I'm glad to see it correlates to the closed form descriptions given in OEIS A255070 (the Mathematica one dated 2023 and the Prog one dated 2025) - and a nice reminder that OEIS is still growing knowledge
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r642oc/2016_day_16_in_review_dragon_checksum/o5o2uxk/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o5o2uxk)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Feb 19, 2026, 20:10 UTC

In between looking after my grandson on winter break and watching some Olympics (Norway is doing pretty well, as usual :-) ), I've been visualizing day16 in my head, and even written some Rust: My intention was to post a review but now you've beaten me to it!

(My original solution back then was of course Perl, where s = s + '0' + reverse(bitflip(s)) is very efficient, but it did take 5 seconds.)

I very quickly realized that I only needed to calculate the inverse/reversed version of my seed once, and that the final string had to be just a set of alternating (f,r) strings, with 0's and 1's between them.

I did try to calculate the boundary bits directly, but fell back on simply creating a sep:Vec&lt;u8> list of all those I needed. I.e effectively solving the original puzzle with an empty seed string.

BTW, since I did all this with bitmaps, the full 35M string needed less than 4.5 MB of memory, and I did the parity calculation with popcnt() on 32-bit chunks, so this was quite fast. I did consider skipping most of the actual string generation, just adding the parity bit for everything except the parts that straddle one of the 17-1=16 boundaries, but have not gotten around to it yet.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r642oc/2016_day_16_in_review_dragon_checksum/o6au0qu/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o6au0qu)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Feb 20, 2026, 12:10 UTC
>
> Yeah, Norway seems to have a lot of metals, but I rarely see them win any.  Because I watch pretty much every event on ice, but few on snow.
>
> My initial Perl solution took about 5s to brute force the parity with arithmetic.  The string building is nothing in comparison.  Which thinking about it was a mistake... I should keep using the string stuff to take things apart to do the parity.  Trying that just now with:
>
>     my $size = LENGTH & ~(LENGTH - 1);
>     foreach (1 .. LENGTH / $size) {
>         my $sect = substr( $str, 0, $size, '' );
>         $sect =~ s/0//g;
>
>         print 1 - length($sect) % 2;
>     }
>
> ... gets it down to just over 2 seconds.  Not bad for such a simple brute force.  I also really like the symmetry of building the string up and then ripping it apart for the answer.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r642oc/2016_day_16_in_review_dragon_checksum/o6eqkb4/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o6eqkb4)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Feb 20, 2026, 20:58 UTC
> >
> > All events on ice, but you haven't seen my club mate Ragne Wiklund taking three medals (S 3000,B 5000, S 1500) and Sander Eitrem a gold (5000)? I have run on several orienteering relay teams with Ragne's father! :-)
> >
> > PS. My original Perl checksum calculation did everything exactly as described, combining pairs of chars until odd remaining length: As brute force as possible?
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r642oc/2016_day_16_in_review_dragon_checksum/o6howpz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o6howpz)</sub>
> >
> > > **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Feb 21, 2026, 09:24 UTC
> > >
> > > I didn't say "none"... the fact is, in my perception Norway had 3 metals (the 1500 ran after, as did the men's curling bronze which Norway lost).  
> > >
> > > And, actually following the steps as given is definitely more brute force.  They are deliberately given in a way intended to obscure that it's just standard parity... giving people a chance to discover that "shortcut".
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r642oc/2016_day_16_in_review_dragon_checksum/o6kqnm1/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o6kqnm1)</sub>
