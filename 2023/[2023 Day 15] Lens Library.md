# \[2023 Day 15\] In Review (Lens Library)

`Other`

Following the newly focused beam we get to a large facility on the side of the largest mountain on the island.  There we find the panicked reindeer that apparently hit the button that summoned us.  Putting on goggles and a hard hat, we get lead to the room with the lens used for focusing, and need to arrange them at part of initialization to start up lava production.  And we've turned around and are now going down on the ASCII art map.

The input for this one is one huge line (mines almost 22900 bytes).  The problem nicely warns people that are copy-pasting inputs to be careful.  The string is a list of comma separated instructions, which are a label, an operator, and number (for =).  Part one is writing a very simple function to hash a string (the Holiday ASCII String Helper algorithm).  With that tested and working, we then implement a hashmap (Holiday ASCII String Helper Manual Arrangement Procedure) with it.  All in the guise of putting lens into boxes.

This was a classic "do the job" type problem.  If you've been using a language without built-in hashes, you may have written similar a few times.  One slight quirk is that in part 1 you hash the full instruction, and in part 2 you only need to hash the label (it's a little thing for if you're trying to do both in one solution).  Perl and Smalltalk both have hashmaps, but the also have nice lists as well, so managing those for the collisions isn't hard either.  You do the hash, you look for label in the list at that box, and then splice, push, or set for Perl.  For Smalltalk, it's:

    box   := label reindeerHash + 1.
    found := (boxes at: box) detect: [:l | l key = label] ifNone: [nil].

    (oper = $-) ifTrue: [
        found ifNotNil: [ (boxes at: box) remove: found ].
    ] ifFalse: [
        focus := (step at: 3) asInteger.
        found ifNil:    [ (boxes at: box) add: (label -> focus) ]
              ifNotNil: [ found value: focus ].
    ]

One nice thing is that Smalltalk has base-1 indexing, so after the quirk of adding 1 to the hash to get the right box, everything is exactly at the index values you want for calculating the answer.

The hash function is simple, so I did do a quick dc solution for part 1 (list of lists would be a bit of mess, but not impossible):

    rev input | perl -pe's#(.)#ord($1)." "#eg' | dc -e'[s.+0d]sS44?0d[3Rd44=S+17*256%z2<M]dsMxrp'

Still using the `?`, but it's only used here to put the input over top of a `44` (the ASCII value of comma, to make all instructions end with one).  So it still works with the new version of dc, but it print the entire input as well.

This is clearly a bit of a break day.  It was a Friday in 2023, so it was probably a good day for some people to get things in order before the weekend problems arrived.

⇧ **6** ⇩ (88% upvoted) · 💬 **12** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1wgroxm/2023_day_15_in_review_lens_library/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1wgroxm>

---

**💬 Comments** (13 archived; Reddit counted 12) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Sep 15, 2026, 08:17 UTC

> If you've been using a language without built-in hashes, you may have written similar a few times

Exactly. So yes, I just followed the instructions in a really basic way: every "box" is a small static array (I chose 8, my input needed only 6), the elements are structs of a self-made "label" hash as key and the "focal length" number as value. Looking up is simply checking all keys. Adding at the end is straightforward, the only tricky part is removing from the middle which I solved by a `memmove` one down of all the larger elements.

    // Remove lens from box
    static void rem(const u32 box, const u32 label)
    {
        for (u8 i = 0; i < count[box]; ++i)
            if (lens[box][i].label == label)
                memmove(&lens[box][i], &lens[box][i + 1], (--count[box] - i) * sizeof (Lens));
    }
    // Insert lens into box
    static void ins(const u32 box, const u32 label, const u8 focal)
    {
        for (u8 i = 0; i < count[box]; ++i)
            if (lens[box][i].label == label) {
                lens[box][i].focal = focal;  // replace
                return;
            }
        lens[box][count[box]++] = (Lens){label, focal};  // append
    }

