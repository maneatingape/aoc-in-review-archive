# \[2025 Day 6\] In Review (Trash Compactor)

`Other`

While taking a break with the kitchen staff, we re-enact a certain movie scene and dive into the garbage chute.  Trapped there we find that the local headfoots (aka cephalopods) are friendly (side note: Dianoga from Star Wars are scavengers that typically only attack when starving or threatened).  They can get the door open, but it will take time, and they'd like you to help their youngest with her math homework.  And so we get to do cephalopod math.

The input for this one is 5 long lines.  The last line contains the operations, the others are lists of 1-4 digit numbers (there are 1000 per line).  There are no 0s in the input.  Since the lines are so long, I just trusted the spec of "full column of only spaces" delimiting the problems.

Not that I used that for part 1.  I just trusted that the nth number in a line was in the nth column and zipped them up (I really don't make enough use of `zip` from List::Util, it's a handy thing for transposition):

    my @input = map { [m#[^\s]+#g] } <>;
    my @ops   = @{pop @input};

    my $part1 = 0;
    foreach my $col (zip @input) {
        $part1 += (shift @ops eq '+') ? sum @$col : product @$col;
    }

For part 2, we find that we did things wrong (of course).  Cephalopod math writes numbers vertically.  And so this time we want to transpose the problems by characters.

To be safe, I used the spec and found the columns that met the condition.  With that I could get the `$width` of each section (varies from 3-5) and perform the transposition by characters (again making use of `zip`).

With my Smalltalk solution, I made the transposition theme between the parts more evident.  First, I extended SequenceableCollection to do transpose:

    SequenceableCollection extend [
        transpose [
            ^(1 to: self first size) collect: [:col | (self collect: [:row | row at: col])].
        ]
    ]

Then I read in the data:

    input := stdin lines contents asOrderedCollection.
    ops   := input removeLast subStrings collect: #asSymbol.

    " Part 1 numbers (read horizontal and transpose by numbers in table): "
    horz  := (input collect: [:row | row subStrings collect: #asNumber]) transpose.

    " Part 2 numbers (transpose by col and then split on delimiting spaces (0)): "
    colNums := input transpose collect: [:charArray |
                  (charArray select: #isDigit) asString asNumber
               ].

    vert  := (ReadStream on: colNums) splitAt: 0.

With lists of the operators and numbers in both orientations, I just need to fold them to do the work.

    #(1 2) with: {horz. vert} do: [:part :table |
        ('Part %1: %2' % { part. (table with: ops collect: #fold:) sum }) displayNl.
    ]

For dc, I initially just did part 1:

    perl -pe's#([+*])#[$1]#g' <input | dc -e'[sS?[lSxz1<M]dsMx]sL0[Sa]lLx[Sb]lLx[Sc]lLx[Sd]lLx[S*]lLxA00[LdLcLbLaL*dd_5R_6Rxrxrx3R+r1-d0<M]dsMxrp'

This was a very quick job and hard coded for the input (four lines of 1000 numbers).  The modification of the input with perl is just to put brackets around the operators (to turn them into dc strings/macros).  To read in, I push the input onto 5 stacks (a/b/c/d for the numbers and * for the operators).  Then I pop off values from all 5, duplicate the operator twice (and position them) and then `x rx rx` to run that operator and do the calculation.

I wasn't going to do part 2 because of the column nature of it... but when someone mentioned that there are no 0s in the input, I had no excuse, because I could replace all the spaces on the number lines with 0 and dc would be able to see the lines as bignums with the internal columns intact (yes, leading 0s are lost, but that's not actually a problem here):

    sed -e'$!s/ /0/g;$s/\(\S\)/[\1]/g' <input | dc -e'0?[rd3Rr:T1+?z2=L]dsLxzRsnzso[SOz0<L]dsLxlo[LOS*1-d0<L]dsLx[3RA*+r0]sP[3Q]sQ[0d[d;TA~3Rd4Rr:Trd0<P+1+dln>I]dsIxs.d0=Q]sN[lNx[lNxl*xlLx]dsLx++L*s.lMx]dsMx+p'

This is a very accessible sort of problem.  There's nothing really fancy other than reading things in columns.  The input is additionally nice in that the operators are actually nicely placed for a right-to-left top-to-bottom scan approach to part 2... doing that, you just need to collect the numbers and when you see an operator use it on the list, add that to the sum, and clear the list.  That's sort of what my dc solution does, only it can't track the position of the operators and so uses the spec "blank column" for that trigger instead.  That results in the number reading macro (`lNx`) finding a 0 and when it breaks the current loop (`3Q`)... when that's calculating a problem it sums and restarts, when it's at the start of a problem (and reading the first value before the inner loop) that exits the main loop.

⇧ **4** ⇩ (67% upvoted) · 💬 **5** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1xp6evw/2025_day_6_in_review_trash_compactor/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1xp6evw>

---

**💬 Comments** (5 archived) · Sort by: **Top**

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Nov 6, 2026, 08:16 UTC

I still don't like my solutions to this one. :-(

The Perl version is a total mess of split and substr() operations, much less elegant than your part1 code, then for Rust I effectively copied the ugly algorithm verbatim, but needing more code since many of the core Perl features are missing from standard Rust.

9 ms Perl, 430 us Rust (both on Surface), the latter is effectively 10 x more than Ape's 20 us.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xp6evw/2025_day_6_in_review_trash_compactor/19s7vaz69s6v8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s7vaz69s6v8)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Nov 6, 2026, 19:16 UTC
>
> The loop for part 2 was pretty elegant too:
>
>     my $part2 = 0;
>     foreach my $width (chain {$_[1] - $_[0]} (0, @spaces)) {
>         my @horz = map { [split //, substr( $_, 0, $width, '' )] } @input;
>         my @vert = grep { m#\d# } map { join( '', @$_ ) } zip @horz;
>
>         $part2 += (shift @ops eq '+') ? sum @vert : product @vert;
>     }
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xp6evw/2025_day_6_in_review_trash_compactor/19s8oqrnaibwg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s8oqrnaibwg)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Nov 6, 2026, 10:01 UTC · edited Nov 6, 2026, 12:28 UTC

I managed to solve this with one function for parts 1 and 2 with two parameters "numberstep" and "digitstep" where one of them is 1 and the other is the line length, switch them between parts. So that was pretty satisfying. First step in the timed part of my program was to parse the last input line with operators to determine which operation to use for each column and to record the column indexes.

Because I hardcoded the rows, columns and line length values after ogling my input file, the program was pretty fast, too. But I probably lost some generality which others may care about, and maybe it's "cheating" for the runtime measurement. Minimum average runtimes of 1000 internal loops without reading from disk: M4 11.0 µs, M1 16.7 µs, Pi5 51.9 µs. I feel there's definitely some speed left on the table with all the branches in my code:

    // Part 1: data grouped in columns, numbers horizontal
    // Part 2: data grouped in columns, numbers vertical
    static int64_t pivot(const bool ispart2)
    {
        const int numberstep = ispart2 ? 1 : LLEN;
        const int digitstep  = ispart2 ? LLEN : 1;
        uint64_t total = 0;
        for (int i = 0; i < COLS; ++i) {
            uint64_t part = mul[i];  // 1 for mul=true (op='*'), 0 for mul=false (op='+')
            const char *pc = grp[i];  // start on row 0 of grouped data
            const char *const end = ispart2 ? grp[i + 1] - 1 : pc + DATASIZE;
            if (mul[i])
                for (; pc != end; pc += numberstep) part *= readnum(pc, digitstep);
            else
                for (; pc != end; pc += numberstep) part += readnum(pc, digitstep);
            total += part;
        }
        return total;
    }

https://github.com/ednl/adventofcode/blob/main/2025/06.c

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xp6evw/2025_day_6_in_review_trash_compactor/19s7zznn5pk1s/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s7zznn5pk1s)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Nov 6, 2026, 12:38 UTC

This one was an interesting golf. Transposing a grid byte-by-byte is not m4's strong point, so the bulk of the 5-minute runtime is rescanning an in-memory list of all columns parsed so far while rotating through to add the next character to the current column. Once all columns are collected, iterating by column until finding an all-blank column lets me compute the next part1 and part2 term by two different patterns of translit on the same block of data. Using just 433 bytes:

    syscmd(echo $((define(B,$*)define(C,`$1,(^$@)')define(_,`ifelse(
    $1,$2,,$1,-,translit(translit(+$3,A-S,$2),/=.,__),$1$2,&,`)) $((',
    $1$3,&.....,`_(-,$2,AFKPEBGLQECHMREDINS)_(&,_(_(_(^$@))))_(-,$2,
    ABCDEFGHI/(E,EKLMN)/(E,EPQRS))',$1,&,`_(&,$2_(_(^$@)))',$1$5,%/,`,(B$2,
    $3.)',$1,%,`(B$2,$3$5),$4',$1$4,=,`_(&,_$3)',$1,=,`_(=,_(%,$2,C(_$3),
    $4),_(^_(_(^_(^$@)))))',`shift($@)')')_(=,,patsubst(translit(include(I),.
     ,./.),.,`,\&')))))

I could probably run much faster if I stored bytes in a grid instead of passing the columns through each iteration, but I don't know if it would golf any better.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xp6evw/2025_day_6_in_review_trash_compactor/19s86z0ytdby9/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s86z0ytdby9)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Nov 6, 2026, 17:40 UTC
>
> Transposing in-place a largish square byte grid is one of those operations which should lend itself quite nicely to SIMD, right?
>
> The main problem is of course the actual moves between rows and columns, but I have a feeling that can be done with permute operations, using 0xFF indices for the ignore sources?
>
> Possibly more interesting would be to do the vertical adds/muls with byte-slice ops:
>
> Converting 4 vertical bytes into a number require widing from byte to ushort, but from then it should be OK.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xp6evw/2025_day_6_in_review_trash_compactor/19s8kg9ff54u8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s8kg9ff54u8)</sub>
