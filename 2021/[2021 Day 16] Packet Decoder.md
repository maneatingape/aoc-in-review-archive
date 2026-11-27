# \[2021 Day 16\] In Review (Packet Decoder)

`Other`

Having left the cave, the Elves send us a transmission in a binary format, which has actually not been stored in binary but hexadecimal text.  Which is fine, I suppose, because for processing the format I turned it into binary text.  It talks about being glad we're not using BYTE format... and yet still, I used bytes for bits (this is another problem where I had to turn off "portability" warnings for my Perl solution, because I was using `oct` to convert binary number strings that were over 32-bits... there are 6 of those when processing my input).

This is the type of problem I think of as a "work problem"... because it's very much like tasks I've done many times on the job.  I was the file format guy at one company, and could read and write RIFF headers.  Writing systems to handle all sorts of binary formats, including proprietary ones.  So reading this spec and writing code for it was second nature for me.  You create some simple functions for handling the different data fields nicely, and then you build a simple recursive descent parser that handles the parsing of packets and subpackets.  As stated above, the format is technically binary, but you you get it as a text hex dump.  And I just converted it into a binary number string and dealt with that.  Padding to nybbles is a thing for some values, but most of it is odd lengths and unpadded, so it's much simpler to use a format that allows easily grabbing the next n bits.

And for Smalltalk, I went with a very typical way... I streamed the data.  I created a BitStream class (hiding the manipulation of the data as String a bit).  You can just ask for `next`  or `next: n` and it will grab that number of bits from the stream and give you the number back.  For handling the subpackets, I grab the next n-bits, but a BitStream on them, and put a PacketDecoder on that.  Thus that section naturally gets eaten at the current level, and the subpackets only see the data they're allowed to work on (because they're in their own parser object).  It's a simple thing but it keeps things sane and helps make sure that I didn't end up debugging a mess.

For the Perl version, I didn't use streams, I used its string processing to do similar... the string was passed by-reference, allowing the processor to remove chunks with `substr` to pass to the next layer down and have that section also removed from what their caller was seeing.  Making it the same stream state-machine type behaviour.

For part 1, it just wants us to do a simple parse, and to check that we've done it right, there's a field to sum in the packets. For part 2, we get operations to perform on the packets.  And since I had recursive descent, it's just collecting results like regular recursive algorithms.  You recurse to get values, collect them and perform the job, and pass that up.  I chose to put the operations in a hash of anonymous subs (yes, this could have been an array):

    my %operations = (
                     0 => sub { sum @_ },
                     1 => sub { product @_ },
                     2 => sub { min @_ },
                     3 => sub { max @_ },
                     5 => sub { int($_[0] > $_[1]) },
                     6 => sub { int($_[0] < $_[1]) },
                     7 => sub { int($_[0] == $_[1]) }
                 );

Which means that I just `&{$operations{$type}}( @vals )` to do the calculations after collecting the @vals.

I call these "work problems", but it's not because I think of them as work or a big job.  I tend to find these quite fun.  Unlike actual work, I don't have to stick in a lot of framework for maintainability, sanity, security, versioning, etc.  Here I just get to write a little parser.  And although I've done that many times, I still find doing one a light and fun thing to do.  But, its probably a lot heavier for people that have never had to deal file formats (probably more common these days where a lot of serialization is often just plain text in a common format with a million parsers to choose from).

⇧ **2** ⇩ (75% upvoted) · 💬 **3** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1uxz8l2/2021_day_16_in_review_packet_decoder/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1uxz8l2>

---

**💬 Comments** (4 archived; Reddit counted 3) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jul 16, 2026, 11:10 UTC

I'm pleased with how neat the code for my recursive solution came out, so I'm really not looking forward to rewriting it with an explicit stack based solution for the Pico. I'm tempted instead to carefully look at the stack frame size and see if the max recursion depth could guarantee to keep the total stack under \~2kb.

I definitely enjoyed the puzzle for this day, but I'm starting to wonder why I'm making so much work for myself 😂

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uxz8l2/2021_day_16_in_review_packet_decoder/oxv5sj5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oxv5sj5)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Jul 17, 2026, 06:35 UTC
>
> Max call depth for my input (1396 chars long) is quite large: 22.
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uxz8l2/2021_day_16_in_review_packet_decoder/oy1ktat/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oy1ktat)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 17, 2026, 02:13 UTC

This one was a relatively easy solve for me, but I did have to rework my initial solution that got part 1 and the example to support the larger-than-32-bit answers in my input for part 2.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uxz8l2/2021_day_16_in_review_packet_decoder/oy0i8fk/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oy0i8fk)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jul 19, 2026, 09:55 UTC

For this one my Perl code emulated how I would have solved it in asm, starting with first converting the hex input to a pure bitstring, but using one byte per bit. All the subsequent parsing picked up substrings from the bit array.

I used an explicit '@stack' to hold all operands while decoding the packets (my input only has a single 1400 byte line).

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uxz8l2/2021_day_16_in_review_packet_decoder/oyg75de/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oyg75de)</sub>
