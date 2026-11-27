# \[2025 Day 4\] In Review (Printing Department)

`Other`

At the bottom of the escalator we find the printing department.  Since they can make their own decorations we just need to find a way to continue on (as the elevators are still offline).  The Elves helpfully point out that there's probably a cafeteria is on the other side of the back wall... they'll bust that down for you (and presumably dig the little tunnel we see on the map) if you can help them work faster.  The job being simply to figure out which paper rolls the fork lifts can access and move (given by a simple rule of <4 neighbours).

The input is 139x139 binary grid (`.` and `@`). It looks pretty random, with `@` taking up about 65%.  The distribution of neighbour counts in my input is:

    0       4
    1       41
    2       321
    3       1150
    4       2350
    5       3508
    6       3173
    7       1641
    8       380

I tested creating a few random inputs with 65%, and they all produce similar (and similar answers).

My first quick solution was to read all the points into a hash with:

    while (<>) {
        $Rolls{pos, $.} = 0  while (m/@/g);
    }

And then went through those, adding 1 to existing neighbours (to make the hash a map of coord => neighbour count).  With that I could just quickly grep out the movable ones.  And for part 2, remove them (adjusting neighbour counts), and repeat until done:

    while (my @removable = grep { $Rolls{$_} < 4 } keys %Rolls) {
        $part1 //= @removable;  # Number removed in first pass
        $part2  += @removable;  # Total removed over all passes

        # Remove removable rolls of paper
        ...
    }

