# \[2017 Day 18\] In Review (Duet)

`Other`

Today we find a tablet with Duet assembly code... and make assumptions.  And that goes as well as it normally does.

So I did my usual with a dispatch hash table for the op codes.  And for part 1, that's simple and fast.  The code for `snd` sets a variable, and the code for `rcv` outputs it and stops the program.  Simple and makes sure that you've got all the basics functioning.

Part 2 is were things get interesting, because it's not sound, it's send and receive between two running processes.  So you need a way to do that.  You could just do that literally, fork the process or spawn threads and run communication between them.  But, since it's a simple job, I implemented it as part of virtual machine.

Basically, I created a process table that keeps the state stuff (ip, registers, queue) for each of the two processes.  I use the code from part 1, but now things are references... which I swap between the two when `yield()` is called.  Co-operative multitasking is fine for this problem, even though it makes the point that the processes could be operating at any speed.  What's important is the communication is through queues, and the processes block when the queue is empty.  So that forces the order and syncs things.

It means that my `rcv` code looks like this:

    'rcv' => sub {
                my ($a) = @_;

                if (@$InQ) {
                    $Reg->{$a} = shift( @$InQ );
                } else {
                    &yield();

                    # process is now the other one
                    if ($Code[$$Ip][0] eq 'rcv' and !@$InQ) {
                        print "Process #1 sent $count values.\n";
                        exit;
                    }
                    $$Ip--;
                }
             },

If we have stuff in the queue, we receive it.  If not yield... at which point we're suddenly the other process.  Which is fine, because this is the only yield... this is where you return to, except for the first yield (because that process is still at the beginning).  Which is why we check that the current process is at `rcv` before checking if we have deadlock (yield happens when the process has an empty queue, and if it didn't send anything before that, then we're both blocked).  Otherwise, the `$$Ip--` to cancel the $$Ip++ in the VM loop, so the machine will proceed to just run this `rcv` command again to receive the next item.

It's a bit of a hack, and if there were more places to block on and yield at then it would lead to a mess.  But that's not the case.

As for what the code does... process #0 runs a loop with a PRNG again based on M31 (non-Andromeda).  It sends the list to process #1, which jumps over this code... and then they both the run the same block which does a sort of the numbers using the queues.  It's not efficient, but with the short list it's really fast anyways, so there's nothing more really needed.

