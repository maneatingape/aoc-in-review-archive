# \[2020 Day 2\] In Review (Password Philosophy)

`Other`

In order to make our flight, we need to rent a toboggan to get to the coast.  But in order to do that, we need to fix rental shop's password database.  And so we get a classic type of puzzle, string validation.

Each string this time has its own special rule, given by two numbers and a letter.  The numbers are presented as a range, but only used as such for part 1.

For part 1, we want letter counts... and that's always fun with Smalltalk, where it's just "throw the string in a Bag" (a Bag being a multiset... internally you expect it to be a dictionary mapping values to their counts).   Resulting the in the check being `range includes: (password asBag occurrencesOf: letter)`.  An example that really shows the era that Smalltalk was created in (where natural language-like was the goal).  Of course, you don't need anything that fancy, making things very approachable for a beginner.  You only have one letter of interest, so you can just iterate over the string and count it (parsing the input is harder).

For part 2, you just need to look at the positions in the original string, which seems simpler.  But it does add two small complications... one is that the indexing is base-1.  Which is how Smalltalk indexes strings (so this one was extra nice for Smalltalk)... but most modern languages are base-0 and need to shift (and the problem provides warning in the description that this will be needed... it is day 2).  The other is that it wants only one of the ends to match.  Which just means, we should use our old friend XOR (exclusive-or).  Something that's always nice to remind or show beginners that it exists.  Because it is a very useful thing.

⇧ **4** ⇩ (100% upvoted) · 💬 **15** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1tujcdm/2020_day_2_in_review_password_philosophy/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1tujcdm>

---

**💬 Comments** (16 archived; Reddit counted 15) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 2, 2026, 08:24 UTC

I read the input file into a char array and parsed char-by-char, so I could let the virtual password string start 1 char back to make direct use of the 1-based min/max, which I thought was a fun solution:

    for (const char *c = input; *c; ++c) {
        // [snip range and letter parsing]
        const char *const pwd = c - 1;  // start one back to use 1-based min/max
        // [snip part 1]
        valid2 += (pwd[min] == letter) ^ (pwd[max] == letter);

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tujcdm/2020_day_2_in_review_password_philosophy/opa3ohl/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opa3ohl)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jun 2, 2026, 11:39 UTC
>
> Fun C & C++ trivia: it's possible, depending on how you've declared and initialised input, that pwd = c - 1 might be undefined behaviour, even if you never dereference pwd\[0\]!
>
> Some older hardware will hard fault if you generate a pointer to invalid memory, regardless of whether or not you read from that memory, so the standard err'd on the side of caution and put it all under the UB banner. Google is letting me down a bit, but the segmented memory model on the 80286 is apparently one such architecture and the 68000 might be another.
>
> Raymond Chen has a neat [post](https://devblogs.microsoft.com/oldnewthing/20170927-00/?p=97095) covering a related topic for checking if a pointer is within a given range, where the obvious test from a flat memory model might give you an incorrect answer.
>
> I like it when little language quirks like that reveal something of the history of computing.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tujcdm/2020_day_2_in_review_password_philosophy/opasvrx/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opasvrx)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 2, 2026, 11:59 UTC
> >
> > That is always good to keep in mind! But it's not applicable here: `c` is a char pointer to a char array, so a) no alignment issues, and `c` has already advanced into the array before taking subtracting 1, so b) `c-1` is always `>= 0`.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tujcdm/2020_day_2_in_review_password_philosophy/opaw9ln/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opaw9ln)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 2, 2026, 19:30 UTC

Yes! I've been waiting for this one since I realized that it was one of the Perl solutions I had lost:

I wrote a new Rust solution literally from scratch, in a style that is very, very close to what I would have done in asm or C. 😄

It assumes all the input is as specified but makes sure that there is a final newline after the last line.

This way the combined parser/solver knows that the newline will end the current password.

