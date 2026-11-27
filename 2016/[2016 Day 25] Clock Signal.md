# \[2016 Day 25\] In Review (Clock Signal)

`Other`

And so we come to the end and finally get to work on the timing signal we were collecting stars for.  Since we're broadcasting it via an EBHQ antenna, that means we get to do assembunny again.

Brute forcing the answer here is simple enough to do.  You want some way to call the VM with increasing numbers to put in register `a`, and a way to detect that it's looping.  I just hacked in the loop check by noticing there's a infinite loop at the bottom `jnz 1 -21`... that's going to keep the signal going and it comes after `jnz a -19` which is clearly the internal loop that processes the input (and checking where the infinite loop goes, we see that a is getting reset to it initial value before that).  So I abort if the output breaks the pattern, and accept if it manages to do the outside loop twice.  Brute forcing that way takes a few seconds, but it works... and without looking at what the code does.  

My input also has a couple `jnz 0 0`, a no-op... including one before the `out` instruction.  There's no particular reason to have them... this code isn't self-modifying and none of the jumps are calculated (ie have a register as the second parameter).  It could be because of differences in people's inputs, or maybe it's just a reference to the fact that we're doing "timing".  From my experience with working with assembly for device drivers... sometimes you need a no-op sequence to burn a few cycles on purpose.

Anyways, looking at the code, we see that it's doing divmod on a key value (the multiplication of two numbers in the input + the input register `a`) with repeated subtraction (via decrement loop).  Essentially breaking off binary digits one at a time from the least significant end.  And so we want to make that value the next largest number of the form 0b101010...10.  And so we can just do this:

    sed '/ [1-9][0-9]/!d;s/[^0-9]//g' input | dc -f- -e'*2[4*2+rd3Rd3R>L]dsLxr-p'

Grab the two multidigit positive numbers with sed... feed them to dc, which multiplies them, and then loops by starting with 2 (0b10) and shifting and appending more (4*2+).  When it's larger, we stop, subtract and print.  But in the case of my input... the answer is in my input!  It's the second number we extract with sed... so technically, just piping to `dc -f- -ep` works for me.

But since, I've been working on tidying up the other assembunny where I added `mul`.  I did a version today where I added `div` and `mod`.  And decided to clean the job up more.  If I'm using Perl, I should really be slurping the whole input and using multiline regex.  Not hacking things in.

    # Replace multiply pattern:
    $input =~ s[inc (\w)\ndec (\w)\njnz \2 -2\ndec (\w)\njnz \3 -5]
               [mul $3 $2\nadd $2 $1\ncpy 0 $2\ncpy 0 $3\njnz 0 0 ]mg;

    # Replace addition pattern:
    $input =~ s[inc (\w)\ndec (\w)\njnz \2 -2]
               [add $2 $1\ncpy 0 $2\njnz 0 0 ]mg;

    # Replacing divmod pattern:
    $input =~ s[cpy (\d+) (\w)\njnz (\w) 2\njnz 1 6\ndec \3\ndec \2\njnz \2 -4\ninc (\w)\njnz 1 -7]
               [cpy $3 $2\ncpy $3 $4\ndiv $1 $4\nmod $1 $2\njnz $2 2\nadd 2 $2\ncpy 0 $3\njnz 0 0 ]mg;

I kept the same number of instructions that I replaced.  Each time I needed one no-op (after spending the space to clear registers that would be zeroed... even though that's not needed for the cases here, there's space for it).  Another note is that the original divmod block I replaced, doesn't actually calculate mod... it gives c=2 instead of 0.  Which it corrects with a c=2-c calculation block before doing the `out c`.  Here, I actually do the mod and uncorrect it so that block will still do its job.   Because again, there was space to fill with some assembly.  And I didn't want to replace everything, just the loop that takes up most of the time.

And so we come to the end of year 2.  It's clearly a more refined year.  There are a couple meaty problems, and you can certainly get away with more brute force now that you would have been able to in 2016.  One thing I did notice going through this time, is that test examples are fairly sparse or overly simple in this year.  That's probably the biggest thing that marks this as an early year and still not fully refined.

⇧ **2** ⇩ (75% upvoted) · 💬 **3** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1re7smp/2016_day_25_in_review_clock_signal/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1re7smp>

---

**💬 Comments** (4 archived; Reddit counted 3) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 25, 2026, 14:02 UTC

My original implementation just brute forced, and used the 'jnz 0 0' nop as the point at where I checked if all 4 registers matched any earlier seen state (if so, I must be looping) or if the output has gone wrong (if so, kill the program, increment the start, and try again).  It took 5.6 million steps, and 16 seconds of m4 execution.  Merely adding the add, mul, and divmod peepholes (for jnz -2, -5, and -7) in 2021 sped that up to 15k steps and under 100ms, all without ever analyzing WHAT the program was doing.  It wasn't until this year that I even noticed that it was outputting the binary representation of a number from least-significant bit upwards before looping, because I had always been killing the program at the first wrong output - had I noticed that, I could have just run the program with input 0 until it loops to learn what value to then stick in register a, instead of iterating over successively larger starts.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1re7smp/2016_day_25_in_review_clock_signal/o7bsf5k/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o7bsf5k)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Feb 25, 2026, 14:36 UTC

Just to mention that the input format is a little more general than that: my input has a 1- and 3-digit number to multiply as the basis, and a different 3-digit number as answer.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1re7smp/2016_day_25_in_review_clock_signal/o7byuzl/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o7byuzl)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Feb 28, 2026, 07:11 UTC
>
> Yeah, I was trying to be more robust that just using line numbers so I made the assumption that the numbers wouldn't be that small.  Instead of using the more hacky data mining of grabbing the numbers by fixed line numbers with `sed -n '2,3s/[^0-9]//gp'`.  
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1re7smp/2016_day_25_in_review_clock_signal/o7uce9c/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o7uce9c)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Feb 25, 2026, 22:17 UTC

I also brute forced this in Perl, it took 3.1 seconds to find the answer, which was also the first value that generated more than 4 repeats of the (0,1) pattern. If that hadn't been fast enough I would have used Rust and generated a custom function for each statement.

I did not think of proving actual looping by looking for previously seen combinations, thanks [u/e\_blake](https://www.reddit.com/user/e_blake/) !

The real hardcore method does a binary translation of the source into Rust or C, but that requires a two-step process. (Or it did so the two times I fell back on such an approach.)

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1re7smp/2016_day_25_in_review_clock_signal/o7eqgmn/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o7eqgmn)</sub>
