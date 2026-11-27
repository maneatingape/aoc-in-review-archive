# \[2023 Day 9\] In Review (Mirage Maintenance)

`Other`

As the sandstorm clears we find the maps lead to an oasis.  There's a hang glider here to get up to the next island, but we'll need the sun to rise to create an updraft first.  And so we decide to spend our time studying the oasis.  Collecting data, we want to do some interpolation, and so we get to work with [finite differences](https://en.wikipedia.org/wiki/Finite_differences) and discrete Taylor series.

My time for part 1 was just under an hour.  Part of that was a late start and a bug where I took the opportunity to get ice cream (I remember this... the bug really was nothing, I just wanted some of the ice cream I had bought the day before as a debugging snack for later days).  And a chunk of time was spent just making sure I could still work out a polynomial interpolation like this by hand (the third line in the test is f(x) = 1/3 x<sup>3</sup> \- x<sup>2</sup> \+ 11/3 x + 10).

But then I realized that I hadn't even seen part 2 yet, and quickly coded up a part 1... it was a good opportunity to use the chain operator I had built in past years again:

    do {
        $i++;
        $table[$i] = [chain {$_[1] - $_[0]} $table[$i-1]->@*];
    } until (all {$_ == 0} $table[$i]->@*);
    
    $part1 += sum map {$_->[-1]} @table;

Then I saw part 2, and had one of the quickest turn arounds of the year with this diff:

    18c18
    <     my @table = ($list);
    ---
    >     my @table = ([reverse @$list]);

I did do a combined version after that using this for part 2 (after the part 1 line):

    $part2 += reduce {$b - $a} reverse map {$_->[0]} @table;

For Smalltalk, I used the alternating sum trick to do that difference reduction:

    [row conform: [:n | n = 0]] whileFalse: [
        " Part 1 is sum of lasts, part 2 is alternating sum of firsts "
        part1 := part1 + row last.
        part2 := part2 + (mult * row first).
        mult  := mult negated.
    
        row := row chain: [:a :b | b - a].
    ].

A key benefit of this approach being that it just keeps only one working copy of the row instead of the whole table, and calculates the answer in parts as it goes.  This is useful because, with the input being all numbers, I wanted to do a dc solution.  It does have negative numbers in the input though, so I needed to convert the unary - to \_.

    tr '-' '_' <input | dc -e'0?[zsn[z:az1<L]dsLxln[dd;ad5R+_4Rr[1-d;ad4Rr-3Rd_3R:ad0<J]dsJx*+1-d1<I]dsIx*?z1<M]dsMxp'
    
    tr '-' '_' <input | dc -e'0?[zsn[zlnr-:az1<L]dsLxln2-[dd;ad5R+_4Rr[1-d;ad4Rr-3Rd_3R:ad0<J]dsJx*+1-d1<I]dsIx*?z1<M]dsMxp'

Like all the other dc this year, it's embracing `?`. Which is very handy here for separating the lines... because 0 and -1 are in the input, and numbers go up to 8 digits in magnitude (making choice of a delimiter to insert inconvenient... ? avoids that). 

And so we have what's really quite a nice and simple problem with finite differences and sequences.  There really was no need to get into Newton polynomial interpolation and discrete Taylor series, but you could if you really wanted the full answer.

⇧ **4** ⇩ (100% upvoted) · 💬 **7** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1wbd4ob/2023_day_9_in_review_mirage_maintenance/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1wbd4ob>

---

**💬 Comments** (7 archived) · Sort by: **Top**

---

**[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Sep 9, 2026, 07:29 UTC

Both parts can be [computed in a single pass](https://github.com/maneatingape/advent-of-code-rust/blob/main/src/year2023/day09.rs), by multiplying the numbers in each row by [binomial coefficients](https://en.wikipedia.org/wiki/Binomial_coefficient).

The coefficients depend on the how many numbers are in each row, but since each row is the same length, can be computed once up front and reused for each row.

<sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wbd4ob/2023_day_9_in_review_mirage_maintenance/p8pbgf5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8pbgf5)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 9, 2026, 07:49 UTC
>
> That's a trick I would not have stumbled over on my own!
>
> I thought my Rust code looked pretty nice, with a custom Vec&lt;i64> parser up front, then flipping between two arrays as I was calculating the differences and saving the first value in each line in a separate first:Vec&lt;i64>. The predicted next term after the last in the input can of course be calculated as we go.
>
>   
> Anyway, this code started out this morning as a direct translation from Perl (20 ms) at 280 us, then dropped to just under 80 as I got rid of repeated Vec<> memory allocations. This is still 4 x longer than your single-step solution!
>
> BTW, when I run cargo bench year2023::day09 your code takes just 16.5 us on my machine, so almost 5 x faster.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wbd4ob/2023_day_9_in_review_mirage_maintenance/p8pdraz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8pdraz)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Sep 9, 2026, 08:07 UTC
>
> Yeah, with Newton interpolation and such it's all about binomial coeffients.  So it doesn't surprise me that is collapsed like that.   I just didn't bother looking further, because the script responds immediately and so I could bow out of thinking more about Discrete Calculus and summations.  
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wbd4ob/2023_day_9_in_review_mirage_maintenance/p8pfthi/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8pfthi)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 9, 2026, 09:09 UTC
>
> Maybe interesting to some of you: When parsing numbers that can be negative, like the current task, I tried three different approaches:
>
> a) sign = false; if inp\[i\] == b'-' { sign = true; i += 1;}
>
> b) sign = 1; if inp\[i\] == b'-' { sign = -1; i += 1;}
>
> c) sign = 0; if inp\[i\] == b'-' { sign = -1; i += 1;}
>
>   
> followed by
>
> a) if sign {n = -n;}
>
> b) n \*= sign;
>
> c) n = (n \^ sign) - sign;
>
> Of these three (a) and (b) turned out to run at effectively the same speed on this input where almost all the numbers are positive, so that the branch is correctly predicted.
>
> (c) was marginally slower than (b9 which surprised me since it should be exactly two clock cycles with no possible branch misses, while the integer MUL should take at least three cycles!
>
> I have not checked Godbolt, but it is possible that all three of the initial checks compile into branchless code, and the same is also possible for (a) in the last part.
>
> It is in fact legally possible for a compiler to turn (b) into (a) and make both branchless:
>
>       mov al,[rsi]
>       xor rbx,rbx
>       cmp al,'-'
>       sete bl
>       add rsi,rbx   ;; Update index if needed
>       mov al,[rsi]
>
> and ending with
>
>       xor rcx,rcx
>       sub rbx, rax ; -n
>       test bl,bl
>       cmovnz rax,rbx
>
> but since we had so few negative numbers, I would expect branch predicting the first '-' test to be skipped and the same for the final negation to have been faster?
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wbd4ob/2023_day_9_in_review_mirage_maintenance/p8pn036/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8pn036)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Sep 10, 2026, 10:06 UTC
>
> Having completed a interpolation based solution, I took a look at yours, and I see that you dealt with the sign parity issues with just taking the abs at the end and assuming that any negative is a case where you did the signs backwards.  It's probably a safe assumption that all inputs sum to positive answers.  The problem is mentioned in the comments, but I thought I'd mention it here because it's similar to day 6, where there was a factor because even and odd are different symmetrically.
>
> I decided to take that abs assumption and abuse it to make some short dc solutions:
>
>     tr '-' '_' <input | dc -e'?[zsn1[zdlnr-2+r1r-3R*r/d3R*l1+s1z1<I]dsIxs.?z1<M]dsMxl1d*vp'
>
>     tr '-' '_' <input | dc -e'?[zsn1[d3R*l2+s2zdlnr-1+r_1*3R*r/z1<I]dsIxs.?z1<M]dsMxl2d*vp'
>
> No pre-calculating a table here (so the lengths can all be different).  The coefficients are just calculated along side in the same pass.  For part 1, I accumulate after calculating the coefficient, for part 2, I do it before (if this seems backwards, it's because the input is put on a stack so we do things backwards).
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wbd4ob/2023_day_9_in_review_mirage_maintenance/p8x7fos/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8x7fos)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 9, 2026, 11:17 UTC