Since the "proof of the puddling is in the eating" I compared my runtime with [u/maneatingape](https://www.reddit.com/user/maneatingape/), and for the first time ever I have a solution which is significantly faster, in fact about 5X faster: 7 vs 35 us.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tujcdm/2020_day_2_in_review_password_philosophy/opdltvq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opdltvq)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 2, 2026, 21:49 UTC
>
> I imagine we did about the same and the difference is down to architecture and measuring protocol, but I got 4.31 µs: https://github.com/ednl/adventofcode/blob/main/2020/02.c
>
> Compilation and testing command in a comment at the top.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tujcdm/2020_day_2_in_review_password_philosophy/opefbx3/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opefbx3)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 3, 2026, 09:32 UTC
> >
> > [u/ednl](https://www.reddit.com/user/ednl/)  You should test using subtraction instead of AND to mask '0'..'9':
> >
> >  from = c\[0\] - '0';
> >
> >  to = c\[2\]\*10+c\[3\] - ('0'\*11);
> >
> > That's a single SUB instead of two AND in the two-digit case, and the sub can be merged into a LEA when combining the first and second digit. 😄
> >
> > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tujcdm/2020_day_2_in_review_password_philosophy/ophdu84/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ophdu84)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 3, 2026, 09:52 UTC
> > >
> > > Neat idea, I can see how it would help especially if there are more multidigit numbers, and if SUB is about as fast as AND. I got a very slight speedup on my M4: from 4.31 to 4.29 µs. But on Raspberry Pi 5, it went from 13.1 to 15.5 µs! SUB might be slow.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tujcdm/2020_day_2_in_review_password_philosophy/ophg7dh/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ophg7dh)</sub>
> > >
> > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 3, 2026, 12:55 UTC
> > > >
> > > > Afaik, almost every CPU made since at least 1980 have had ADD/SUB on the critical path as single-cycle instructions. All the logical ops (AND/OR/XOR/NOT) have then been dead easy to fit within the same gate/timing budget.
> > > >
> > > > Interesting info re. the Pi!
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tujcdm/2020_day_2_in_review_password_philosophy/opi8t2j/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opi8t2j)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 3, 2026, 05:24 UTC
> >
> > Your solution potentially saves one branch per line due to that fancy switch statement which directly fixes the lengths of both range numbers, but the compiler still need to generate at least two branches for the three alternatives.
> >
> >
> > Otherwise exactly equivalent.
> >
> >
> > Last night I wrote a pure asm solution for fun, it used about half as many instructions as what Godbolt shows for my Rust, but will likely only be marginally faster on a modern CPU.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tujcdm/2020_day_2_in_review_password_philosophy/opgk780/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opgk780)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 3, 2026, 08:58 UTC
> > >
> > > Yes, the switch is strange of course: it spells out all the work you would normally do in a more general function, but that was my big idea in order to squeeze every last microsecond out of it.
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tujcdm/2020_day_2_in_review_password_philosophy/oph9vgu/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oph9vgu)</sub>
> > >
> > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 3, 2026, 09:26 UTC
> > > >
> > > > I modified my code to use u8 as much as possible, this reduced the runtime to 4.5 us, but the timing is extremely brittle: It depends on location in memory to some degree, because when I removed the call to the usize-based original version, the timing increased by 1-2 us, and this is very repeatable.
> > > >
> > > > Reinsert the call so that the old code still exists in memory before the u8 version and I get back those sub-5 us times!
> > > >
> > > >     fn process8(inp:&str) -> (usize, usize)
> > > >     {
> > > >         let bytes = inp.as_bytes();
> > > >         let mut i = 0;
> > > >         let mut part1 = 0;
> > > >         let mut part2 = 0;
> > > >         while i < bytes.len() {
> > > >             let mut fra = bytes[i]-b'0';
> > > >             i += 1;
> > > >             while bytes[i] != b'-' {
> > > >                 fra = fra*10 + bytes[i] - b'0';
> > > >                 i += 1;
> > > >             }
> > > >             i += 1; // Skip '-'
> > > >             let mut til  = bytes[i]-b'0';
> > > >             i += 1;
> > > >             while bytes[i] != b' ' {
> > > >                 til = til*10 + bytes[i] - b'0';
> > > >                 i += 1;
> > > >             }
> > > >             // First space, after nn-mm
> > > >             let target = bytes[i+1];
> > > >             i += 4; // Skip ' A: '
> > > >             let mut lettercount:u8 = 0;
> > > >             let pstart = i-1; // Password string is 1-indexed
> > > >             //println!("{fra}-{til} {}: {pstart}", target);
> > > >             while bytes[i] >= b'a' {
> > > >                 let b = bytes[i];
> > > >                 i+=1;
> > > >                 lettercount += (b == target) as u8;
> > > >             }
> > > >             // Found end of current line, check results:
> > > >             part1 += ((lettercount >= fra) & (lettercount <= til)) as usize;
> > > >             part2 += ((bytes[pstart+fra as usize] == target) ^ (bytes[pstart+til as usize] == target)) as usize;
> > > >             i += 1;
> > > >         }
> > > >         (part1, part2)
> > > >     }
> > > >
> > > > Strange!
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tujcdm/2020_day_2_in_review_password_philosophy/ophd5h3/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ophd5h3)</sub>

