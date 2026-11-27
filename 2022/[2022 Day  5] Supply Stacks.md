# \[2022 Day 5\] In Review (Supply Stacks)

`Other`

Now that the area is clear we can get to the business of unloading supplies with the giant crane.  And so we get a little problem involving performing operations on stacks.

There really isn't much to the actual job, we have a picture of the starting stacks and a list of instructions.  Move a number of things from one stack to another.  And it's pretty easy to just do the thing in high level language... low level you can get into the actual stack structure and operations.  But high level languages now typically do all the magic for that and have list structures with full deque operations and more.  The end result is that this is the diff between my Perl solutions for part 1 and 2:

    <     unshift( $stack{$dst}->@*, reverse splice( $stack{$src}->@*, 0, $num ) );
    ---
    >     unshift( $stack{$dst}->@*, splice( $stack{$src}->@*, 0, $num ) );

And for Smalltalk, I did classes, so the difference is that I subclassed for the single change:

    " Making 9000 the subclass, because it needs the extra work of reversing "
    CrateMover9001 subclass: CrateMover9000 [
        pickup: num from: src [
            ^(super pickup: num from: src) reverse
        ]
    ]

What I remember about this one is that most people thought the real problem was in reading the input.  Which can be tricky.  But I hit on something simple and robust immediately.  As I've said before, I often don't think of the initial loading the data as part of the problem.  Maybe that's the result of working a lot on systems where serialization to disk and streaming data was rare.  So, when I saw the input was in sections I picked the bit of my template to quickly load that into an array of arrays (sections and lines):

    $/ = '';
    my @section = map {[split /\n/]} <>;

It's at this point I started thinking about parsing the data.  And what I saw looking at it, was the last line of the first section was a key... the names of the stacks in their locations.  A lot of people probably looked at that and just thought of it as a line to ignore and skip.  I looked at it as the key to making reading the input easy:

    my %key;
    $_ = pop( $section[0]->@* );
    $key{pos() - 1} = $1  while (m#(\w)#g);

And with that I have a mapping of the columns to the names.  Which I used that to easily parse the stacks under those names.  Making this a case where my solution is actually fairly robust... it's not tied to a set spacing or to the stacks being numbered in order (call them with letters or symbols if you want).  Sure I could have just hardcoded everything, but I'll take an easy robust solution when I can.

So this was a bit of win for my general approach to AoC... just quickly load data into memory so I can get to the fun bit of working with it.  It lead to thinking of things as random access instead of sequential.

⇧ **5** ⇩ (100% upvoted) · 💬 **3** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1vfy70d/2022_day_5_in_review_supply_stacks/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1vfy70d>

---

**💬 Comments** (3 archived) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Aug 5, 2026, 08:16 UTC

For my timing obsession I have a self-imposed restriction: start the time after getting the input as a single blob of characters in memory. Rationale is to avoid variable disk access/read times across systems and only count cpu ticks. So yes, that did make this puzzle more challenging because the parsing is more involved. I wouldn't necessarily say difficult but I spent quite some time figuring out how to do it as efficiently as possible. I landed on this:

    const char (*table)[COLS] = (char (*)[COLS])input;  // overlay variable for easy access, cast to avoid warning
    for (int i = 1; i < STACKS; ++i) {
        const int col = (i - 1) * 4 + 1;  // make 0-based, 4 chars per crate, content offset is 1
        int empty = 0;
        while (table[empty][col] == ' ')
            ++empty;
        stack1[i].sp = stack2[i].sp = HEIGHT - empty;  // parts 1 & 2 start with the same stacks
        for (int j = 0; j < HEIGHT - empty; ++j)
            stack1[i].data[j] = stack2[i].data[j] = table[HEIGHT - 1 - j][col];
    }

The `table` overlay variable seems redundant but the 2D-array indexing is convenient and makes the purpose of the code a lot clearer. My first version went bottom to top, pushing each crate onto the stack while increasing the stack pointer, until a space. Apparently that was just a bit more work with the double indexing of the sp into an array of structs.

Runs in 2.9 µs on an M4, 10.4 on a Pi5 https://github.com/ednl/adventofcode/blob/main/2022/05.c

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vfy70d/2022_day_5_in_review_supply_stacks/p1tcxt6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p1tcxt6)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Aug 5, 2026, 08:28 UTC

My Perl code did absolutely everything with substr() operations, I even kept the input reading order so that the top element was the first, instead of push/pop at the end.

I also wrote code to handle the possibility of missing the trailing blanks after the last stack element on an input line, this was never needed.

It still ran in single milliseconds so for the inhouse Cognite competition is was good enough. (I also used the stack number line only as the terminator, just like you suggested.)

I did consider doing a transpose on the stack inputs, that would have resulted in pre-parsed stacks!

With the string per stack my code for part2 was identical to part1 except removing the for loop to move single elements and instead grabbing all n with the substr() operation.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vfy70d/2022_day_5_in_review_supply_stacks/p1tefo4/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p1tefo4)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 5, 2026, 10:58 UTC

With some effort, I got my golfed GNU m4 solution down to a punch card, at 344 bytes.

    define(p,$0ushdef($@))p(r,z(9,def,.,$1))p(z,`ifelse($1,0,,`z(decr($1),
    shift($@))$2n($1$3,$4$1$5)')')p(_,`ifelse($3,1,`$1',`_(`z(9,,,`substr((
    ,shift($@)),eval(',`*4),1)')$1',')')_(`n(n(',translit(include(I),. p(n,
    `ifelse($2,,,$1,o,`x($2,$4,$6)x($2,.$4)x($2,,.$6)n(',`p($@)p(.$@)')')
    mve,(,)p(x,`z($1,`p($3,def',.,`$2))popdef($2,0')')))r r(.)

It depends on defining the empty name as a macro, which BSD m4 rejects, but 5 added bytes was enough to also work on that implementation. I was particularly pleased with my macro z() that performs parameterized looping in three different contexts, with abuse of defn or popdef on an undefined macro name to sanitize the loops' iterator in contexts where it was not needed.

But you mentioned the idea of reading input in by column until hitting the key row, at which point 3/4 of the columns can be ignored. Now I'm wondering if I  can condense even further by reversing columns after parsing in reading order instead of building up a deferred string that parses in reverse order. It would let me get rid of an eval($1\*4).

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vfy70d/2022_day_5_in_review_supply_stacks/p1ty1om/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p1ty1om)</sub>
