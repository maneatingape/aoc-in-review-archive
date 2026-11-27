# \[2018 Day 5\] In Review (Alchemical Reduction)

`Other`

Today we work on perfecting the suit's size reduction capabilities by reducing polymers.  And very much like Medicine for Rudolph in 2015, we've working on a big molecule, which is represented by a string.

And this time we just want to remove adjacent pairs of letters with opposite "polarity" (case).  And since I was using Perl, I did regex:

    my $pattern = "(" . join( '|', map { "$_\U$_|$_\E$_" } ('a' .. 'z') ) . ")";

    while ($polymer =~ s#$pattern##g) {}
    print "Final reduced size: ", length $polymer, "\n";

Good ol' dynamically creating a huge regex and hammering away.  Looking back, I note the cute use of `\U ... \E`, across the the cases to get both orders with one shift.  Then we've got an empty while loop to keep applying it until done... and unlike Medicine for Rudolph, this doesn't cause things to jam up.  Putting a counter in there, I see that it loops 1155 times, as it reduces 50k of input into less than 10k.

For part 2, since part 1 runs fast enough, I stuck a loop around it and just repeated it 26 times, removing each letter in turn.  It's actually noticeably faster than just doing the first part 26 times, though... sure the strings are slightly shorter, but there's more being gained by losing a letter. 

In putting a counter in part 2, I see that all the letters have about the same number of loops, except the best one... it loops about 2300 times (so double the others).  So it's almost certainly designed to be the best, and there might be a way to detect that.  In my input, that letter also has a lot of pairs in the initial string that get removed in the first pass (the second most of any letter)... which would seem to reduce its potential to be the best to remove.  Clearly there has to be a couple strategically placed ones that break the dam.  But I never looked further, because regex got me the answer fast enough.

⇧ **2** ⇩ (67% upvoted) · 💬 **11** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1sd0ut4/2018_day_5_in_review_alchemical_reduction/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1sd0ut4>

---

**💬 Comments** (12 archived; Reddit counted 11) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 5, 2026, 13:57 UTC

This was an interesting day when I wrote an m4 solution in 2021, for something unrelated to the problem itself. My part 1 solution named a macro "stack" (tracking a stack of incoming bytes), then I renamed it "stack0" for part 2, and my runtime sped up from 5s to 1.8s despite doing 26 more passes on the resulting stack. I traced it to a poor decision that was still in GNU m4 1.4.18 from more than 30 years ago - the original author hard-coded the default hash table size to 511 and used a string hasher that maps "stack" and "substr" to the same bucket for that table size, and in such a manner that collecting thousands of bytes into "stack" made access to the "substr" macro thousands of times slower for parsing the input (ie. most of the time was spent with degrading performance on the parser, not on the actual puzzle). The rename to "stack0" picked a different bucket and thereby ran faster. That was the reason I released m4 1.4.19 that year with a larger default hash table size as well as smarter management of pushdef so that even when macro names collide to the same bucket, the stack depth of one macro no longer impacts the lookup time of another macro.

<sub>⇧ **5** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sd0ut4/2018_day_5_in_review_alchemical_reduction/oefnf74/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oefnf74)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 5, 2026, 16:50 UTC
>
> Wow! This reminds me of when you could get optimisers for BASIC that would  rename all of your variables to single characters.
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sd0ut4/2018_day_5_in_review_alchemical_reduction/oegmk8a/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oegmk8a)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 27, 2026, 12:25 UTC
>
> I have since revisited this problem to get faster performance (cutting from 1.4s down to 600ms), removing all use of regex, substr, and conditionals in the hot loop for part 2 by instead abusing changequote to get an O(n) parse. With a series of 52 macros "A\_" and 53\*52 macros "AB\_", my runtime loop results in this extremely dense trace output, with every character from the part1 s0 stack fanning out to 25 out of 26 other stacks and either pushing or popping based on the character pairing that results:
>
>     m4trace: -4- go -> `s0(`_')-Po(`s0')go`''
>     m4trace: -4- s0(`_') -> `A_'
>     m4trace: -4- A_ -> `sb(`A_')(`sb')sc(`A_')(`sc')sd(`A_')(`sd')se(`A_')(`se')sf(`A_')(`sf')sg(`A_')(`sg')sh(`A_')(`sh')si(`A_')(`si')sj(`A_')(`sj')sk(`A_')(`sk')sl(`A_')(`sl')sm(`A_')(`sm')sn(`A_')(`sn')so(`A_')(`so')sp(`A_')(`sp')sq(`A_')(`sq')sr(`A_')(`sr')ss(`A_')(`ss')st(`A_')(`st')su(`A_')(`su')sv(`A_')(`sv')sw(`A_')(`sw')sx(`A_')(`sx')sy(`A_')(`sy')sz(`A_')(`sz')'
>     m4trace: -4- sb(`A_') -> `dA_'
>     m4trace: -4- dA_(`sb') -> `Pu(`sb',`A$'1)'
>     m4trace: -4- Pu(`sb', `A$1')
>     m4trace: -4- sc(`A_') -> `dA_'
>     m4trace: -4- dA_(`sc') -> `Pu(`sc',`A$'1)'
>     m4trace: -4- Pu(`sc', `A$1')
>     m4trace: -4- sd(`A_') -> `aA_'
>     m4trace: -4- aA_(`sd')
>     m4trace: -4- se(`A_') -> `dA_'
>     m4trace: -4- dA_(`se') -> `Pu(`se',`A$'1)'
>     m4trace: -4- Pu(`se', `A$1')
>     ...
>     m4trace: -4- sz(`A_') -> `dA_'
>     m4trace: -4- dA_(`sz') -> `Pu(`sz',`A$'1)'
>     m4trace: -4- Pu(`sz', `A$1')
>     m4trace: -4- Po(`s0')
>     m4trace: -4- go -> `s0(`_')-Po(`s0')go`''
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sd0ut4/2018_day_5_in_review_alchemical_reduction/ou46zvd/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ou46zvd)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Apr 5, 2026, 12:31 UTC

I couldn't think of good ways to optimise part 2, except maybe to start with the result of part 1. That's not an order of magnitude though.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sd0ut4/2018_day_5_in_review_alchemical_reduction/oef8p0o/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oef8p0o)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Apr 5, 2026, 16:13 UTC
>
> Oh all right, it WAS an order of magnitude! Went from 3.16 ms to 2.8 µs. Maybe not so strange after all when my input had length 50,000 and the first reduction in part 1 was about 11,000.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sd0ut4/2018_day_5_in_review_alchemical_reduction/oegf039/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oegf039)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Apr 5, 2026, 16:59 UTC
> >
> > Pretty chuffed with how much I could simplify the function doing all the work.
> >
> >     static int reduce(char *dst, const char *src, const int len, const int skip)
> >     {
> >         int n = 0;
> >         for (int i = 0; i < len; )
> >             if ((src[i] | 32) == skip)
> >                 i++;
> >             else if (n > 0 && (dst[n - 1] ^ src[i]) == 32) {
> >                 n--;
> >                 i++;
> >             } else
> >                 dst[n++] = src[i++];
> >         return n;
> >     }
> >
> > <sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sd0ut4/2018_day_5_in_review_alchemical_reduction/oegol41/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oegol41)</sub>
> >
> > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Apr 6, 2026, 09:15 UTC
> > >
> > > That's \_exactly\_ how I wanted to optimize my own solution after I took a look at it this morning, except I only worked with the source array. If you pass the same array to both you effectively get the same effect.
> > >
> > > Very nicely done!
> > >
> > > BTW, I did consider placing a guard byte like a space before the input, just so I could avoid the n>0 test inside the core logic.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sd0ut4/2018_day_5_in_review_alchemical_reduction/oel00y3/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oel00y3)</sub>
> > >
> > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Apr 6, 2026, 09:35 UTC
> > > >
> > > > Ah, good idea. But you can still start with n=0 which now doesn't indicate the insertion point but the last insertion. That way you avoid the n-1, too. This got me a blistering speed-up from 279 to 270 µs ;)
> > > >
> > > > (Absolute value depends on measurement; I'm sure it would go down by even more if I do timing loops inside instead of outside the program.)
> > > >
> > > >     static int reduce(char *dst, const char *src, const int len, const int skip)
> > > >     {
> > > >         int n = 0;  // points at last entry (start with zero char as sentinel)
> > > >         for (int i = 0; i < len; ++i)
> > > >             if ((src[i] | 32) != skip) {  // |32 = ASCII tolower(A-Z), nop for a-z
> > > >                 if ((dst[n] ^ src[i]) == 32)  // same letter, opposite case
> > > >                     n--;  // pop from stack
> > > >                 else
> > > >                     dst[++n] = src[i];  // push to stack
> > > >             }
> > > >         return n;
> > > >     }
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sd0ut4/2018_day_5_in_review_alchemical_reduction/oel294i/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oel294i)</sub>
> > > >
> > > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Apr 6, 2026, 16:48 UTC
> > > > >
> > > > > [u/ednl](https://www.reddit.com/user/ednl/) I don't believe this adjustment really makes any significant difference to the generated code, and you still need a dst array which is at least src.len()+1 bytes long to hold the output if no pairs could be eliminated, right?
> > > > >
> > > > > Anyway, I am more worried that this time I am getting an order of magnitude (actually 15 x) worse performance than you are, for effectively the same code: 4200 vs 270 us!?!
> > > > >
> > > > >     fn react2(
> > > > >     dst
> > > > >     :&mut Vec<u8>, inp:&Vec<u8>, skip:u8) -> i64
> > > > >     {
> > > > >       let mut
> > > > >     n
> > > > >      = 0;
> > > > >       for i in 0..inp.len() {
> > > > >         if inp[i] | 32 != skip {
> > > > >             if
> > > > >     dst
> > > > >     [
> > > > >     n
> > > > >     ] ^ inp[i] == 32 {
> > > > >
> > > > >     n
> > > > >      
> > > > >     -=
> > > > >      1;
> > > > >             }
> > > > >             else {
> > > > >
> > > > >     n
> > > > >      
> > > > >     +=
> > > > >      1;
> > > > >
> > > > >     dst
> > > > >     [
> > > > >     n
> > > > >     ] = inp[i];
> > > > >             }
> > > > >         }
> > > > >       }
> > > > >
> > > > >     n
> > > > >      as i64
> > > > >     }
> > > > >     
> > > > >     fn process_both(inp:&str) -> (i64,i64)
> > > > >     {
> > > > >       let poly:Vec<u8> = inp.as_bytes().to_vec();
> > > > >       let mut
> > > > >     dst
> > > > >     :Vec<u8> = vec![0;poly.len()+1];
> > > > >       let p1 = react2(&mut
> > > > >     dst
> > > > >     ,&poly,0);
> > > > >       let mut
> > > > >     p2
> > > > >      = i64::MAX;
> > > > >       for letter in b'a'..=b'z' {
> > > > >           let n = react2(&mut
> > > > >     dst
> > > > >     ,&poly,letter);
> > > > >           if n <
> > > > >     p2
> > > > >      {
> > > > >     p2
> > > > >      = n}
> > > > >       }
> > > > >       (p1,
> > > > >     p2
> > > > >     )
> > > > >     }
> > > > >
> > > > >   
> > > > > Looking at Godbolt it is clear that the small react2() function is actually inlined twice for part1 and part2, this allows the compiler to skip (!) the skip test against 0 for the first (part1) instance!
> > > > >
> > > > > For part2 the full react2() logic is just 20 instructions, with every working value in registers, so I cannot understand why it is so much slower, unless there are huge differences in how much work various inputs require?
> > > > >
> > > > > The latter should still make almost no difference since the algorithm i O(n) and I'm guessing all of you got a 50K byte input file?
> > > > >
> > > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sd0ut4/2018_day_5_in_review_alchemical_reduction/oen5etc/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oen5etc)</sub>
> > > > >
> > > > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Apr 6, 2026, 17:55 UTC
> > > > > >
> > > > > > Yeah, I use variable src and dst because for part 1 I process the data from input to the first stack, and for part 2 each time it's from that first stack to a second stack. From your other reply I see you at least got it down into the 400s. Here's my full code to see how & what I time exactly: https://github.com/ednl/adventofcode/blob/main/2018/05.c
> > > > > >
> > > > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sd0ut4/2018_day_5_in_review_alchemical_reduction/oenkfeu/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oenkfeu)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Apr 6, 2026, 17:20 UTC
> >
> > That's the part that I did not understand initially (see my speed complaint below), I was afraid that removing all prunable pairs first before doing the skip per letter round could fail but now I understand that it can only speed up the part2 process, both by making the input 11K instead of 50K and by providing far fewer opportunities for more pruning. In my case the part2 result was a bit under 7K, so for most letters this must have improved the branch prediction.
> >
> > Thanks!
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sd0ut4/2018_day_5_in_review_alchemical_reduction/oencjj9/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oencjj9)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Apr 6, 2026, 08:22 UTC
>
> Well, just looping the regex version resulted in a 20x time instead of 26x... notably less than I expected (I expected <10%, not 25% difference), but not great.  In doing a Smalltalk version, I did a stack version... and for part 2, I just did 26 stacks simultaneously in the same pass:
>
>     tries := input inject: stacks into: [:stacks :byte |
>                  (1 to: 26) do: [:i |
>                      ((byte \\ 32) ~= i) ifTrue: [
>                          (((stacks at: i) last - byte) abs == 32)
>                              ifTrue:  [ (stacks at: i) removeLast    ]
>                              ifFalse: [ (stacks at: i) addLast: byte ].
>                      ]
>                  ].
>                  stacks
>              ].
>
> And, in spite of the fact that it also has a loop doing 26x the work of part 1, it only takes 9x the time (less than an order of magnitude).  And translating this to Perl, the time is only 4x (and I even added in the `0` case to do part 1 so I was looping 27x there).
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sd0ut4/2018_day_5_in_review_alchemical_reduction/oekugfl/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oekugfl)</sub>