This is simply programmer efficient and got things done quickly.  It's slightly better than brute force scanning a grid again and again... but even with the 57 iterations needed to finish my input, that shouldn't take long (unless you're working on really old hardware like a Commodore 64).

I tidied it up after submitting to having a job queue (instead of grepping), and storing the set of neighbours in the roll (so the grid is properly out of the picture... it's just a graph in a hash table with fancy node names):

    while (my $next = pop @stack) {
        my @neighbours = keys $Rolls{$next}->%*;

        delete $Rolls{$next};   # remove roll
        $part2++;

        foreach my $neigh (@neighbours) {
            delete $Rolls{$neigh}{$next};
            push( @stack, $neigh ) if ($Rolls{$neigh}->%* == 3);
        }
    }

Remove the roll, remove it from the neighbour lists of its neighbours, queue up for deletion when a roll hits 3 neighbours.

For Smalltalk, I took advantage that this is a simple cellular automaton and used the Automaton class I did in 2020:

    auto := Automaton space:    (PaperGrid load: stdin lines contents)
                      dieRule:  [:neigh | neigh < 4]
                      liveRule: [:neigh | false    ]
                      format:   #none.

    startingRolls := auto space liveCells size.

    ('Part 1: %1' % {startingRolls - (auto runTurns: 1)}) displayNl.
    ('Part 2: %1' % {startingRolls - (auto runUntilStable)}) displayNl.

The PaperGrid class to represent the space is just a simple class that needs to read the input and implement the #neighbours method.  Internally it does this with coordinates to a flat Array for the names... although the Array is never created... much like with the Perl, it's just about having a convenient naming system for the rolls.

And a flat array was what I did for dc.  Still not scanning it, so the array is really just a "graph in a hash".  Exactly so with dc v1.5.2's arrays (which are now hash tables)... which allows this to run a lot faster than it would under stock v1.4.1 (the difference is <1s versus 20+s):

        tr '.@' '12' <input | dc -f- -e'[_3RrdF0*3Rd3R+dSr1r:g3R]s@[d]sd0Sr2[r0r[A~2=@r1+rd0<X]dsXx*+1+z1<Y]dsYxs.[;g3R+r]s+Lr[0rdF1+l+xdF0+l+xdE9+l+xd1+l+xd1-l+xdE9-l+xdF0-l+xdF1-l+xd3Rd3R:n4>ds.Lrd0<L]dsLx+zps.[rd_4Rr]sP[d;n1-d3=Pr:n]s-[lp1+spdF1+l-xdF0+l-xdE9+l-xd1+l-xd1-l-xdE9-l-xdF0-l-xF1-l-xz0<M]dsMxlpp'

This is a longer than it needs to be... it is flexible enough to do the test case.  The `F1`, `F0`, `E9` stuff is about calculating neighbour indexes with a 150 wide grid (they may look hex, but they are decimal).  There's some fun little stack management in there to handle the job stack on the same stack as we're working.  Things like `[ rd _4Rr ] sP` to tuck a copy of the second item (the ID of a neighbour just reduced to 3) in the working frame underneath it.

So this problem is certainly very accessible (probably more so than the others so far).  It can be brute forced with simple scanning and get the answer, as it's not a huge problem.  But, like other cellular automata problems, there's potential to really get in there with bit operations if you really want to.

⇧ **6** ⇩ (100% upvoted) · 💬 **14** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1xnhcc8/2025_day_4_in_review_printing_department/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1xnhcc8>

---

**💬 Comments** (14 archived) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Nov 4, 2026, 08:42 UTC

For cellular automatons, I can't resist using Python with scipy.signal.convolve2d(), it's just so neat. This is most of [the program](https://github.com/ednl/adventofcode/blob/main/2025/04.py) :

    kernel = np.ones((3, 3), dtype=np.uint8)
    kernel[1, 1] = 0
    def forklift():
        global state
        nb = convolve2d(state, kernel, mode='same')  # neighbour count per cell
        state &= nb > 3       # leave rolls that have more than 3 neighbours
        return np.sum(state)  # new number of paper rolls

Not counting the time needed to import the scipy library, it runs in about 60 ms for a single run on a Pi5, easily quick enough.

In C, I made a queue version where a lot of time was spent re-checking neighbours after removing a paper roll. [That version](https://github.com/ednl/adventofcode/blob/f9ab6d254cd6f74ad99e8318f23c23d9e3c90a6d/2025/04.c) wasn't fully optimised with a large queue, bitsets etc. and didn't have an internal timing loop but I fear it was still slow considering all that: 600 µs on a Pi5. So I got a little lesson in vectorizing code from [Maneatingape](https://github.com/maneatingape/advent-of-code-rust/blob/main/src/year2025/day04.rs) and effectively just translated it... [My C version](https://github.com/ednl/adventofcode/blob/main/2025/04.c) runs a little faster, maybe because I don't parse anything, just read the input file straight into an array: 31.3 µs on M4, 37.3 µs on M1, 98.4 µs on Pi5. So even GCC 14 on the Pi5's [Armv8-A architecture](https://en.wikipedia.org/wiki/ARM_architecture_family#Armv8-A) can vectorize things. The code is more opaque, though, juggling offsets:

    const int ofs[] = {0, 1, 2, COLS, COLS + 2, COLS * 2, COLS * 2 + 1, COLS * 2 + 2};
    // Count neighbours, vectorised
    for (int i = 0; i < 8; ++i) {  // 8 neighbours
        const char *g = &grid[ofs[i]];
        for (int j = BEG; j < END; ++g, ++j)
            nb[j] += *g == PAPER;
    }
    // Set spaces to high enough value to not matter
    for (int i = BEG; i < END; ++i)
        nb[i] = grid[i] == PAPER ? nb[i] : UINT8_MAX;

My input was 140x140, by the way, with 65.5% paper rolls. Neighbour count histogram:

    0:    0     0
    1:   60    60
    2:  341   401
    3: 1094  1495
    4: 2388  3883
    5: 3430  7313
    6: 3320 10633
    7: 1782 12415
    8:  426 12841

<sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xnhcc8/2025_day_4_in_review_printing_department/19s4c0ahloqh1/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s4c0ahloqh1)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Nov 4, 2026, 14:59 UTC · edited Nov 4, 2026, 16:28 UTC
>
> This was the final result, wavy islands of paper rolls remaining: https://imgur.com/cHIlRXV
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xnhcc8/2025_day_4_in_review_printing_department/19s4ssx5wjkzl/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s4ssx5wjkzl)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Nov 4, 2026, 09:01 UTC

This one irritates me a bit!

I initially solved it with Perl hashes, then switched to a flat map for Rust:

It works, but was far slower than the Ape, so I kept coming up with optimization ideas, almost all of them turning out to be pessimizations. :-(

My fastest/current code use a byte per cell, with the low bit indicating a '@' paper roll, and the next 4 bits being the neighbor count. I remember the first and last roll that was modified, so in the next iteration I include all potentially modified counts. I'm not contracting the search space horizontally though:

    fn removed3(stride:usize, start:usize, end:usize, buffer:&mut Vec<u8>)-> (usize, usize, usize)
    {
        let mut remove:Vec<u16> = Vec::with_capacity(1500);
        for i in start..end {
            let b = buffer[i];
            if (b & 1) != 0 && b < 8 { // 4*2
                remove.push(i as u16);
            }
        }
        let remcnt = remove.len();
        if remcnt == 0 { return (0,0,0); }
    
        for j in 0..remcnt {
            let i = remove[j] as usize;
            buffer[i-stride-1] -= 2;
            buffer[i-stride] -= 2;
            buffer[i-stride+1] -= 2;
            buffer[i-1] -= 2;
            buffer[i] -= 1; // This roll is now removed
            buffer[i+1] -= 2;
            buffer[i+stride-1] -= 2;
            buffer[i+stride] -= 2;
            buffer[i+stride+1] -= 2;
        }
        (remcnt, remove[0] as usize - stride - 1, remove[remcnt-1] as usize + stride + 1)
    }

I considered many ways to only keep a working list of live cells with updated counts, but they all require some form of hash indirection. I did try to only put live neighbors into an update array, sorting and deduping it between rounds, but that took twice as long.

I also looked at bitmap implementation which we know is very good for Game of Life style problems, but since these only ever die and never ressurect that seems inefficient.

It might be possible to have each alive flat map cell point into a double linked list of updated cells (each just containing the flat map index), allowing more efficient pruning of the iteration space?

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xnhcc8/2025_day_4_in_review_printing_department/19s4cu1d1cdmp/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s4cu1d1cdmp)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Nov 4, 2026, 10:16 UTC
>
> A queue of cells (indexes) to be removed is still the fastest option, I think. One trick is to make the queue so large that there is no wrap-around. Another trick was counterintuitive to me: make the queue update branchless by always writing the value and always updating the head pointer with a boolean (so no advance if the test is false). Also counterintuitive to me: calculating the neighbour count is faster in 8 vectorized loops over the whole array than in one loop with 8 tests per cell.
>
> <sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xnhcc8/2025_day_4_in_review_printing_department/19s4g6eafmn0h/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s4g6eafmn0h)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Nov 4, 2026, 11:16 UTC
> >
> > That's interesting (the 8 full loops), also having the queue large enough as to never wrap around is sneaky!
> >
> > I've been pondering a way to only insert a new dirty cell the first time neighbor counts drop below 4, making the update logic even more complicated but making sure no redundant updates turn up:
> >
> >     for neighbor in [i-stride-1,i-stride,etc] {
> >       let c = buffer[neighbor];
> >       if c & 1 == 0 { continue;} // Already dead
> >       c -= 2; // decrement neighbor count*2
> >       buffer[neighbor] = c;
> >       if c < 8 { // To be removed
> >         dirty.push(neighbor);
> >       }
> >     }
> >
> > I really believe this will turn out faster than what I have now, will try it later today!
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xnhcc8/2025_day_4_in_review_printing_department/19s4ivx8z0jcx/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s4ivx8z0jcx)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Nov 4, 2026, 15:23 UTC
> >
> > I finished my version of a single VecDeque&lt;u16> of rolls to be removed, the final logic was 4 times faster than my previous, but still not quite up to [u/ednl](https://www.reddit.com/user/ednl/) or [u/maneatingape](https://www.reddit.com/user/maneatingape/):
> >
> >     fn part1count(start:usize, end:usize, buffer:&mut Vec<u8>, remove:&mut VecDeque<u16>)-> usize
> >     {
> >         for i in start..end {
> >             let b = buffer[i];
> >             if (b & 1) != 0 && b < 8 {
> >                 remove.push_back(i as u16);
> >             }
> >         }
> >         let remcnt = remove.len();
> >         remcnt
> >     }
> >     
> >     fn part2loop(stride:usize, buffer:&mut Vec<u8>, remove:&mut VecDeque<u16>)-> usize
> >     {
> >         let mut remcnt = 0;
> >         while let Some(i) = remove.pop_front() {
> >             let i:usize = i as usize;
> >             for k in [i-stride-1, i-stride, i-stride+1, i-1, i+1, i+stride-1, i+stride, i+stride+1] {
> >                 buffer[k] -= 2;
> >                 if buffer[k] == 7 { // Alive cell, count 4->3
> >                     remove.push_back(k as u16);
> >                 }
> >             }
> >             buffer[i] -= 1; // Remove this cell
> >             remcnt += 1;
> >         }
> >         remcnt
> >     }
> >
> > So the part1 solution just counts the rolls that should be removed, while pushing them onto the work queue, the part2 loop actually removes them while pushing all newly exposed rolls.  
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xnhcc8/2025_day_4_in_review_printing_department/19s4tvlgdcf7k/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s4tvlgdcf7k)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Nov 4, 2026, 16:21 UTC
> > >
> > > I used a static 1D array as queue which I don't need to re-initialise between timing runs, only reset the head/tail indexes to zero. That probably saves quite a bit of time.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xnhcc8/2025_day_4_in_review_printing_department/19s4wh7rwsem9/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s4wh7rwsem9)</sub>
> > >
> > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Nov 4, 2026, 22:13 UTC
> > > >
> > > > We do have slightly different timing harnesses, I always start the timer directly after reading the input file into a String (memory buffer).
> > > >
> > > > For very short/fast solutions I wrap the process(inp:&str) funtion into a wrapper which calls it 1000 times, then I call the wrapper 1000 times and pick the fastest of those results.
> > > >
> > > > This also means that all parsing, buffer allocations or pre-processing is part of the measured time.
> > > >
> > > > I.e. my posted nanosecond times are the average of 1000 runs.
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xnhcc8/2025_day_4_in_review_printing_department/19s5c6cuxh0ch/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s5c6cuxh0ch)</sub>
> > > >
> > > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Nov 5, 2026, 02:00 UTC · edited Nov 5, 2026, 02:52 UTC
> > > > >
> > > > > No, that's exactly the same. Like I said in my main reply to this post though: this time no parsing at all was needed so I read the input file directly into an array. Or in other words: the string that holds the input file is the same array that I work with. So it's:
> > > > >
> > > > >     read input file in one go with fread
> > > > >     start timer
> > > > >     loop 1000x {
> > > > >         everything else (this time no parsing)
> > > > >         print solution to stdout
> > > > >     }
> > > > >     stop timer
> > > > >     print time to stderr
> > > > >
> > > > > Run this program from the shell in a continuous loop, discard stdout (after checking it's correct), keep minimum of timer, stop running until I see the minimum no longer moving or until I get bored.
> > > > >
> > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xnhcc8/2025_day_4_in_review_printing_department/19s5ma6xriqdc/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s5ma6xriqdc)</sub>
> > > > >
> > > > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Nov 5, 2026, 07:29 UTC
> > > > > >
> > > > > > That's actually better than what I do since I measure times internally while you include the OS overhead to copy (fread) the input file from the file cache to your program, after first doing the same with the program image.
> > > > > >
> > > > > > Well done!
> > > > > >
> > > > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xnhcc8/2025_day_4_in_review_printing_department/19s60yxl8d1j8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s60yxl8d1j8)</sub>
> > > > > >
> > > > > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Nov 5, 2026, 07:43 UTC
> > > > > > >
> > > > > > > I'm not sure we understand each other. The blockquote in my previous reply that starts with `fread`, that's the outline of my program. So the 1000x timer loop is *internal* like yours is too. `fread` is the first thing I do in the program, then I start the timer, so `fread` is *not* included. What I do externally from the bash shell is: run this whole program repeatedly. Every time it runs once, it solves the puzzle and prints the solution 1000x, then prints the average time it took to solve+print once (actually just the total time of the 1000 loops with "µs" replaced by "ns" because that's a factor 1000). From that internally measured average time, I take the minimum over many runs externally. There is no new external time measurement with OS overhead, just a minimum of the internal time.
> > > > > > >
> > > > > > > If that IS what you thought it was, then I don't understand what you're saying is different  :)
> > > > > > >
> > > > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xnhcc8/2025_day_4_in_review_printing_department/19s61lltjwnb8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s61lltjwnb8)</sub>
> > > > > > >
> > > > > > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Nov 5, 2026, 08:45 UTC
> > > > > > > >
> > > > > > > > That's what I previously understood you to be doing, very similar to my own 'take the fastest run that calls the process function 1000 times'. The description you wrote earlier is what I misunderstood!
> > > > > > > >
> > > > > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xnhcc8/2025_day_4_in_review_printing_department/19s64cfn6gp34/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s64cfn6gp34)</sub>
> > > > > > > >
> > > > > > > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Nov 5, 2026, 09:48 UTC
> > > > > > > > >
> > > > > > > > > Alright! I edited my reply with the program outline to hopefully make it clearer for anyone else reading along.
> > > > > > > > >
> > > > > > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xnhcc8/2025_day_4_in_review_printing_department/19s675vuvn2te/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s675vuvn2te)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Nov 5, 2026, 14:31 UTC

