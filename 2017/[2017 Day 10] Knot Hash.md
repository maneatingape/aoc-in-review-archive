# \[2017 Day 10\] In Review (Knot Hash)

`Other`

Today we get introduced to the Knot Hash.  Complete with a reminder not to trust the Elves with cryptography.

We first get introduced to the physical idea behind the hash involving twisting a loop of string at different points.  Fortunately, we don't have to just go with that as the specification.  This is one of the nice problems where we immediately move onto a description of exactly what to do, step-by-step, with an example explaining in detail at every step what to do.  Probably a good idea for a puzzle involving writing a hash function.  This isn't exactly the sort of thing that can be easily debugged.  It's very abstract and precise, and the goal of a hash function is chaos.  Close isn't really an option... if you get things slightly wrong the answers are going to be completely wrong.

Part 1 makes sure that we can process a sequence of the string twisting operations correctly.  And the general grab a section and reverse it, is something that has been touched on in other puzzles.  Making sure that that's in order (including cases where things wrap around) is a good start to making sure that part 2 will go well.

Because for part 2, we do the real hashing.  For starters, instead of treating the input as a list of numbers in ASCII, we treat it as bytes using the ASCII values of the characters in the list of numbers.  Which increases the size of the input, before we take on a few seeding primes.  And then it wants us to do all that 64 times.  Apparently I was feeling cute when I did this, because I just did this:

    push( @Input, @Input ) foreach (1 .. 6);

Doubling the input 6 times is a way to do that.  It doesn't even really impact things... Perl is pretty efficient at this sort of thing.  The script does return immediately... it's not like this hash is taxing Perl just hammering at it with its array functions (like `reverse` and `splice`).

The ultimate hash value is done by XORing 16 byte blocks.  Providing a 128-bit number that is asked for in hexi-decimal.  My understanding is that this is case insensitive... which is nice.  Some languages don't have support for both.

This puzzle is mostly one that's an exercise in implementing a spec.  The Knot Hash isn't used for anything on this day.  That's saved for later.

⇧ **1** ⇩ (67% upvoted) · 💬 **1** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1rpsh6n/2017_day_10_in_review_knot_hash/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1rpsh6n>

---

**💬 Comments** (2 archived; Reddit counted 1) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 10, 2026, 14:23 UTC

This puzzle was very much an exercise in following the spec.  But there was still plenty of room for exploration on how to make it efficient.  For my m4 solution, I tried four different approaches:

1. Store the ring as an array of 256 bytes. Each reverse iterates by swapping two bytes at a time. Runtime about 400ms
2. Store the ring in a LIFO stack of bytes. Each reverse of N items pulls N items off the main stack into a second (second stack is in reverse order), then copies that second stack to a third (third stack is in original order), then copies the third stack back to the main (now the main stack has reverse order for those N items). Runtime about 2 seconds.
3. Store the ring in list of packed strings, with up to 8 numbers per entry, and specializations for quickly splitting or reversing anywhere from 1-8 numbers off of a packed entry, as well as re-packing adjacent smaller entries into one larger. Runtime about 1 second.
4. Store the ring as a string of length 512 bytes with a 2-byte hex encoding for each item.  Wrapping accomplished by concatenating the string with itself before grabbing a substr of a desired length.  Reverse accomplished via vectorizing the approach into as many as 31 elements at a time via a giant translit; runtime about 100ms:

&#8203;

    define(`_rv', `ifelse(eval($2<=62), 1, `', `$0(substr(`$1', 62), eval(
      $2-62))')translit(
      ``ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789'',
      `8967452301yzwxuvstqropmnklijghefcdabYZWXUVSTQROPMNKLIJGHEFCDAB', `$1')')

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rpsh6n/2017_day_10_in_review_knot_hash/o9o9kx6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9o9kx6)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Mar 14, 2026, 16:12 UTC

For this one my Rust code simply did it directly following the instructions, starting with a 256 byte buffer containing \[0..255\], then all the address math did a &255 mask at the end.

This means that I did a manual reverse of all the sub-arrays, here I could obviously employ a 16-byte SSE permute operation to swap the byte order of a 16-byte chunk, then copy back the relevant subsections, but running at 28-29 us was fast enough back when I first solved it. :-)

        let mut
    pos
    : usize = 0;
        let mut
    skip
    : usize = 0;
        for _ in 0..64 {
            for len in seq {
                let mut
    l
     = *len as usize;
                let mut
    b
     =
    pos
    ;
                let mut
    e
     = (
    pos
     +
    l
    ) & 255;
                while
    l
     > 1 {

    e
     = (
    e
    +255) & 255;  // e--
                    let n =
    bytes
    [
    b
    ];

    bytes
    [
    b
    ] =
    bytes
    [
    e
    ];

    bytes
    [
    e
    ] = n;

    b
     = (
    b
    +1) & 255;

    l
     
    -=
     2;
                }

    pos
     = (
    pos
     + *len as usize +
    skip
    ) & 255;

    skip
     
    +=
     1;
            }
        }

PS. Every time I post a code snippet from vscode, Reddit reformats it into a new line for every token, then I have to go back in and manually reformat it! What am I doing wrong?  

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rpsh6n/2017_day_10_in_review_knot_hash/oaf6ujv/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oaf6ujv)</sub>
