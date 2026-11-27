# \[2021 Day 2\] In Review (Dive!)

`Other`

Today we discover that the submarine has a planned course and decide it's probably a good idea to figure out where it's trying to go.

The input is a list of commands, one per line... forward, up, down with a magnitude.  The problem helpfully reminds us that we're calculating depth, so that down is +'ve.  The magnitudes are all single digit numbers from 1-9, about equally distributed.  The commands, though, are around 200:400:400, with "up" being the least frequent.  This helps keeps our submarine from being a supermarine.

The similarity to Day 12 of 2020 (Rain Risk), where we were navigating a ferry continue into part 2, where we discover that non-forward commands modify a target ("aim") that changes how "forward" works.  Since this is day 2, things are simpler, the "waypoint" controls are just up/down, not N/S/E/W plus rotations.

And so I did what I did before with Smalltalk.  I created a class for part 1, and then subclassed it for part 2.  Overriding "forward" and "result".

    Object subclass: Position [
        ...
    ]

    Position subclass: AimPosition [
        | depth |
        AimPosition class >> new [ ^(super new) init ]
        init [
            super init.
            depth := 0.  " vert is now aim, depth is the actual position "
            ^self
        ]

        forward: mag  [ super forward: mag. depth := mag * vert + depth ]

        result: part [
            ^(part = 1) ifTrue: [super result] ifFalse: [horz * depth]
        ]
    ]

    sub := AimPosition new.

    stdin linesDo: [ :line |
        cmd := (line substrings first, ':') asSymbol.
        mag := line substrings second asNumber.
        sub perform: cmd with: mag.
    ].

Note the risk of Bobby Tables... the methods called are made from the input directly.  I don't often bother with OOP stuff with AoC Smalltalk solutions, but sometimes it's nice to use Smalltalk more like it's intended.

But this was the second solution I did... the first was in Perl.  But the ultimate Perl solution only came after a realization I had because I did a version in dc:

    perl -pe's#^(\w)\w+#ord $1#e' input | tac | dc -f- -e'[rddlx+sxla*ly+syr]SF[rA2r-d0=F7*D%*la+saz0<L]dsLxlxla*plxly*p'

First thing is that we need to do something to parse the words (dc cannot do that)... but I don't like going too far with that, so here I convert the first character into its ASCII value to represent the command.  So I have some parsing to deal with there.  The other problem is that, since I wasn't using `?`, the input would come in backwards.  And I've dealt with that in solutions before enough... you just write a short loop to dump everything into a stack register, and pull from that.  It's very simple, so I felt fine not doing that this time and just using `tac` (because "taco cat" is a palindrome).

For parsing the command, that's `A2r-` and `7*D%`, that looks hex, but its decimal with hex digits (so A2 is 102, which is "f", and D is 13... this saves 2 strokes).  Subtracting the character value from "f" gives 2, 0, and -15 as possibilities.  A fun little bit of playing with modular arithmetic later, I discovered that `(7 * val) % 13` works as `cmp` (-1, 0, and 1 as needed, for these three values).  Other than that, this early version kept things very simple with x, y, and a registers for the three values.

But the key thing I learned from that is that "forward" comes between "down" and "up" alphabetically... and that ultimately lead to the "evil" solution (as I called it) of:

    while (<>) {
        my ($cmd, $mag) = split;

        $horz  += ('forward'  eq $cmd) * $mag;
        $depth += ('forward'  eq $cmd) * $mag * $aim;
        $aim   += ('forward' cmp $cmd) * $mag;         # handles up and down
    }

Originally I had an if for the forward case, but then realized, "hey!  I can make this branchless".

I did a few other little experiments with this one, like using a matrix to calculate the values in a vector, a dc version of the branchless, and a Smalltalk version where I subclassed Point to a 3D Point class.  I certainly had a lot of fun with this problem.

⇧ **3** ⇩ (72% upvoted) · 💬 **9** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1ula2zw/2021_day_2_in_review_dive/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1ula2zw>

---

**💬 Comments** (10 archived; Reddit counted 9) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 2, 2026, 10:59 UTC

My fun - golfing it into 167 bytes of m4 for an input file I:

    define(_,`ifelse($4,,`eval($1*($2)) eval($1*($3))',$4,u,`_($1,$2-$5,$3,',$4,o,
    `_($1,$2+$5,$3,',`_(($1+$5),$2,$3+$5*($2),')')_(,0,,translit(include(I),.wp
    ardn,(,,)))

For grins, I asked an AI session if it could decode the golf and tie it back to advent of code. To my surprise, it correctly guessed the language and the puzzle I was solving, but it had a much harder time deciphering how my translit worked. I condensed forward to fo (the fall through branch of the ifelse), down to o, and up to u, with w and p becoming commas to separate in input line into two arguments appended to my three accumulators, giving a solution with a single O(n) pass over the file but an O(n<sup>2</sup>) growth in the accumulators for a 1.6s runtime.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ula2zw/2021_day_2_in_review_dive/ov3f9nh/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ov3f9nh)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jul 2, 2026, 14:01 UTC

