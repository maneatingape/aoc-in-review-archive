# \[2020 Day 18\] In Review (Operation Order)

`Other`

Now we're finally heading back south on the plane, towards a heavily forested continent.  And we find ourselves needing to help another kid... this time with their math(s) homework.  Which involves basic arithmetic, but with non-regular order of operations.

And part 1 is one of the two problems that I managed to get in the top thousand on the leaderboard for 2020.  There was clearly a large influx of new people doing it live, as 2019 I had like 26, and from this point I typically only got one or two each year.  Because I'm not a competition programmer... I don't rush.  

The reason I got this one though is because I was doing Smalltalk.  And Smalltalk has a very simple syntax entirely about passing messages.  The order of operations is: unary (methods like 'negate' and 'size'), binary operators (symbolic stuff like the basic arithmetic ones), keyword (which are things of the form `label: arg`).  Parenthesis overrides this, and is necessary a lot of the time... especially if you want `sum := sum + (multiplier * multiplicand)` to work.  Otherwise is does exactly what part one wants done.  So I just made Smalltalk do the arithmetic (it's a bit dirty, but it was fast):

    sed -e's/.*/(&) displayNl./' input | gst | sed -e'a+' -e'$ap' | dc

That's the first way, as I wasn't going to write a parser in dc, but I saw an opportunity  to get it involved.  You can just get Smalltalk to do the whole thing:

    sed -e's/.*/(&)+/;1i(' -e'$a0)display' input | gst

Later, for the script version that does part 2, I needed to look up where the interpreter is in the Smalltalk environment... it's in `Behavior`, so part 1 was easily done with:

    part1 := part1 + (Behavior evaluate: line).   " Smalltalk does part 1 already! "

I also know that Ruby (which owns a lot to Smalltalk), does have order of operations, but you can mess with operators by aliasing them... swapping + with *, so that the functionality is reversed (and you need to change the input to match) but the precedence remains * before + (which is now plus before multiply).

Anyway, I remember that this day I had something that required me to wake up early the next day, so I just went to bed.  Which is very easy to see when I was checking out my personal times... everything starts with a "00" or "01", except day 18 part 2, which I did when I woke up and has a "07".

The reason it's not a greater number is because I did it really fast after waking... with a lex/yacc solution (or rather flex/bison).  It's very easy to write a basic expression parser with tools designed for the job.  And the diff between parts is just:

    12c12,13
    < %left '+' '*'
    ---
    > %left '*'
    > %left '+'

But I love writing parses so later that day, after I was done with whatever I had to do, I just kept writing them.  First up was a part 2 for Smalltalk, using shunting-yard.  Because I love a stack algorithm (which is why I love recursion), so it's a pretty natural thing for me to just write (and I often do these with "what can I do just from memory").  I decided to then take that and transcode it to Perl.  But while doing that, I thought... "hey, it's basically converting to RPN, so instead of calculating it here... let's have the Perl transcode into dc".  Basically taking `1 + (2 * 3) + (4 * (5 + 6))` to:

    0
    6 5 +4 *3 2 *1 +++
    p

If you were wondering why shunting-yard was my go to... there it is.

Then the fact that part 1 was doing only left-to-right reminded me of Fortran.  Early Fortran compilers didn't have parser that did full order of operations... they preprocessed the expressions to add parens.  And I said, "I can work that out"... and thus part 2 is:

    my $sum = 0;
    while (<>) {
        chomp;
        s#(^|\()#((#g;      # double opens
        s#($|\))#))#g;      # double closes
        s#\*#)*(#g;         # lower *
        $sum += eval( $_ );
    }

And that's the key to doing this... parens to raise everything up, and isolate the *s at the bottom (lowering their precedence).

But there was still one more quick parser in me that day... a recursive decent one.  Two rules:

    Term := NUMBER | ( Expression )
    Expression := Term OPERATOR Expression | Term

So we write a function for each that eats tokens, follows the rule, and recurses appropriately.  It's another very simple parser approach, that I've used many times in AoC.

So I think it's safe to say this is a problem I just loved.  And although I looked at the Dragon Book's spine on the shelf that day, I never actually touched it... all these parsers are simple things I've done them many times (for the lex/yacc I just copied over from another project and hacked out what I didn't need).

⇧ **2** ⇩ (76% upvoted) · 💬 **8** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1u8xm7h/2020_day_18_in_review_operation_order/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1u8xm7h>

---

**💬 Comments** (11 archived; Reddit counted 8) · Sort by: **Top**

---