> **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Jun 3, 2026, 06:59 UTC
>
> Neat! Do you have a link to the code?
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tujcdm/2020_day_2_in_review_password_philosophy/opgw5i5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opgw5i5)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 3, 2026, 09:12 UTC
> >
> > and here's the Godbolt link with Rust source and x64 disasm:
> >
> > [https://godbolt.org/z/vn75n4P4E](https://godbolt.org/z/vn75n4P4E)
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tujcdm/2020_day_2_in_review_password_philosophy/ophbgmt/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ophbgmt)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 3, 2026, 08:06 UTC
> >
> > Here's the asm I wrote but never ran, should be very easy to follow:
> >
> >     asm {
> >       xor eax,eax
> >       xor ebx,ebx
> >       mov rsi,[inp]
> >       mov rcx,[rsi+8]
> >       mov rsi,[rsi] ;; RSI -> start of input
> >       add rcx,rsi   ;; RCX -> end of input
> >
> >       xor r3,r3     ;; part1
> >       xor r4,r4     ;; part2
> >
> >     nextline:
> >       xor r0,r0     ;; fra
> >       mov al,byte ptr [rsi]
> >       inc rsi
> >     nfra:
> >       lea r0,[r0+r0*4]
> >       lea r0,[rax+r0*2-'0']
> >       mov al,byte ptr [rsi]
> >       inc rsi
> >       cmp al,'-'
> >        jne nfra
> >     
> >       xor r1,r1     ;; til
> >       mov al,byte ptr [rsi]
> >       inc rsi
> >     ntil:
> >       lea r1,[r1+r1*4]
> >       lea r1,[rax+r1*2-'0']
> >       mov al,byte ptr [rsi]
> >       inc rsi
> >       cmp al,' '
> >        jne ntil
> >
> >       mov dl,[rsi+1]  ;; target
> >       lea rdi,[rsi+3] ;; password start - 1 for for zero based index
> >       add rsi,4       ;; password
> >
> >       xor r2,r2     ;; targetcount
> >       mov al,byte ptr [rsi]
> >       inc rsi
> >       xor ebx,ebx   ;; SETE destination
> >     npass:
> >       cmp al,dl
> >       mov al,byte ptr [rsi]
> >       sete bl
> >       inc rsi
> >       add r2,rbx
> >       cmp al,'a'
> >        jae npass
> >     ;; newline found, update part1&2
> >     
> >       cmp dl,[rdi+r0]
> >       sete al
> >       sub r2,r0
> >       cmp dl,[rsi+r1]
> >       sete bl
> >       sub r1,r0
> >       xor rax,rbx ;; Exactly one match needed for part2
> >       add r4,rax
> >     
> >       cmp r2,r1
> >       setbe al
> >       add r3,rax    ;; part1 += targetcount-fra <= til-fra
> >
> >       cmp rsi,rcx
> >        jb nextline
> >     
> >     
> >
> >   
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tujcdm/2020_day_2_in_review_password_philosophy/oph3zfi/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oph3zfi)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jun 2, 2026, 19:56 UTC

Looking at my solution I was clearly still trying to scratch the itch of having a C++ equivalent of C#'s Enumerable library, so my solution looked like:

        int64_t answer = MakeEnumerator(ReadAllLines(input))
            ->Where([&format](const string& s)
                {
                    smatch m;
                    regex_match(s, m, format);
                    int minRepeats = stoi(m[1].str());
                    int maxRepeats = stoi(m[2].str());
                    string password = m[4].str();
                    int64_t numRepeats = count(password.begin(), password.end(), m[3].str()[0]);
                    return (numRepeats >= minRepeats) && (numRepeats <= maxRepeats);
                })
            ->Count();

I kept building out on the library as needed and eventually ended up with some nifty utilities:

        map<int64_t, int64_t> ranges = Enumerable::Regex(rangesInput, regex{ R"((\d+)-(\d+))" })
            ->Select<pair<int64_t, int64_t>>([](const smatch& m)
                {
                    return make_pair(stoll(m[1].str()), stoll(m[2].str()));
                })
            ->ToMap<int64_t, int64_t>();

Not quite as terse as the original C# inspiration, but that's mainly down to C++'s clunky lambda syntax compared to C#. Plus I decided to make the return types explicitly required in the template parameters, because the libraries which try to do automatic deduction on continuation-style lambdas end up being un-debuggable nightmares in anything but fair weather.

This is one of the things I love most about AoC; it gives you freedom to just try out new ideas in a context that's a bit more 'real' than a toy example, but still nowhere near needing production-quality code.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tujcdm/2020_day_2_in_review_password_philosophy/opdrdfk/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opdrdfk)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 10, 2026, 12:22 UTC

(No idea why reddit hides this post from me, but I finally get to see it thanks to a direct link posted by ednl). My m4 solution finishes in under 20ms; this is just an O(n) pass over the input file, except that in m4, actually parsing the file in O(n) requires some creative thinking. My original solution used an O(n\^2) substr() split based on using index() to search for newline (350ms runtime); but when I switched to an O(n log n) recursive split-in-half approach, my solution started failing because I managed to cause a collision where cutting a string in the input in half resulted in a live macro name that expanded at the wrong time; thankfully the input uses all lowercase, so a translit to uppercase before splitting anything avoids the collision (50ms runtime). More recently, I figured out an O(n) approach that involves using translit to change newline to ")" for a true O(n) parse, and gets the runtime to 15ms.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tujcdm/2020_day_2_in_review_password_philosophy/oqtpddg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqtpddg)</sub>