Another day where the solution in Maneatingape's repo is geared more towards cleanliness than speed. [He lists 12 µs](https://github.com/maneatingape/advent-of-code-rust#2021) when [my solution in C](https://github.com/ednl/adventofcode/blob/main/2021/02.c) gets down to 0.6 µs... My code is really basic I think so I'm not sure why the big difference. One thing is he parses the input twice for the two parts. The bulk of my program:

    unsigned fwd = 0, dp1 = 0, dp2 = 0, aim = 0;
    const char *c = input;
    for (int i = 0; i < N; ++i)
        switch (*c) {
            case 'd': {  // down
                const unsigned x = *(c + 5) & 15;
                dp1 += x;  // part 1
                aim += x;  // part 2
                c += 7;
                break;
            }
            case 'f': {  // forward
                const unsigned x = *(c + 8) & 15;
                fwd += x;        // part 1+2
                dp2 += x * aim;  // part 2
                c += 10;
                break;
            }
            case 'u': {  // up
                const unsigned x = *(c + 3) & 15;
                dp1 -= x;  // part 1
                aim -= x;  // part 2
                c += 5;
                break;
            }
        }
    printf("%d %d\n", fwd * dp1, fwd * dp2);

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ula2zw/2021_day_2_in_review_dive/ov4ctto/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ov4ctto)</sub>

> **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Jul 2, 2026, 15:38 UTC
>
> Rust code actually turned out to be quite neat! 0.9µs.
>
> ```
> pub fn parse(input: &str) -> Input {
>     let mut slice = input.as_bytes();
>     let mut position = 0;
>     let mut depth = 0;
>     let mut aim = 0;
>
>     while !slice.is_empty() {
>         let amount = |index: usize| slice[index].to_decimal() as i32;
>
>         (slice, position, depth, aim) = match slice[0] {
>             b'u' => (&slice[5..], position, depth, aim - amount(3)),
>             b'd' => (&slice[7..], position, depth, aim + amount(5)),
>             b'f' => (&slice[10..], position + amount(8), depth + aim * amount(8), aim),
>             _ => unreachable!(),
>         }
>     }
>
>     (position * aim, position * depth)
> }
> ```
>
> ([u/ednl](https://www.reddit.com/user/ednl/) Gave you an author credit on the commit)
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ula2zw/2021_day_2_in_review_dive/ov4yt39/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ov4yt39)</sub>
>
> > **[u/AutoModerator](https://www.reddit.com/user/AutoModerator/)** `MOD` · Jul 2, 2026, 15:38 UTC
> >
> > AutoModerator has detected [fenced code block](https://www.reddit.com/r/adventofcode/wiki/faqs/code_formatting/fenced_code_blocks) (&#96;&#96;&#96;) syntax which only works on new.reddit.
> >
> > Please review our wiki article on [code formatting](https://www.reddit.com/r/adventofcode/wiki/faqs/code_formatting) then edit your post to use the [four-spaces Markdown syntax](https://www.reddit.com/r/adventofcode/wiki/faqs/code_formatting/code_blocks) instead.
> >
> > ***
> >
> >
> > *I am a bot, and this action was performed automatically. Please [contact the moderators of this subreddit](/message/compose/?to=/r/adventofcode) if you have any questions or concerns.*
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ula2zw/2021_day_2_in_review_dive/ov4yt4o/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ov4yt4o)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jul 2, 2026, 15:41 UTC
> >
> > Ha! Thanks.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ula2zw/2021_day_2_in_review_dive/ov4zi9m/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ov4zi9m)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Jul 2, 2026, 14:30 UTC
>
> The curly braces around the cases are needed because in C, declarations aren't statements so you can't have a label just before it.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ula2zw/2021_day_2_in_review_dive/ov4j3sa/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ov4j3sa)</sub>

> **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Jul 2, 2026, 14:41 UTC
>
> Did a quick check. Your neat parsing is the bulk of the difference (-70%) and combining the 2 loops another 20%.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ula2zw/2021_day_2_in_review_dive/ov4lm60/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ov4lm60)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jul 2, 2026, 14:57 UTC
> >
> > Thanks.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ula2zw/2021_day_2_in_review_dive/ov4pg28/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ov4pg28)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 2, 2026, 15:15 UTC
>
> dp1 and aim are identical. Save some time by tracking both in a single variable.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ula2zw/2021_day_2_in_review_dive/ov4tjpf/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ov4tjpf)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jul 2, 2026, 15:40 UTC
> >
> > Oh right. I hadn't even spent the time on it to notice that...
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ula2zw/2021_day_2_in_review_dive/ov4zbgl/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ov4zbgl)</sub>
