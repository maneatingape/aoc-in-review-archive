# \[2023 Day 3\] In Review (Gear Ratios)

`Other`

The Elf leads us to a gondola to get us up to the next sky island.  But naturally, it's not working and we need to fix it.  First by identifying the parts, and the by working out the gear "ratios".

That last bit was the other way I mentioned to my friend that you might try to mess with an AI... in the context of a fictional world like AoC, you can do things like define something as its opposite... try to quietly drop that "division" means multiplication and then just keep saying "division" right up to the final question.  And "ratio" does that here.  With the context, a human is going to be suspicious of dividing in an AoC problem and wandering into floating points... those create a lot of issues (even when when they're never an answer, the existence of float point native languages still influences integer solutions).  The idea being that an AI might need additional prompting to not do the normal real world things.

As for the input.  It's a 2D grid with some complexity in that it has some multidigit numbers on it (ie not one-cell objects).  It does play nice in a number of ways... mine has no special characters on the rim, no number adjacent to other numbers, and no gears with more than two numbers (or numbers with more than one gear).  Not having these makes things simpler, and also removes a bunch of potential bugs that beginners might stumble on.  Some languages have wrap-around array indexing and those have caught unsuspecting people before.  There is a test file in my directory that I think someone else made that tests things like that.  I pretty sure it's not mine, because I wouldn't have bothered creating a test for wrap-around... my grid reading template adds sentinels to the edges and I would not remove them for this problem.  It also tests things like a gear with two of the same number... seeing it, I can reverse engineer solutions that could have a bug with that, but that's not something my solutions would make me think of testing.  It also has `-21` on the grid... I suppose that would catch someone as a negative number.

The problem doesn't actually define what a "special character" is (only what it's not).  In my input those are: `# $ % & * + - / = @`.  Of particular interest is `/` which is ASCII 47, and between `.` (ASCII 46) and `0` (ASCII 48).  And so we have special characters before, after, and in-between the non-special ones.  And so I used "digit or ." for non-special, which has the De Morgan's Law negation of "not digit and not ." for special characters. 

As for solving this, you could look for the special characters, which take a single-cell and thus have a fixed pattern of neighbours to look for digits in.  But then you need to do a bit of code to search for the full number.

