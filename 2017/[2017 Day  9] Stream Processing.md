# \[2017 Day 09\] In Review (Stream Processing)

`Other`

Today we're blocked by a stream of characters full of garbage.  And so we have some parsing to do.

The input is a single long line... the grammar is nested braces with sections of garbage in angle brackets.  The garbage has an attempt at cleanup involving "escaping" characters in it with `!`... making them as to be ignored, not as literals.

And you could probably throw regex at it in various ways... but you need to track nested depths to sum them... and patterns where some characters aren't "real" add complexity.  So I just went for recursive descent.  Recursive descent parsers are very simple to write... each rule gets a little function which is a simple state machine that works on the stream while dealing with the tokens and recursing when there's a sub-rule to parse.  Making it a form of mutual recursion.  Although, not really in this case.  There are only two rules... the one to read a group recurses, but the eat garbage one doesn't.  The beauty of recursive descent is that the functions tend to be small, simple, easy to write, and I immediately understood everything looking at it now years later.

As far as a puzzle goes, this is a collection of things done earlier, combined into something bigger.  This was a Saturday puzzle, so beginners not familiar with parsing recursive structures would have some more time to work on it.

⇧ **1** ⇩ (60% upvoted) · 💬 **17** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1roseb8/2017_day_09_in_review_stream_processing/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1roseb8>

---

**💬 Comments** (17 archived) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Mar 9, 2026, 08:16 UTC

I also did a recursive descent parser because they often produce neat code. Looking at it again now with my current 'reduce memory and avoid deep callstacks' hat on, I think this one can be solved with just a state machine augmented with a current depth counter; no stack needed.

I've got a fair few puzzles to go before I'm rewriting my 2017 solutions though!

<sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1roseb8/2017_day_09_in_review_stream_processing/o9ge2e8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9ge2e8)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 9, 2026, 08:26 UTC
>
> Yes, definitely possible because that's what I did :) Kept track of index, group, score, count (all ints starting from 0) and garbage (bool).
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1roseb8/2017_day_09_in_review_stream_processing/o9geza6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9geza6)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 10, 2026, 01:12 UTC

I came up with an insane way to avoid garbage/clean branching, *and* no while loop. In C:

        const char *c = input;
    clean:
        switch (*c++) {
            case '\0': /* fall-through */
            case '\n':                   goto done;
            case '<' :                   goto garbage;
            case '{' : group++;          goto clean;
            case '}' : score += group--; goto clean;
            default  :                   goto clean;
        }
    garbage:
        switch (*c++) {
            case '!': c++;      goto garbage;
            case '>':           goto clean;
            default : count++;  goto garbage;
        }
    done:
        printf("%d %d\n", score, count);

In an internal timing loop of 1000 repetitions, does not include reading the input file, it runs in 13.9 µs per loop on an Apple M4. Bigger than usual difference with the Raspberry Pi 5: 78.2 µs, my guess is because of cache vs. file size. [Source](https://github.com/ednl/adventofcode/blob/main/2017/09.c).

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1roseb8/2017_day_09_in_review_stream_processing/o9lbqwr/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9lbqwr)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Mar 10, 2026, 07:55 UTC
>
> That's both very impressive and truly awful, well done! :)
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1roseb8/2017_day_09_in_review_stream_processing/o9mt4qr/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9mt4qr)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Mar 10, 2026, 08:11 UTC
>
> That is pretty much exactly as I would have solved it in asm, 30-40 years ago!
>
> I would have appended a newline after reading in the input, just to avoid having to check for hitting the end of a non-terminated input.
>
> The pattern is more or less the same as my first word count program which would switch between whitespace and inside\_a\_word state, jumping between them when hitting a boundary.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1roseb8/2017_day_09_in_review_stream_processing/o9muqnq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9muqnq)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 10, 2026, 08:18 UTC
> >
> > Yep, my commit message was: "assembly-like spaghetti code is a lot faster..."
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1roseb8/2017_day_09_in_review_stream_processing/o9mvhwo/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9mvhwo)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Mar 10, 2026, 13:15 UTC
>
> Here's my asm version of this
>
>     ;; RSI -> input, RCX = len
>     ;; return values in RAX and RDX
>     ;; RBX = nesting level
>       xor rax,rax
>       xor rdx,rdx
>       xor rbx,rbx
>       xor rdi,rdi
>       add rcx,rsi
>     clean:
>       cmp rsi,rcx
>        jae done
>       lodsb
>       cmp al,'<'
>        je garbage
>       cmp al,'{
>        jne skip1
>       inc rbx
>        jmp clean
>     skip1:
>       cmp al,'}'
>        jne clean
>       add rdi,rbx
>       dec rbx
>        jmp clean
>     
>     increment_count:
>       inc rdx
>     garbage:
>       cmp rsi,rcx
>        jae done
>       lodsb
>       cmp al,'>'
>        je clean
>       cmp al,'!'
>        jne increment_count
>       inc rdx
>        jmp garbage
>     done:
>       mov rax,rdi   ;; RAX and RDX has part1, part2 answers
>
> It is probably obvious that this algorithm would run equally well in either 32-bit or 16-bit mode!
>
> Adding instruction bytes from memory, this looks like about 54 bytes of code (in 16/32/64-bit mode) unless there's a few size override prefixes I've overlooked for 32/64?
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1roseb8/2017_day_09_in_review_stream_processing/o9nx24u/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9nx24u)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 10, 2026, 13:44 UTC
> >
> > Clang 22 for x86-64 with `-std=gnu23 -O3` according to Godbolt: https://godbolt.org/z/6Yoqa9bze
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1roseb8/2017_day_09_in_review_stream_processing/o9o28eq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9o28eq)</sub>
> >
> > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Mar 10, 2026, 13:59 UTC
> > >
> > > OK, your code would be a little bit smaller & faster if you defined the various counters as local variables, and only moved them into the result vars at the end: This way you would avoid all the internal stores to \[score\] and \[group\].
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1roseb8/2017_day_09_in_review_stream_processing/o9o5223/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9o5223)</sub>
> > >
> > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 10, 2026, 15:02 UTC
> > > >
> > > > I didn't look at what the compiler made of it, I only measured time, and for some reason it was a little faster with globals than locals (on my arm64 computer with clang 17)
> > > >
> > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1roseb8/2017_day_09_in_review_stream_processing/o9oh4gv/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9oh4gv)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Mar 10, 2026, 08:19 UTC

