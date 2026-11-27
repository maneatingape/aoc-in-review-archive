# \[2019 Day 11\] In Review (Space Police)

`Other`

Today we get a warning from the Space Police and need to build an emergency hull painting robot (we have painting emergencies often enough that this is a thing?) to put our registration on the hull.

Today's Intcode puzzle seems to be about checking that we're ready to attach the input and output to custom applications.  If you have a good API, this is short and sweet.  Two short functions/methods to use the Intcode machine to get the data, and a function to display it.

Part 1 is another Langston's Ant thing... this one shows what's interesting about Intcode type problems.  If we're given the details of the machine to implement, then we need to be given a starting grid in order to have different answers.  The Intcode machine reverses that... everyone starts blank, and the input is a black box.  You could reverse engineer it, but it's simpler to just use the Intcode machine and not care.  This allows for types of problems that couldn't be done otherwise.

Part 2 outputs the ASCII art text of our identifier.  Initially when I ran it, I just dumped the final image.  But, on the day, I followed up with a version using `curses` to show the painting in action.  And when you do that, you see the zig-zag pattern the robot takes.  It was clear that there wasn't any funny state machine over tracing going on.  And so it works fine with replacing the input subroutine with `input => sub{1}`.

So with that, I figured there were some big numbers that were bit patterns of the image that it was dumping.  They were not hard to spot, and outputting the first in binary and the bits along the pattern I saw it tracing revealed it wasn't being obfuscated (other than with the path).  And so I initially did a reverse engineered solution that just grabbed those numbers and traced them out (jumping the bot and reversing it every two).

But, that's not very robust, so I decided to improve it a notch, by having the code find the numbers.  To do that, I use this loop:

    for (my $curr = $code[4] + 6; $code[$curr] != 99; $curr = &get_value( $curr + 4 )) {
        ...
    }

Address 4 is the jump location for part 2.  This is the location of the instructions that build the stack frame, with the first setting the bit pattern we want, and the one after (at `$curr + 4`), setting the address to return to.  Which is either the next place we want, or the code for a turnaround (in which case it will have opcode 3, because those are a sequence of in/out/out) immediately followed by it.  When we get a turnaround, we can use it to reposition the robot (the turns are given by the second `out`).  Which leaves us on the instruction with the magic number (which we can get with `&get_value( $curr )`... that's the function that gets the value from a set instruction).  Once we have that, we rip it into 4-bit chunks and trace out the little `u`s.  And so, I have a solution that runs several times faster than the VM one (not that part 2 takes any time, it's 8k instructions to part 1's 100k).  And it's still capable of some flexibility (wider image or more layers in addition to different sized part 1s).  The point of doing this originally was to explore the code, more than out of need to have a faster solution.

⇧ **5** ⇩ (100% upvoted) · 💬 **1** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1t9yqqx/2019_day_11_in_review_space_police/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1t9yqqx>

---

**💬 Comments** (2 archived; Reddit counted 1) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 11, 2026, 12:54 UTC

Part 1 is definitely slower than part 2, and I don't see any obvious way to speed up part 1 by bypassing the intcode, so much as in optimizing how my code interacts with the intcode I/O loop.  I had fun implementing OCR for this one in barem4; for example, recognizing the letter B is:

    mkocr((1,(1,(1,(0,
          (1,(0,(0,(1,
          (1,(1,(1,(0,
          (1,(0,(0,(1,
          (1,(0,(0,(1,
          (1,(1,(1,(0,
          ())))))))))))))))))))))))), `B')_

plus the logic to massage the output grid into a form that can compare blocks of bits against the macros defined by mkocr.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t9yqqx/2019_day_11_in_review_space_police/ol65zt4/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ol65zt4)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 30, 2026, 21:53 UTC
>
> I spent more time analyzing the part 1 code. It is straight-line code - a constant number (magic number between 900 and 1100 based on the puzzle) of ten repetitions of the same inner kernel of instructions, plus some random scattered no-ops interspersed randomly (such as reading memory at offsets like 1105 that resemble intcode, but happen to be a 0 value because they reside beyond initialized memory and are never written), or jumping if the contents of memory 0 are false (which is really just fall-through, since memory zero is never 0).  The kernel is: read input, invert it (via mul by -1 then add 1), output it, compare it to the saved value from last iteration, and output the result of the comparison. So, if you read in the initial 10 bits of saved values, and the magic number for repetitions, you can do the same 10-step shift-register to stir your own state without using intcode.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t9yqqx/2019_day_11_in_review_space_police/oou512g/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oou512g)</sub>