Interestingly, I initially forgot to reset the count array (how many lenses per box) between timing loops, even though I especially made it a separate array for easy resetting..., and it still worked because everything gets inserted and removed so many times. But it was a little faster when I did reset between loops. (The `count` array is only u8 to speed up this reset.) Runs in 13 µs on an M4, 21 on an M1, 81 on a Pi5. https://github.com/ednl/adventofcode/blob/main/2023/15.c

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wgroxm/2023_day_15_in_review_lens_library/p9x2ogw/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9x2ogw)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 15, 2026, 08:27 UTC
>
> [u/ednl](https://www.reddit.com/user/ednl/) Why are you not returning immediately after finding and removing an entry? You do so when you replace a value in the ins() function...
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wgroxm/2023_day_15_in_review_lens_library/p9x3vss/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9x3vss)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Sep 15, 2026, 08:36 UTC
> >
> > Bug!
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wgroxm/2023_day_15_in_review_lens_library/p9x4www/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9x4www)</sub>
> >
> > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 15, 2026, 11:46 UTC
> > >
> > > I'm tempted to borrow a trick from the default Rust (and C++?) hashmap implementation, where SIMD is used to very quickly look for a possible target within 16 (actually 15?) slots. They use one byte from each slot as the first discriminator, I would store the first 4 (null-padded if shorter) bytes in an 8-element array, with any surplus in a secondary array.
> > >
> > > In that primary array (which might be enough, I haven't checked my input), I would take a new incoming key and extract the same first 4 bytes, then splat() it across the 8 slots in a 32-byte SIMD register before testing against the current contents. If this is a miss, then the main part is done for deletes and for adds, for updates I'll have to check the remaining parts of the key before inserting the new value.
> > >
> > > ...
> > >
> > > I checked, I have a bunch of keys of up to 6 characters, the most entries in any hash bucket is also 6.
> > >
> > > If I compress the key (while hashing it to a byte value) to 6\*5 bits, then it fits easily in a 32-bit slot, and 8 of them (leaving a pair of spares) in that SIMD register.
> > >
> > > The secondary table will then just be the lens value, also stored as 32 bits for proper alignment.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wgroxm/2023_day_15_in_review_lens_library/p9xue6w/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9xue6w)</sub>
> > >
> > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Sep 15, 2026, 12:02 UTC
> > > >
> > > > > If I compress the key (while hashing it to a byte value) to 6*5 bits, then it fits easily in a 32-bit slot
> > > >
> > > > This is what I did, too:
> > > >
> > > >     for (; *c >= 'a'; c++)
> > > >         label = label << 5 | (*c & 31);  // max 6 chars
> > > >
> > > > I defined the data as u32 and u8 but that just means the compiler automatically aligns it as 2x u32:
> > > >
> > > >     typedef struct lens {
> > > >         u32 label;
> > > >         u8 focal;
> > > >     } Lens;
> > > >
> > > > No SIMD or other hash-indexing tricks!
> > > >
> > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wgroxm/2023_day_15_in_review_lens_library/p9xx1q5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9xx1q5)</sub>
> > >
> > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 15, 2026, 12:31 UTC
> > > >
> > > > I started by writing a scalar version of the SIMD code, with each lens box defined as
> > > >
> > > >     #[derive(Clone, Copy)]
> > > >     struct Onebox {
> > > >         tags:[u32;8],
> > > >         vals:[u32;8],
> > > >     }
> > > >
> > > > I have no counter for the contents of each box, I'm just using an entry with a zero value as the terminator.
> > > >
> > > > The code to upsert an entry ended up like this
> > > >
> > > >             else { // op == b'='
> > > >                 let v = input[i]; i += 1;
> > > >                 h1 = hash(v, h1);
> > > >                 let v = (v - b'0') as u32;
> > > >                 for t in 0..tags.len() {
> > > >                     if tag == tags[t] {
> > > >                         vals[t] = v;    // update
> > > >                         break;
> > > >                     }
> > > >                     if vals[t] == 0 {
> > > >                         tags[t] = tag;  // insert
> > > >                         vals[t] = v;
> > > >                         break;
> > > >                     }
> > > >                 }
> > > >             }
> > > >
> > > > The resulting code is twice as fast as before, but still a long way down to your 12 us!  
> > > >
> > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wgroxm/2023_day_15_in_review_lens_library/p9y28su/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9y28su)</sub>
> > > >
> > > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 15, 2026, 15:12 UTC
> > > > >
> > > > > A final surprise:
> > > > >
> > > > > During development, I had an assert!() on the valid inputs:
> > > > >
> > > > >                 h2 = hash(b, h2);
> > > > >                 assert!(b >= b'a' && b <= b'z');
> > > > >                 let t = (b & 31) as u32;
> > > > >                 tag = (tag << 5) | t;
> > > > >
> > > > > Commenting out that assert!() seemed to make it consistently 2-4 us slower!
> > > > >
> > > > > Something in the compiler must take advantage of the assert, possibly using it as license to not check som possible overflow condition, except I can't see how/why:
> > > > >
> > > > > The update of tag would overflow if the input had 7 or more characters, but it is OK for an unsigned shift left to just dribble bits off the top, so it should not matter.
> > > > >
> > > > > Maybe I should try godbolt...  
> > > > >
> > > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wgroxm/2023_day_15_in_review_lens_library/p9z0u2a/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9z0u2a)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 15, 2026, 07:34 UTC