No parser here, just a Rust program written before I knew much Rust:

It treated the input as a Vec&lt;u8> and used an explicit index i to access the bytes, converting them back to char before comparing against the various special values. (This was because I didn't know about the b'{' syntax. :-( )

OTOH, it still ran in 37 us on my Surface Pro 7 which is over 6 years old (and EOL from Microsoft), haven't tested on my regular machine yet.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1roseb8/2017_day_09_in_review_stream_processing/o9mvivm/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9mvivm)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Mar 10, 2026, 08:52 UTC
>
> OK, after 15 min of fixing up the code to be a bit more Rusty, the time dropped all the way to 10.6 us, still on that old Surface. :-)
>
> Looking at [u/maneatingape](https://www.reddit.com/user/maneatingape/) 's code, he is using a pair of nested match blocks instead of my if blocks all ending in continue, but that should just be syntactic sugar! The compiler internal representation should have been very close to identical, but it seems like my version is significantly faster?
>
> I'll have to verify this some more...
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1roseb8/2017_day_09_in_review_stream_processing/o9mytk7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9mytk7)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 10, 2026, 09:07 UTC
> >
> > Ya, I'd be interested to see what you are actually measuring, because that's another 25% faster than my "asm" code. I put build and run instructions in the source file that I linked, so you can try it with your own input. It accepts piped input. Maybe, like day 6, the inputs are very different? My answers were 20530 and 9978.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1roseb8/2017_day_09_in_review_stream_processing/o9n0dza/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9n0dza)</sub>
> >
> > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Mar 10, 2026, 10:11 UTC
> > >
> > > I might very well be measuring something slightly bogus on these \_very\_ fast solutions:
> > >
> > > I have found that if I pass &input to my process function, I can run it a bunch of times without having the compiler noticing that the results should be constant and therefore eliminating the loop!
> > >
> > >     let bench_result = run_benchmark(1000, |_| { process(&input); }); bench_result.print_stats();
> > >
> > > Of these 1000 runs, the fastest was 7.9 us but the average significantly higher. That however is probably caused by the fact that I am currently running multithreaded LiDAR processing at the same time. Usually I see that the average is within 10-20% of the fastest, but the slowest could easily be 10x that.
> > >
> > > Also, our inputs are \_very\_ different, I got 7616 and 3838!
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1roseb8/2017_day_09_in_review_stream_processing/o9n73o0/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9n73o0)</sub>
> > >
> > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 10, 2026, 10:23 UTC
> > > >
> > > > Ah right, that input difference might explain most of it!
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1roseb8/2017_day_09_in_review_stream_processing/o9n8fm1/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9n8fm1)</sub>
>
> > **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Mar 10, 2026, 10:27 UTC
> >
> > If you share your code, I'm happy to benchmark on my machine to calculate a relative % speedup.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1roseb8/2017_day_09_in_review_stream_processing/o9n8wti/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9n8wti)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 9, 2026, 10:31 UTC

I originally solved with a state machine (a single while(getchar) loop in C); adding all of three lines of code to also track count in part 2 with a git comment of "where's the challenge?". I had a bit more fun in m4 - which lacks regex and where naive byte-at-a-time iteration is inherently quadratic (m4 has to re-parse the tail of the string each time you use substr to extract off one byte at the head). There, I came up with a way to abuse translit and changequote to turn all copies of any one byte in the input stream into a multi byte quote sequence in a mere O(n) effort. Repeat that 5 times for {}<>! at which point one more translit converts the injected bytes into macro calls that advance through the input a chunk at a time rather than a byte at a time, and with only O(n) effort, using 2 macros per metacharacter determined by whether the parse was in or out of <>. In the process, I noted I only needed 9 states instead of 10 - ! never appears outside of <>.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1roseb8/2017_day_09_in_review_stream_processing/o9grwjz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9grwjz)</sub>