That last bit, made me decide from the start to go the other way... search for the numbers, calculate the neighbour box and search that for special characters (non-digit and non-period).  Because the part numbers are all horizontal, I can use regex in Perl to easily dig out all the ones on a line:

    while ($grid[$line] =~ m#(\d+)#g) {
        my $num = $1;
        my $x = pos($grid[$line]) - length($num) - 1;   # left edge of search block

        # Search surrounding block for parts and gears
        my $found = 0;
        foreach my $y ($line - 1 .. $line + 1) {
            my $str = substr( $grid[$y], $x, length($num) + 2 );

            $found = 1  if ($str =~ m#[^.0-9]#);
            push( $gears{$y, $x + pos($str)}->@*, $num )  while ($str =~ m#\*#g);
        }

        $part1 += $num if ($found);
    }

This is all keeping things very simple... as we scan the number as well as part of our neighbours.  The "trick" for part 2 being that, since we're doing things "backwards" for this (ie we're not the simple "find gear, count numbers" but finding the numbers first), we add the part number to a list that's in hash table keyed with the gear location.  Then at the end, we scan for gears with exactly two part numbers:

    my $part2 = sum map { product @$_ } grep { @$_ == 2 } values %gears;

One thing I like to do with Smalltalk solutions is to avoid regex.  Which here provided a little extra to do, as I extended SequencableCollection with:

    findRanges: aBlock [
        | res start |
        res   := OrderedCollection new.
        start := nil.
        self keysAndValuesDo: [:i :item |
            (aBlock value: item) ifTrue: [
                start ifNil: [ start := i ]
            ] ifFalse: [
                start ifNotNil: [ res add: (start to: i - 1). start := nil ].
            ]
        ].
        start ifNotNil: [ res add: (start to: self size) ].
        ^res
    ]

This is a nice general purpose method that takes a predicate `aBlock` and executes that as part of a state machine that collects the ranges in the collection where it's true.  It's such a nice extension that I added this to my Smalltalk AoC toolkit.

So this was a bit rougher than usual for a day 3... I seem to recall the "good dog/scary dog memes" evolved into a meme of "scary" on odd days, something which day 5 will also support.

⇧ **4** ⇩ (84% upvoted) · 💬 **14** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1w5zpvz/2023_day_3_in_review_gear_ratios/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1w5zpvz>

---

**💬 Comments** (14 archived) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 3, 2026, 09:17 UTC

I used the [fundamental theorem of software engineering](https://en.wikipedia.org/wiki/Fundamental_theorem_of_software_engineering) for this one. I map each co-ordinate that contains a digit to a pointer to the parsed value (e.g. "114" has 3 entries in the map pointing to a single object). Collecting all included part numbers is then running around the 8 neighbours for each symbol and collecting the pointers into a set to de-duplicate the entries.

Part 2 is a tiny extension on top of that.

<sub>⇧ **6** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w5zpvz/2023_day_3_in_review_gear_ratios/p7jkeim/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p7jkeim)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Sep 3, 2026, 14:02 UTC
>
> I saw the same thing in [/u/Maneatingape](https://www.reddit.com/user/Maneatingape/) 's repo and my old version wasn't really optimised so I thought I would also use indexing. For me that avoided a lot of double work. Now runs in [10.5 µs on an M4, 56.2 µs on a Pi5](https://github.com/ednl/adventofcode/blob/main/2023/03.c). A lot faster than 53 µs for MEA; one thing is I integrated the scanning for parts 1 and 2 so no double sweep of the whole input.
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w5zpvz/2023_day_3_in_review_gear_ratios/p7kvoce/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p7kvoce)</sub>
>
> > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 3, 2026, 14:37 UTC
> >
> > I stumbled across a neat compiler optimisation that I didn't know about. I was thinking about the "isdig" test and realised that testing a contiguous range like '0'-'9' could be done by subtracting '0' and checking if it's greater than 9.
> >
> > Turns out that's exactly what [GCC](https://godbolt.org/#g:!((g:!((g:!((h:codeEditor,i:(filename:'1',fontScale:14,fontUsePx:'0',j:1,lang:c%2B%2B,selection:(endColumn:1,endLineNumber:6,positionColumn:1,positionLineNumber:6,selectionStartColumn:1,selectionStartLineNumber:6,startColumn:1,startLineNumber:6),source:'//+Type+your+code+here,+or+load+an+example.%0Abool+isdig(const+char+c)%0A%7B%0A++++return+c+%3E%3D+!'0!'+%26%26+c+%3C%3D+!'9!'%3B%0A%7D%0A'), [Clang](https://godbolt.org/#g:!((g:!((g:!((h:codeEditor,i:(filename:'1',fontScale:14,fontUsePx:'0',j:1,lang:c%2B%2B,selection:(endColumn:1,endLineNumber:6,positionColumn:1,positionLineNumber:6,selectionStartColumn:1,selectionStartLineNumber:6,startColumn:1,startLineNumber:6),source:'//+Type+your+code+here,+or+load+an+example.%0Abool+isdig(const+char+c)%0A%7B%0A++++return+c+%3E%3D+!'0!'+%26%26+c+%3C%3D+!'9!'%3B%0A%7D%0A') and [MSVC](https://godbolt.org/#g:!((g:!((g:!((h:codeEditor,i:(filename:'1',fontScale:14,fontUsePx:'0',j:1,lang:c%2B%2B,selection:(endColumn:1,endLineNumber:6,positionColumn:1,positionLineNumber:6,selectionStartColumn:1,selectionStartLineNumber:6,startColumn:1,startLineNumber:6),source:'//+Type+your+code+here,+or+load+an+example.%0Abool+isdig(const+char+c)%0A%7B%0A++++return+c+%3E%3D+!'0!'+%26%26+c+%3C%3D+!'9!'%3B%0A%7D%0A') do with that code anyway!
> >
> > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w5zpvz/2023_day_3_in_review_gear_ratios/p7l3k4v/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p7l3k4v)</sub>
> >
> > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 3, 2026, 18:14 UTC
> > >
> > > This is a \_really\_ classic asm optimization which I have used at least since 1982 or 83. :-)
> > >
> > > I have still found that when the input is nothing but letters and digits, a single "if b <= b'9'" test is faster than the optimized "sub al,'0' / cmp al,9 / ja not\_a\_digit" combination.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w5zpvz/2023_day_3_in_review_gear_ratios/p7milc3/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p7milc3)</sub>
> > >
> > > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 3, 2026, 19:01 UTC
> > > >
> > > > Good to know! I've spent quite a lot of time staring at disasm over the last few decades, weird that it completely passed me by in all that time. Although in my defence we very rarely test hard-coded ranges in my field; they're almost universally data-driven.
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w5zpvz/2023_day_3_in_review_gear_ratios/p7mtr6x/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p7mtr6x)</sub>
> > > >
> > > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 3, 2026, 20:25 UTC
> > > > >
> > > > > We canonically used this transform on variable ranges as well:
> > > > >
> > > > >       sub al,bl ;; BL == lower limit
> > > > >       cmp al,bh ;; BH == range size
> > > > >        jae out_of_range
> > > > >     
> > > > >
> > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w5zpvz/2023_day_3_in_review_gear_ratios/p7nd9cv/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p7nd9cv)</sub>
>
> > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 4, 2026, 07:40 UTC
> >
> > I like your bit pattern test for gear ratios.
> >
> > I've been toying around with the idea of doing something like this for the neighbour de-duplication:
> >
> >     int uniqueNumberIndices[8];
> >     int uniqueNumberIndicesCount = 0;
> >     
> >     int lastSeenNumberIndex = 0;
> >     for (...) // possibly a manual loop unroll for neighbour offsets
> >     {
> >         int neighbourNumberIndex = numberIndices[neighbour];
> >         if (neighbourNumberIndex > lastSeenNumberIndex)
> >         {
> >             uniqueNumberIndices[uniqueNumberIndicesCount++];
> >             lastSeenNumberIndex = neighbourNumberIndex;
> >         }
> >     }
> >
> > Since the numbers can be parsed left-right, top-bottom and assigned incrementing IDs starting at 1, then we're looking for unique IDs from runs like { 0, 2, 2, 0, 0, 3, 0, 4 } where every non-zero ID is either the same or bigger than every non-zero ID preceding.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w5zpvz/2023_day_3_in_review_gear_ratios/p7qisc9/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p7qisc9)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Sep 4, 2026, 08:27 UTC
> > >
> > > Could be more suited to the indexing, yes. It seems simpler at least. The bit pattern was just something I retained from before when I did parts 1 and 2 separately and rescanned every number.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w5zpvz/2023_day_3_in_review_gear_ratios/p7qo6jf/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p7qo6jf)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Sep 3, 2026, 12:22 UTC
>
> Yeah, that works... you still need to find the numbers and worry about the duplication.  Which is part of why I chose focusing from the numbers.  
>
> I suppose another part of this in that I wasn't coding to the input... my solution was made to handle all sorts of things that aren't tested.  Part of that is in the interpretation of the question... I took that "sum of all of the part numbers" meant counting by the numbers and not the parts (which would be "sum of the numbers of the parts").  
>
> It's kind of like the board game Carcassonne's field scoring (I used to be quite good at it... I only like it 3-player though).  The early editions of the game (which I played a lot under), had a more complicated scoring.  To make things simple, at the end of the game, you get bonus points from the cities for placing farmers in the fields around them.  For the early scoring methods, you would consider the farms but only be able to score a city once.  So it made sense to go through looking at things city to city.  In the third version, that restriction was changed to make things simpler... if you won a field, you scored for every city next to it.  Making scanning field to field the better choice.
>
> So with this problem, the question is what do you do with a number with two adjacent symbols.  My assumption is that it's just counted once... both parts have the same part number, but we're not asked for the sum "by part", but the sum of "part numbers".  That could be seen as ambiguous, but it's also not part of the input.   Part 2 was nicely unambiguous about what qualifies as a gear ("exactly two part numbers").  I even made my own test case for part 2 that included a test for two gears between the same two numbers.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w5zpvz/2023_day_3_in_review_gear_ratios/p7kbdkm/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p7kbdkm)</sub>
>
> > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 3, 2026, 13:25 UTC
> >
> > Throwing everything into a set in C++ automatically de-duplicates everything, and since there's only ever one pointer per parsed number (even if it's repeated N times) it all nicely boils away with no complications. For part 2, the logic I'm using for the search is driven by the gear rather than the number, so it would also handle a part number next to two gears without any special case handling.
> >
> > I must admit, I didn't read any ambiguity with the part 1 specification. A part number is any number adjacent to a symbol: being next to two or more symbols doesn't create more numbers, so each number is only ever at most one part number. This is a very good reminder of the curse of knowledge though - I don't think there's any such thing as spec that's completely unambiguous to everyone who reads it!
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w5zpvz/2023_day_3_in_review_gear_ratios/p7knlpl/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p7knlpl)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 3, 2026, 13:46 UTC