As you write, the Perl solution was very straight-forward, just a splice() operation when a lens slot had to be removed.

My Rust version (which I wrote yesterday) taught me a lot in order to make it possible to use the input string in-place as the lens tags, mostly about Box::leak() to turn the just-read input into 'static storage.

I also had issues when initializing the 256 lens boxes, I wanted to avoid an explicit loop filling in a Vec.

  `core::array::from_fn()` allowed an effectively static initializer.

The final step was to create the two hashes at the same time, basically adding the '-' or '=N' to the part2 hash.

Final runtimes are 68.9 and 105 us for Acer/Surface. This is in the same ballpark as [u/maneatingape](https://www.reddit.com/user/maneatingape/) so possibly similar solutions?

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wgroxm/2023_day_15_in_review_lens_library/p9wxv20/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9wxv20)</sub>

---

**[u/Boojum](https://www.reddit.com/user/Boojum/)** · Sep 15, 2026, 07:37 UTC

Ah, yes.  I remember this one.  The one that basically leads you to build a simple hashmap implementation from scratch.

> The problem nicely warns people that are copy-pasting inputs to be careful.

I vaguely recall some systems/browsers/etc. once having a limit on line lengths in clipboards.  Or something like that.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wgroxm/2023_day_15_in_review_lens_library/p9wy706/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9wy706)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 15, 2026, 08:36 UTC

For my input the maximum part 2 identifier is 6 characters, all lower case, and the maximum power is 9. That means we should be able to pack both the ID and the power into a single 32-bit integer, which should help with data shuffling, although it does come with the extra cost of either % or / to pull out the ID when searching.

It looks like, for my input at least, the IDs are still unique when truncated to 5 characters, so that gives me options for packing \[ID:power\] into \[24:8\] if I'm willing to sacrifice a little bit if generality - and I strongly suspect all inputs have the same property anyway.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wgroxm/2023_day_15_in_review_lens_library/p9x4woh/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9x4woh)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Sep 15, 2026, 09:01 UTC
>
> The identifiers also don't include any vowels (including y and w (gotta protect against Welsh)), to avoid looking like a language and getting auto-translated.  
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wgroxm/2023_day_15_in_review_lens_library/p9x7rpv/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9x7rpv)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 15, 2026, 10:44 UTC

I remember this one. With named storage, m4 solves it in under a second. But the megathread encouraged alternative solutions with language minimalism - so I [wrote an m4 solution](https://www.reddit.com/r/adventofcode/comments/18lcbnt/2023_day_15_both_parts_m4_solution_in_2/) using only a single define and 727 bytes. With all state kept in unnamed parameters between millions of recursive calls, that meant m4 was doing O(n) parse work per call of an O(n(<sup>2))</sup> algorithm for list updates -  it took over 23 minutes of runtime and over half a terabyte of parsed data when traced.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wgroxm/2023_day_15_in_review_lens_library/p9xkq6s/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9xkq6s)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 20, 2026, 17:32 UTC
>
> 23 minutes and no variables is a long time; I re-golfed this one using variables, and now it completes in 350ms and 573 bytes:
>
>     define(i,def$0ne($@))i(S,`$2,shift(shift(shift($@)))')i(T,`translit($@)')i(
>     F,`T(defn($1),.,`,')')i(e,+$0val(($1)*17%256))eval(T(_(include(I)),(,)
>     i(_,`ifelse($2,256,,$1,+,`_(~,1*-~$2,F(+$2))_(+,incr($2))',$1$3,~,,$1$2,,`)
>     eval(_(+,0)',$#,1,`T(r(z,r(y,r(x,r(w,r(v,r(u,r(t,r(s,)))))))),r-z,_$1)_(',
>     $1,~,`+a$3*$2_(~,-~S($@))',$1,,$2,$1,-,`i($2,_(!,$3,F($2)))e(45$2)',$1$3,!,
>     ,$1$2,!$3,`_(!,S($@))',$1,!,`$3._(!,S($@))',$1,=,`$@',$2,=,`i(`a$4',$1)i(
>     $3,_(@,$4,F($3)))e($1+48e(61$3))',$1$3,@,$2.,$1$2,@$3,`$2._(!,S($@))',$1,@,
>     `$3._(@,S($@))',`e(0r36:$1+87$2),$3$1')'),()))))
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wgroxm/2023_day_15_in_review_lens_library/pazznxy/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pazznxy)</sub>