I did a [writeup](https://www.reddit.com/r/adventofcode/comments/1pel2ld/2025_day_4any_making_part_2_faster_than_part_1_by/) of various techniques to speed up this problem by utilizing more storage. In the end, the time I spent computing part 2 was shorter than the time I spent on the part 1 computation that set up the memory I needed to use in part 2, under 400ms for my fastest runtime in m4.

I also had fun golfing this one, although my golf was hard-coded to my input size (and I note that not all users got the same input size; mine was 140x140, but my daughter got 136x136). 377 bytes and 90 seconds of runtime; since the golfed version does a lot of redundant work in the name of fewer bytes, when compared to my fast solution.

    define(d,$0efine($@))d(a,e($1-1)e($1)e($1+1))d(x,19740)d(_,`ifelse($1$2,*0,
    ,$1$2,%11,.,$1$2,^11,`d($3).',$1,*,`_($3,eval(len(a($2-141)a($2)a($2+141))
    <5)e($2),$2)_(*,decr($2),$3)',$1$2,&$3,len($2),$1$4,/0,`len(_(*,x,%)) _(&,
    0)',$1,&,`_(&,$3,$3_(*,x,^))',$1$2,/@,`d($4,1)_($3,$4)',$1,/,`_($3,$4)',$#,
    2,`_(/,substr(.$@,1),$1,decr($2))')')d(e,`defn(eval($1))')_(.include(I),x)

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xnhcc8/2025_day_4_in_review_printing_department/19s6jsy4wery9/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s6jsy4wery9)</sub>
