# \[2019 Day 4\] In Review (Secure Container)

`Other`

On reaching the Venus fuel depot we find out that the password has been lost.  And so we get a string validation problem... where the strings are numbers.   Much like day 11 in 2015, but there the "numbers" were base base-26 using letters, and we just wanted the next valid string.  Here we want a count of valid strings in a range.

As is usual for these, you can throw regex at them for a programmer efficient solution:

    print "Part 1: ", scalar(grep { m#(.)\1# && m#^0*1*2*3*4*5*6*7*8*9*$# } ($start .. $end)), "\n";

Without regex, that's still a very easy state machine to write to do those two checks.  And part 2 is a simple modification there.  But for regex, I just dynamically built one to handle "exactly two":

    my $re = '(' . join('|', map {my $n = "[^$_]"; "(^|$n)$_$_($n|\$)"} (0 .. 9)) . ')';

Of course, that's a bit slow.  And GNU Smalltalk is slow enough, so I did a better solution there.  Essentially getting back to that 2015 problem.  Much like how runs allowed for jumping sections easily there (to the point that it felt foolish to have coded anything once I saw the answer), the increasing nature here means that large amount of values can be jumped.  And easily!

So I made a class to iterate in that fashion.  The `next` method is just:

    next [
        curr := curr + 1.
        ((curr \\ 10) == 0) ifTrue: [curr := self fillRight]. " Fill when we rollover "
        ^curr
    ]

Because if the current number was valid, then a rollover in the final digit is the only time the invariant gets broken.  The `fillRight` method fixes that, by finding the last non-zero and replacing all the zeros to the end with it (filling out):

    fillRight [
        | last |
        ^((curr asString) collect: [:d | (d = $0) ifTrue:  [last]
                                                  ifFalse: [last := d]
         ]) asInteger.
    ]

A similar state machine in the constructor finds the first number with increasing digits to give us the valid number for this to stand on (good ol' induction... the base case is important).

Of course, that still doesn't cover the sets of two or more.  But since the number is sorted, we just need to worry about digit counts.  And so we can just:

    runs := pass curr asString asBag valuesAndCounts values.

Throw all the digits in a Bag and get a list of the counts (it's a bit confusing here at first glance, because the "valuesAndCounts" gives us a list of Associations which has the "counts" in the "values" (and the digits in the keys)).  If `runs contains: [:len | len >= 2]` then we're valid for part 1, and if `runs includes: 2` we're valid for part 2.

And so, we've got the typical string validation experience.  Regex and state machines.  And I do love writing state machines.  And I do like these problems that are revisits of old ones... and this one is definitely a refined and improved version.

⇧ **2** ⇩ (100% upvoted) · 💬 **3** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1t3ayl0/2019_day_4_in_review_secure_container/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1t3ayl0>

---

**💬 Comments** (3 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 4, 2026, 12:43 UTC

My C solution in 2019 just brute-forced all 6-digit numbers from start to end. My m4 solution in 2021 was a bit smarter with a 6-deep nested loop:

     forloop_var(`a', 1, 9, `forloop_var(`b', a, 9, `forloop_var(`c', b, 9,
       `forloop_var(`d', c, 9, `forloop_var(`e', d, 9, `forloop_var(`f', e, 9,
       `check(a, b, c, d, e, f)')')')')')')

Although now I do wonder if just incrementing a six-digit number and checking for 0 in the result would be faster.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t3ayl0/2019_day_4_in_review_secure_container/ojuuahu/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ojuuahu)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · May 4, 2026, 14:27 UTC

Inspired by [/u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/) 's manual decimal number counting for 2015 day 4, I did the same here, but it's simpler because all the numbers have the same fixed length. Runs in 4.87 µs on an Apple M4.

    typedef union pwd {
        uint64_t num;
        struct { uint8_t arr[8]; };  // access single bytes in ::num
    } Pwd;
    
    static void incr(Pwd *p)
    {
        p->arr[0]++;  // increase unit
        for (int i = 0; i < LEN && p->arr[i] == 10; ) {  // digit overflow
            p->arr[i++] = 0;  // current digit: zero
            p->arr[i]++;      // next digit: increase
        }
        // Digits must be non-decreasing from most to least significant
        for (int i = LEN - 1; i > 0; --i)
            if (p->arr[i - 1] < p->arr[i])
                p->arr[i - 1] = p->arr[i];
    }
    
    const char *c = input;
    const Pwd start = { parseint(&c) };
    const Pwd stop  = { parseint(&c) };
    for (Pwd pwd = start; pwd.num <= stop.num; incr(&pwd)) {
        // [...]
    }

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t3ayl0/2019_day_4_in_review_secure_container/ojveoz3/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ojveoz3)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · May 4, 2026, 16:24 UTC
>
> The first LEN could/should be LEN - 1 but for some weird reason (I didn't check the compiled assembly code) it's a little slower.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t3ayl0/2019_day_4_in_review_secure_container/ojw4l5n/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ojw4l5n)</sub>