Like [u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/) I did want to index every number across all the cells it occupies, it would simplify the part where a gear is looking for exactly two numbers, but I didn't do that, my Perl code was mostly hashes of all interesting cells.

For Rust I decided to create a flat grid of u16, large enough to cover the map plus a guard on all sides.

A single pass across the map populated this u16 grid, with the top bit set for all '\*' symbols, the next bit for other special byte values and the rest left as the original zero.

At the same time I created a vector of Number { val:u32, pos:u16, len:u16 } for all the numbers I found on the way. The struct was of course designed to fit perfectly in 8 bytes.

After this initial pass I iterated over the num:Vec&lt;Number> vector, for each such I called

  (p1,p2) = symbols\_around\_number(&mut grid, stride, num);

This function looked around each number (check\_grid\_pos(), first on the left side, then for each digit above and below, then the three position to the right. If any position had the top bit set (i.e a gear), then it would check the lower 14 bits: If zero then this was the first time this gear was the neighbor, so I deposit the current number in those bits, otherwise I calculate the product and return that.

Total runtime is 26.6 us on my Acer., exactly half of the 53 used by [u/maneatingape](https://www.reddit.com/user/maneatingape/)

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w5zpvz/2023_day_3_in_review_gear_ratios/p7ks71h/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p7ks71h)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 3, 2026, 14:50 UTC

I only had two commits for this puzzle: I got my two stars, and the runtime in m4 was fast enough (110ms) that I have never revisited it. But I didn't comment my algorithm, so I had to reverse engineer it today.  I did a single pass over the input file; each digit updated a map "n" of (left,right,index) tuples, where index was another map "N" containing the 1-, 2-, or 3-digit value of all digits from left to right (why I created N as a separate table, rather than directly updating its value *in* the n-tuple, seems fairly wasteful to me now that I'm re-reading the code, since "n" and "N" have the same number of entries), it also updated a grid "gn" for each digit to point to its tuple in "n". Each non-"." set eight values in a grid "gs" to mark neighbor positions of a symbol, as well as updating a list "g" containing a tuple of the three rows and center column if the symbol was "\*". Then part 1 was a matter of iterating through all tuples in "n" to check if either the left or right point coincided with a "gs" point; and part 2 was a matter of iterating through all points in "g" to count numeric neighbors. Given this neighbor layout:

    abc
    d*e
    fgh

