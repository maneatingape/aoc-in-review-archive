# \[2021 Day 3\] In Review (Binary Diagnostic)

`Other`

Concerned over some odd creaking sounds we decide to run some diagnostics.  First power consumption and then life support.  Both of these are done with the same list of binary data.

The input is a list of 12 binary-digit numbers with leading 0s intact.  They are unique, and so represent a little under 1/4th of all the values.

For part 1 (power consumption), we first want the most common value at each digit position.  And you can do it either direction.  With Perl I left things as strings until the very end and went forwards, with dc I had to read the input as numbers, and used `2~` to divmod the bits off.  In either case, once you have gamma, epsilon (the least common value) is just the bitwise negation, and that's easily done with XOR of 0xFFF (and so `$gamma * ($gamma ^ 0xFFF)`).  dc doesn't have bitwise operators, but full bitmasks are a special case and so `4095r-` ("4095 - gamma").

Part 2 (life support) is more complicated.  We use the digits in order starting from the high bit, to progressively filter the list down until there's only one remaining.  The same general idea as part 1 applies... for the current bit you want figure out which value is more common.  For Oxygen you want to keep the dominant list (with tie-breakers going to 1) and for CO2 it's the other list (with tie-breaks going to 0).  From my dc solution there's this table:

    # 0s - 1s | +'ve  0   -'ve
    # --------+---------=--------
    # Oxygen  |  0    1    1
    # CO2     |  1    0    0

Which shows that the two are negations of each other.  And so I wrote a function that takes a bool  for that (0 or 1) and XORs the test (call it twice and multiply for the answer):

    sub filter {
        my ($negate, @list) = @_;
    
        for (my $i = 0; @list > 1; $i++) {
            my $ones = scalar grep {$_->[$i]} @list;
            my $next = ($ones >= (@list / 2)) ^ $negate;
    
            @list = grep {$_->[$i] == $next} @list;
        }
    
        return (oct("0b" . join('', $list[0]->@*)));
    }

Nothing fancy, and although its being inefficient (grepping the list twice), the run time is nothing anyways.

Smalltalk pays more for that and so made it worth cleaning up... we build the lists to start and compare sizes.  Then we can do `self become: sort first value` to make the current set (this is done as an extension method of Set) the selected option.  `#become:` is a fun low-level method in Smalltalk, it makes all internal references switch what they refer to... `True become: False` is famously a way to crash Smalltalk.

The above don't have to worry about one of the catches in this problem...  that the filter is defined to stop as soon as there's only 1 option left.  It'd be ambiguous without that... if you don't stop, then in the case of CO2 (where this happens for my input) you'd start flipping the bits (with O2 you'd still get the right value, but for my input O2 goes to the last bit).

For my dc solution, though... it needed to handle that.  Because it rips bits off the high bit with divmod, and so only keeps lists of the remaining low bits around.  So when things stop, it needs to shift the accumulated value and add in the remainder.  I also only did it as a script that does one of the filterings, and then used the command line with dc to do it twice and multiply:

    dc -e`dc -e"2048 sb [1r-] sN" -e'2i' -finput -fdc-p2.dc` \
       -e`dc -e"2048 sb []    sN" -e'2i' -finput -fdc-p2.dc` \
       -e'*p'