I did make a separate input with a 482 long list (chosen because it's the first time the PRNG in mine hits 0).  It takes a couple seconds.  I also did a Perl transcode of the assembly... it naturally runs much faster.

I do like that this assembly problem upped things again... with the multi-processing.  I did enjoy thinking about how to implement the little co-op multitask, more than if I had just decided to use actual system multitasking.  I used to do multi-threaded stuff all the time, but I tend to avoid doing it for AoC.

⇧ **1** ⇩ (67% upvoted) · 💬 **4** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1rwzsbd/2017_day_18_in_review_duet/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1rwzsbd>

---

**💬 Comments** (4 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 18, 2026, 12:15 UTC · edited Mar 18, 2026, 12:23 UTC

This one was easy enough to reverse-engineer: program 0 generates 127 integers from a seed, where the seed is the only thing differing between different input files.  Then program 1 and 0 alternate between rounds of a bubble sort: each loop does 127 rcv and 126 pairwise comparisons to do one round of sorting zero or more elements to swap places to later in the list, and 127 snd of the results, followed by jumping back to the rcv if any swaps occurred or to deadlock otherwise.  So faster than emulating the program, I just manually generated the same 127 integers (part 1 is the last number generated), tracked how many rounds of bubble sort are required to reach fully ordered, and use 127 times half that number for part 2.  It's not every day that you HAVE to use an O(n<sup>2</sup>) sort algorithm to get the correct answer!

Like day 15, the generator can be done in 32-bit math without division, although this time it requires four multiplies instead of two per generation because the constant is no longer a mere 16 bits; on the bright side, the 16th bit of 8505\*129749 is 0, so there are fewer bits to carry when splitting 16/15:

    define(`R', `R1(eval(`$1*(33676/2)+((($1*20077+$2*33676)&65535)<<15)
      +((($1*20077+$2*33676)>>16)&65535)+$2*20077+12345'))')
    define(`R1', `eval(`($1&2147483647)+($1<0)')')
    define(`p', seed)
    define(`prep', `define(`p', R((p>>15), (p&32767)))pushdef(`l', eval(p%10000))')
    forloop_arg(1, 127, `prep')

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rwzsbd/2017_day_18_in_review_duet/ob3t18n/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ob3t18n)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Mar 18, 2026, 11:47 UTC

I'm relatively pleased with how clean my VMs are starting to look by this point. With enough previous examples I've abstracted the parsing into a relatively common set-up that can be driven through a table similar to:

        const vector<pair<string_view, function<Instruction(const string&)>>> assemblyTable =
        {
            { "snd"sv, [](const string& s) { return ParseSingle(Op::Snd, "snd %s", s); } },
            { "set"sv, [](const string& s) { return ParseDouble(Op::Set, "set %s %s", s); } },
            { "add"sv, [](const string& s) { return ParseDouble(Op::Add, "add %s %s", s); } },
            { "mul"sv, [](const string& s) { return ParseDouble(Op::Mul, "mul %s %s", s); } },
            { "mod"sv, [](const string& s) { return ParseDouble(Op::Mod, "mod %s %s", s); } },
            { "rcv"sv, [](const string& s) { return ParseSingle(Op::Rcv, "rcv %s", s); } },
            { "jgz"sv, [](const string& s) { return ParseDouble(Op::Jgz, "jgz %s %s", s); } },
        };

I faffed with coroutines when starting to learn Python for the year of IntCode, but I found them to be a giant pain in the neck for that flavour of puzzle.

For this puzzle I just had two different halting modes that my Execute function could return; one for a full finish and on for a waiting halt. That seems to produce the cleanest code.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rwzsbd/2017_day_18_in_review_duet/ob3ou3i/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ob3ou3i)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Mar 19, 2026, 13:05 UTC · edited Mar 19, 2026, 13:10 UTC

My Rust version did this one in a very straightfowrard manner, using a pair of VecDeque's to handle cross-process communication: In a big loop {}

The per-thread context was just the ip, register content and the local output queue, it would run until it had no more items in the input queue, then return to where the main loop would add the resulting output queue items to the other threads input queue, then run that one: (It ran in 10 ms, so nothing particularly fast here, I even re-parsed the program code on every call to the run2() function!)

        loop {
            let r1:VecDeque<i64>;
            let r2:VecDeque<i64>;
            (ip1,r2) = run2(0, &mut reg1, &mut rcv1, ip1, lines.clone());
            p2 += r2.len() as i64;
            rcv2.extend(r2);
            (ip2,r1) = run2(1, &mut reg2, &mut rcv2, ip2, lines.clone());
            rcv1.extend(r1);
            if rcv1.len() == 0 && rcv2.len() == 0 { return p2; }
        }

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rwzsbd/2017_day_18_in_review_duet/obaprt3/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_obaprt3)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Mar 19, 2026, 18:33 UTC
>
> I just realized that all the opcodes differ in the second byte!
>
>             match words[0].as_bytes()[1] {
>                 b'e' => reg[r] = val, // set
>                 b'd' => reg[r]
>     +=
>      val, // add
>                 b'u' => reg[r]
>     *=
>      val, // mul
>                 b'o' => reg[r]
>     %=
>      val, // mod
>                 b'g' => if jgz {ip
>     +=
>      val - 1;}, // jgz
>                 b'n' => sendq.push_back(reg[r]), // snd
>                 b'c' => if recvq.len() == 0 {return (ip,sendq); } else // rcv
>                     { reg[r] = recvq.pop_front().unwrap();},
>                 _ => println!("Bad instruction {li}"),
>             }
>             ip
>     +=
>      1;
>
> This was maybe 10% faster.  
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rwzsbd/2017_day_18_in_review_duet/obclmmi/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_obclmmi)</sub>