**[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Jun 18, 2026, 16:16 UTC

I enjoyed this one a lot and implemented the shunting yard algorithm for the initial solution. For part two there is a [faster approach](https://github.com/maneatingape/advent-of-code-rust/blob/main/src/year2020/day18.rs#L7) that specialized to use the fact there are only 2 operators.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u8xm7h/2020_day_18_in_review_operation_order/osemykn/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_osemykn)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jun 18, 2026, 08:38 UTC

A classic computer science puzzle! I'm sure we were given [Reverse Polish Notation](https://en.wikipedia.org/wiki/Reverse_Polish_notation) evaluation as an exercise at uni, but I think the actual conversion from infix to RPN was just given more or less as a "there are algorithms to do this" footnote on a slide. Either that or I wasn't paying much attention in that lecture, one of the two 😄

This day is a great excuse to implement a classic algorithm so I fired up Wikipedia for the [Shunting Yard Algorithm](https://en.wikipedia.org/wiki/Shunting_yard_algorithm) and implemented that. The pseudocode in the article is a little verbose and (I think) harder to read than [actual code](https://github.com/codewhippet/AdventOfCodeWhippet-Public/blob/main/AoC2020/Puzzle18.cpp), but I got there.

Aside: there's a recent [Veritasium video](https://youtu.be/kS-CGkiPetQ) that has a great anecdote about Dijkstra being unable to put his profession as "programmer" on a marriage license. Dijkstra, of all people!

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u8xm7h/2020_day_18_in_review_operation_order/oscehhd/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oscehhd)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 18, 2026, 12:53 UTC

I solved this day with golfed m4. My part 1 was 224 bytes (about 4 seconds of runtime, due to the O(n<sup>2</sup>) impact of using `shift($@)` recursion in m4) :

    define(s,defn(shift))define(m,`ifelse(index($1,`('),0,`m(m$1,s($@))',index($3,
    `('),0,`m($1,$2,m$3,s(s(s($@))))',$2,,$1,`m(
    esyscmd(echo $(($1$2$3))),s(s(s($@))))')')m(translit(patsubst(((include(I)0)),`
    ',`) + ('),- ,(,)))

and my initial part 2 added just one more conditional to swap precedence, in 255 bytes:

    define(s,defn(shift))define(m,`ifelse(index($1,`('),0,`m(m$1,s($@))',index($3,
    `('),0,`m($1,$2,m$3,s(s(s($@))))',$2,,$1,$2$4,*+,`m($1,$2,m(s(s($@))))',`m(
    esyscmd(echo $(($1$2$3))),s(s(s($@))))')')m(translit(patsubst(((include(I)0)),`
    ',`) + ('),- ,(,)))

before I realized that I could get by without even using `define`, for a part 2 solution in just 91 bytes and 10ms of execution time:

    syscmd(echo $((patsubst(patsubst(patsubst((include(I)0),`
    ',`)+('),[()],\&\&),\*,`)*('))))

Quite a fun day! And strange that swapping precedence golfs better and runs faster than forcing left-to-right interleaved computation.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u8xm7h/2020_day_18_in_review_operation_order/osdetju/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_osdetju)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 18, 2026, 21:13 UTC
>
> It turns out the shunting-yard algorithm is slightly faster than my recursion; but even that is not the fastest. Since there are only two operators plus parens, it is possible to do a pure O(n) parse and solve both parts of the file at once with the help of two stacks: one for current operator and accumulator value for part 1 only manipulated at ( and ), and one for current term and accumulator for part 2 manipulated at each \* as well as ( and ).  No recursion necessary.
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u8xm7h/2020_day_18_in_review_operation_order/osgi7ow/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_osgi7ow)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 19, 2026, 05:53 UTC
> >
> > For part 1, if you start with acc=0,op=+, at `(` you only need to push one pair of acc/op, and pop one pair of acc/op at `)`. But without recursion in part 2, how do you keep track of how many pairs to pop at `)`? I can think of: push an extra pair with `(` as the operator, or: add a level counter. Both seem a bit convoluted.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u8xm7h/2020_day_18_in_review_operation_order/osixhlm/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_osixhlm)</sub>
> >
> > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 19, 2026, 10:25 UTC
> > >
> > > For part 2, on * I push the current value of acc then set acc to 0. For ( I push a marker to acc (0 works great since it is not an input). And for ) or newline, I pop and compute the product in a loop until hitting the marker on the stack, then pop that marker and add the final product into acc.
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u8xm7h/2020_day_18_in_review_operation_order/osju9tb/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_osju9tb)</sub>
> > >
> > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 19, 2026, 12:43 UTC
> > > >
> > > > Ok yes, that was what I meant by: extra push with `(` as the operator. But don't you need to push the last operator too? Because a parenthesised expression is either added or multiplied.
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u8xm7h/2020_day_18_in_review_operation_order/oskfdyc/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oskfdyc)</sub>
> > > >
> > > > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 19, 2026, 15:40 UTC
> > > > >
> > > > > My m4 code was pretty short; once I mapped 1-9 to A-I, and then ()+\*\\n to JKLMN, my state machine is just:
> > > > >
> > > > >     define(`J', `define(`op', `add64')')
> > > > >     define(`K', `define(`op', `mul64')pushdef(`m', part2)define(`part2', 0)')
> > > > >     define(`L', `pushdef(`part1', 0)pushdef(`op', `add64')pushdef(`part2',
> > > > >       0)pushdef(`m', -)')
> > > > >     define(`M', `ifelse(m, -, `use(part1, part2`'popdef(`op', `part1', `part2',
> > > > >       `m'))', `define(`part2', mul64(part2, m))popdef(`m')$0()')')
> > > > >     define(`N', `M J L')
> > > > >     define(`use', `define(`part1', op()(part1, $1))define(`part2', add64(part2,
> > > > >       $2))')
> > > > >
> > > > > So on ( \[L\], I'm pushing the accumulator and operator for part 1 (part1 and op), and the accumulator and a marker for part 2 (part2 and m); on \* \[K\] I update the operator for part 1 (op) and move the accumulator to the set of products (m and part2), and on ) \[M\] I build up the products of numbers stored in m until hitting the marker, at which point I then grab the pushed values, pop all the stacks, and then apply the results (in use(), part1 can add or multiply; while part 2 always adds, because the multiplication happens as m was drained back to the marker; if \* occurred right before (, then there is another layer of m waiting to be applied at end-of-line).
> > > > >
> > > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u8xm7h/2020_day_18_in_review_operation_order/oslfpfr/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oslfpfr)</sub>
> > > > >
> > > > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 21, 2026, 10:16 UTC
> > > > > >
> > > > > > Thanks. Yep, I did the same. The trouble was that a) in C it's a bit of a long-winded mess, unless I missed something to make the source code much neater & shorter, and b) I initially used function pointers for add and mul and that turned out to be way slower than just storing the `+` or `*` character! I thought it would save a decision for every operator but I guess it doesn't matter with pipelining/prediction. Not sure where the speed difference comes from, maybe prediction is useless with function pointers. Times are somewhat different for an Apple M4 vs. a Raspberry Pi 5:
> > > > > >
> > > > > > * Neatest, slow on Pi5: [recursion](https://github.com/ednl/adventofcode/blob/main/2020/18recursion.c) M4 19.8 µs, Pi5 124 µs
> > > > > > * Slower on modern aarch64?? [stacks, op=function pointer](https://github.com/ednl/adventofcode/blob/main/2020/18function.c) M4 21.9 µs, Pi5 104 µs
> > > > > > * Fastest on both platforms: [stacks, op=char](https://github.com/ednl/adventofcode/blob/main/2020/18.c) M4 14.2 µs, Pi5 76.4 µs
> > > > > >
> > > > > > For [/u/maneatingape](https://www.reddit.com/user/maneatingape/) : on a modern CPU/architecture (Apple M4), the speedup from recursion to two stacks is 19.8 to 14.2 µs. It was slightly disappointing because this only parses the input file once instead of twice for the two parts with recursion, while the runtime is nowhere near half. [You reported](https://github.com/maneatingape/advent-of-code-rust#2020) 24 µs for a recursive version on your M2. So I think it could still be faster. As before, I don't know enough Rust to submit a pull request, sorry.
> > > > > >
> > > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u8xm7h/2020_day_18_in_review_operation_order/osx2pru/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_osx2pru)</sub>
> > > > > >
> > > > > > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 21, 2026, 11:12 UTC
> > > > > > >
> > > > > > > I gave my hand at a PR: https://github.com/maneatingape/advent-of-code-rust/pull/87
> > > > > > >
> > > > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u8xm7h/2020_day_18_in_review_operation_order/osx9j2p/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_osx9j2p)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 20, 2026, 21:20 UTC

I solved this one the classic way, by writing a tokenizer which fed into an evaluator which obeyed the given rules, including recursion on each open '(' parenthesis symbol. This is of course the type of problem where Perl is very well suited! I did consider an alternative which was to add extra () pairs around each operator which needed to stay together, then simply eval()'ing the result. 😄

I realize that I still haven't heard about/seen "the shunting yard algorithm", but assume it is just stashing preliminary results when hitting '(' symbols, or anything else that has higher priority than the current operation?

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u8xm7h/2020_day_18_in_review_operation_order/osu0i6t/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_osu0i6t)</sub>