My git notes mention that after getting my stars, I saw two interesting optimizations mentioned in the megathread. One was using Lagrange interpolation with binomial coefficients (maneatingape demonstrates that), but which I didn't pursue in m4 since 20! does not fit in 32 bits. The other was the observation that instead of computing sum(reduce(row)), you can compute reduce(sum(row)) for the same answer. It was far faster to do 20 column-wise sums of the terms of each row, O(r\*c), and only then worry about the differences between the column summations to extend left and right by one more term O(c\*c) (overall O(c\*(c+r)) effort), than it was to extend each row individually and then add those results (overall O(c\*c\*r) effort).

This one was also a nice golf. 349 bytes and 2.2s runtime (compared to the 50ms runtime of my fast solution, since this one did line at a time effort)

    define(_,`ifelse(index($1,^),0,`shift(shift($@))',$1,%,`translit($2,$3
    ,(,))',$1,=,`eval($2)',$1,~,`($5+$3),($2-$4)',`$1$2',+,,$1,+,`_(,_(%,
    $2,* )),_(+,_(^$@))',`$1$2',>,`) _(=,',$1,>,`+$2_(>,_(^,_(^$@)))+$3',
    $1$4,,`$2,$3',$1,,`_($2,_(=,$3- $2),_(^$@))',$4,,`_(~,$1,_(,$2),$3)',
    `_($1,`$2,_(=,$4- $3)',_(^,_(^$@)))')')_(=,_(>,_(+,_(%,include(I),*))))

Yeah, that's some fairly dense topographical line noise.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wbd4ob/2023_day_9_in_review_mirage_maintenance/p8q3t8t/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8q3t8t)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 10, 2026, 03:32 UTC
>
> The pure functional solution with no named storage was fun, but introducing those let me golf further to 265 bytes:
>
>     define(_,`ifelse($1$2,~0,`) eval($4',$1,~,`defn($2)_(~,decr($2),-
>     $3,$4$3defn(0)_(-,0,$2))',$2,,`_(~,20)',$3,,`define($1,+(defn(
>     $1)+$2))_(eval(-~$1%21),',$1$2,-$3,,`define($2,+eval(-defn($2,incr(
>     $2))))_(-,incr($2),$3)')')eval(_(0,translit(include(I),()
>      ,(()))))
>
> this time, hard-coded to input files (s/20/5/ and s/21/6/ before trying on the example file).
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wbd4ob/2023_day_9_in_review_mirage_maintenance/p8vsmbi/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8vsmbi)</sub>