dc-p2.dc script: [https://pastebin.com/upqnhcQG](https://pastebin.com/upqnhcQG)

Parameterizing the starting high bit (in b) and the macro to negate the check (in N).  The `2i` switches the input to binary, and the top of the script does `Ai` to return to decimal.

The other fun features of this dc script are: 

* the use of the S and G arrays to provide macros for two-dimensional array access.
*  `0Sn`to clear the array that counts the bits (push on the register pushes the array too) 
* the above mentioned special handling needed in the `q` macro 
* it needs to reload the stack from the correct array for the next iteration 
* the 0 and 1 lists not being cleared, but having garbage at the top from previous loops

So another really fun one.

⇧ **2** ⇩ (100% upvoted) · 💬 **3** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1um6mz2/2021_day_3_in_review_binary_diagnostic/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1um6mz2>

---

**💬 Comments** (4 archived; Reddit counted 3) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 3, 2026, 11:33 UTC

This one has some nice properties for solving faster than repeated list searches. For part 1, if you set up 12 counters (one per lane) you can increment the right counter as you read the file one byte at a time. Then gamma is determined in 12 checks of which counters are > 500 - much faster than 12000 visits to elements of your list of integers to mask out the right lane. For part 2, you can create an array of 8192 counters which you populate as you read the input. Then you can use that array to do a binary search for the right value - 12 searches for the oxygen generator, and 12 for the CO2 scrubber. Much faster than crawling the list 12 times and filtering it into a smaller list.

In fact, there's two different ways to do the table of 8192 counters. My first approach was to store a count of every prefix of the input, with an encoding that unambiguously shows how many bits of the number are included. Since the array indices are 13 bits, but I'm storing 12 values per line encountered, I represent the number of remaining bits as a sequence of 1s followed by a lone zero, at which point 13-width-1 of that index represent the leading n bits of the numbers that share that frequency counter. For the first line of the example, 00100, that works out to incrementing 0b111100 (prefix 0 needs four more bits; this counter determines the first bit of oxygen vs CO2), then 0b111000 (prefix 00 needs 3 more bits; this counter is visited only if the first counter says to use 0 as the first bit), then 0b110001 (prefix 001 needs 2 more bits), 0b100010 (prefix 0010 needs 1 more bit), and finally 0b000100 (the full line - if your binary search selects this half of the array, the index is your answer). Since the input files have an unstated assumption of no duplicates, the indices with leading 0 will never be more than 1. My approach makes 12000 increments while parsing the file, at which point the O(log n) lookups for part 2 are in the noise. (The table actually only needs 8190 entries - 0b1111111111111 does not represent anything, and I didn't use 0b1111111111110 for the 0-width prefix, but if I had done a 13th increment per line, then that entry would sum to 1000 for the total number of strings counted)

Maneatingape saw my idea and improved it further. A table of 8192 elements with log n lookup is a balanced binary tree, so you can encode it that way instead of my prefix way (if you've ever written a minheap engine, you'll recognize this). In this encoding, you leave entry 0 vacant, entry 1 is the root, and every non-leaf node N has its two children at 2N and 2N+1. That means the 4096 leaf nodes start at offset 4096. Then during parse, you write 1 to each leaf node encountered (per my example before, visiting 00100 writes 1 to array[0b100100]), followed by an O(n) pass over recursively smaller halves of the table to set each parent node to the sum of its two children (0b010010 becomes array[0b100100]+array[0b100101], and so forth). This only requires 5096 writes rather than 12000 to populate the array (still O(n) but a nicer coefficient). It saved another 10% runtime off my solution.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1um6mz2/2021_day_3_in_review_binary_diagnostic/ovaszjt/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ovaszjt)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jul 3, 2026, 14:02 UTC
>
> >For part 1, if you set up 12 counters (one per lane) you can increment the right counter as you read the file one byte at a time. Then gamma is determined in 12 checks of which counters are > 500 - much faster than 12000 visits to elements of your list of integers to mask out the right lane.
>
> I never considered that an optimization.  That's just kind of just what you do in my book.  As I said, with languages that can handle strings, I left it as string data right until the end.  lt's ripped apart already... why convert them to ints to rip them apart again?  Just sum into a count table as you go, then build the answer string and convert that.  With a low level language like C, that becomes reading things one character at a time, just out of simplicity.  It's only with dc where I get the numbers as ints that I have to rip them apart.  And you can't do it with masking even if you wanted to (no bitwise operators), so you divmod the bits off the bottom, looking at each only once.  Exactly the same as going through the input one character at a time... except that leading zeros can be skipped (my dc script never sees them, the starting point is already stack of ints from its perspective), so it's even less accesses.
>
> As for part 2, you don't actually go though the list 12 times... much like a binary search, the possibilities get halved each iteration, so its going to work out to passing over about twice.  And not even that, because you don't ever look again at bits you've seen before... you only look at \~2000 of the 12000.  As I said, my Perl version runs in "nothing" time... I just use the shell \`time\` to measure things, and with that there's no difference the times you see between this and the the same script with the work line commented out.  There was just no point in looking further, or even bothering to fix the obvious inefficiency.  For Smalltalk, it is measurable, it's about 0.05s on top of a load time of 0.4s.  The dc version runs the same, 0.05s... but the load time is shorter.  All this is about as small as \`time\` can reasonably measure.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1um6mz2/2021_day_3_in_review_binary_diagnostic/ovbjz0g/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ovbjz0g)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 3, 2026, 12:13 UTC

My fun trick for this day was golfing part 1 to 228 bytes of GNU m4 (alas, I did not try to golf part 2).

    eval(define(d,push$0ef($@))d(B,`d(`$1',1defn(`$1'))')d(b,`B(`x'y)a')d(a,`B(`y')')d(c,`B(`z')d(`y')')patsubst(translit(include(I),01
    ,abc),.,\& )popdef(`y')d(l,`ifelse($2,y,$1*(`0b'y^$1),`l((2*$1+(0r1:x$2>0r1:z/2)),1$2)')')l(0))

That 0r1:x syntax is a GNU m4 extension for counting a unary number.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1um6mz2/2021_day_3_in_review_binary_diagnostic/ovazldd/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ovazldd)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 8, 2026, 03:18 UTC
>
> I've now done parts 1 and 2 in parallel, in 393 bytes:
>
>     eval(define(d,push$0ef($@))d(B,`d(`$1',1defn(`$1'))')d(b,`B(`x'y)e(1)')d(c,d(a,
>     e(0))`d(`y')d(`z')')d(e,`d(`z',z`$1')B(z)B(`y')')patsubst(translit(include(I),01
>     ,abc),.,\& )popdef(`y')d(l,`ifelse($2,y,$1*(4095^$1),`l((2*$1+(0r1:x$2>500)),
>     1$2)')')l(0))d(f,`g($1,defn(`$2'1),defn(`$2'0),$2)')d(g,`ifelse($2$3,,`0b'$4,
>     `f($1,$4ifelse($2,,0,$3,,1,eval(0r1:0$2>=0r1:0$3==$1)))')') eval(f(1)*f(0))
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1um6mz2/2021_day_3_in_review_binary_diagnostic/ow7weox/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ow7weox)</sub>