For each row, I checked the point in the center, and if not part of a number, then checked both adjacent columns (ie. if(b) { neighbors\[count++\]=value\_at\_b } else { if(a) { neighbors\[count++\]=value\_at\_a }; if (c) { neighbors\[count++\]=value\_at\_c } } for the first row), which correctly handles all the cases where a single-digit number is directly above or below, a multi-digit number occupies both a diagonal and orthogonal position above or below, or two separate numbers (whether single- or multi-digits) occupy two diagonals with a "." or the "\*" in between. It was easy enough to augment part 2 += neighbors\[0\]\*neighbors\[1\] only when there were exactly two neighbors total, without having to check whether my input might ever have three neighbors (now that I've looked, it doesn't, so I could exploit that to optimize).

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w5zpvz/2023_day_3_in_review_gear_ratios/p7l6hjm/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p7l6hjm)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 4, 2026, 03:44 UTC

So today, I did an m4 golf. I easily got it under 10 lines, but grid walks are notoriously hard to squeeze down to the half-punchcard realm of five lines; I'm happy with 575 bytes and 30s runtime:

    define(d,$0efine($@))d(e,$0val($1))d(p)d(_,`ifelse($1,1,`d(s,`,$$1,e($$1-1),g(
    substr($2,$$1,1),')_(0,_(2,1,$3),_(4,,$3),1)',$1,0,`d(v,`n$$4 d(`n$$4')')e($3)
    e(p)',$3,0,$2,$1,2,`_(3,$2s($3))$4)',$1$6,3,`d($3,`,$2')_(2,$2,$4,$5$7)',$1,3,
    `d(`n$2',+$7)_(2,e($2+1),$4)',$1,4,`_(5,$2s($3).~)defn(f($3-141)f($3+141)e(
    $3-1),e($3+1)))',$1$6,5,`_(4,$2,$4)',$1,5,`_(4,_($5$7)$2,$4)',$3,,v($2),$2,
    $3,`_($1,$3,$4,$5,$6)',$1,*,`d(`p',p n$2*n$3)v($2)v($3)',v($2)v($3)v($4)v(
    $5)v($6))')_(1,..translit(include(I),d(f,`e($1-1),e($1),e($1+1),')#$
    ,++~d(g,`$1,translit($1,0-9$2),')),19741)

Hardcoded to actual inputs (s/141/11/g; s/19741/111/ for the example), and depends on inputs not using \~. The approach is two passes over the input: the first pass looks for digits, and ties grid points to the index of the number value shared by one or more grid points. The second pass looks for gears, and for each one looks up all 8 neighbor positions (although I assume that at most 5 non-empty positions matter - worked for my input and golfed a few more bytes that way), then proceeds to filter duplicates (assuming that \* have at most two neighbors, but other gears can have more than two). Any neighbor found is joined to a deferred text string for part 1, and any \* with two neighbors appends to macro p() with the product. The deferred string then does a pass of one-shot reads of all numbers reached by one or more gears (the first read resets the number to empty, so that any. later reads don't double-count).

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w5zpvz/2023_day_3_in_review_gear_ratios/p7pnd8g/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p7pnd8g)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 4, 2026, 18:03 UTC
>
> I spoke prematurely - some more haggling and I got it down to 470 bytes and 7.3 seconds runtime.  Quite satisfying to cut runtime by a factor of 4 while also shaving 20% of the file!
>
>     define(d,$0efine($@))d(p)d(s,`,$1,e($1-1),t(substr(.'translit(include(I),#$
>     ,++~)`,$1,1))')d(a,$1)d(e,$0val($1))d(t,`translit($1,~0-9,.),$1')a(`d(v,`n$1
>     d(`n$1')')e('a(d(_,`ifelse($3,0,,$1$5,,`d($3,`,$2')d(`n$2',+$6)_(,$2s($4)$6)',
>     $1,,``_(4,$5,$4)'_(,$4s($4))',$2,.,,$1,4,`_($2a(defn(f($3-141)f($3+141)e($3+2),
>     e($3))))',$3,,v($2),$2,$3,`_($1,$3,$4,$5,$6)',$1,*,`v($2)v($3)d(`p',+e(n$2*n$3
>     p))',v($2)v($3)v($4)v($5)v($6))')d(f,`e($1),e($1+1),e($1+2),')_(,s(19741)))))p
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w5zpvz/2023_day_3_in_review_gear_ratios/p7to9wj/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p7to9wj)</sub>
