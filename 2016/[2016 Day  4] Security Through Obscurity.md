# \[2016 Day 4\] In Review (Security Through Obscurity)

`Other`

Still wandering EBHQ, we finally find an "information" kiosk with an encrypted list of rooms (including decoys).  The Easter Bunny sure is paranoid, but since the decode instructions are nearby and poorly hidden, is not great at security.

This the the first problem of the year that really involves working with strings.  And the first task is parsing the input.  Which is a bit of a mess, but regex can easily rip it apart.  Without that, you're going to need to do a little more work.

Smalltalk really shines a bit for things like this, because I can just create a Bag from the string and automatically get the counts for each letter.  For doing the checksum, there is an added quirk in that the sorting is a two-step sort where you need to break ties.  Both of these steps are very approachable problems for a beginner... and then it's just comparing with the checksum and adding up valid ids.  The parsing is probably going to intimidate a beginner more here.

As for part 2, it's applying a Caesar cipher using the id.  The real trick to this question is that it doesn't spell out what to look for.  Dumping the list is fun enough anyways (to see things like "top secret weaponized candy logistics"), and scanning through you can easily find the right one.  The phase "room where North Pole objects are stored" in the problem can easily be seen to refer to "northpole object storage" (I assume this is the same for everyone).  It's a fun little bit of detective work.  Although, I can't help but notice that if the string had been given, there's only three lines in my input with 9-6-7 character room descriptions.  All three are valid, meaning that if I did just grep them out, I'd still have to potentially try them all (part 1 would not help).  But that wouldn't take too long (even with having to wait for timeouts)... and it's probably best to discourage spamming submissions.

Overall, the little bit of detective work makes this one of the problems I remember fondly.  Although I could see people being frustrated or not liking that feature of this one.

⇧ **2** ⇩ (75% upvoted) · 💬 **11** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1qvfguj/2016_day_4_in_review_security_through_obscurity/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1qvfguj>

---

**💬 Comments** (11 archived) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Feb 4, 2026, 10:32 UTC

It's something I thought of later after I already printed out all the decrypted phrases to search for "the room where North Pole objects are stored", but it's also the only line with a unique first word, which I think was by design. So if you had guessed that, a stretch I admit, you didn't need to decrypt anything. For my input:

     1 northpole
    11 projectile
    11 unstable
    12 consumer
    12 corrosive
    12 magnetic
    14 colorful
    14 international
    15 military
    17 top
    17 weaponized
    18 cryogenic
    19 biohazardous
    19 classified
    19 rampaging
    21 radioactive
    22 fuzzy

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qvfguj/2016_day_4_in_review_security_through_obscurity/o3iahwo/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o3iahwo)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 4, 2026, 16:14 UTC

Revisiting today's solution let me discover a bug in BSD's m4 implementation: defn(\`h2',\`h1') is supposed to output the contents of histogram bucket 2 before histogram bucket 1. It works in GNU m4, but in BSD m4, the concatenation is performed in reverse order (h1 before h2).

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qvfguj/2016_day_4_in_review_security_through_obscurity/o3jvto5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o3jvto5)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 4, 2026, 11:30 UTC

While testing corner cases against maneatingape's implementation, I discovered this week that this puzzle has an ambiguous spec - "aa-bb-c-d-e-f-111[acdef]" is a decoy room (b should have been listed in the checksum) but "a-b-c-d-e-f-111[acdef]" might be valid. It is unclear whether ties must be broken before letters are assigned to the checksum, or whether all letters in the checksum must come from the highest frequencies with ties among the selected equal-frequency letters ensuring ascending order but without regard to how the non-selected letters would have sorted. At any rate, it seems that none of the actual input files actually test this corner case, so the difference only shows up when comparing implementations against hand-written corner cases (if you want to write an upping-the-ante part 3 challenge).

One thing I noticed in comparing my m4 implementation to others - some languages make it easier to create a histogram of letters by visiting each byte of the input string (Rust is in this camp), while others make it easier to make 26 queries of how many times a given letter occurs in the overall string (m4 is stronger here). And 26 letters is small enough that you can sort your histogram with an O(n) radix sort rather than the usual O(n log n) general sort.

Once you know the set of decoded first words, you can also verify that "northpole" is the only 9-letter word across the various puzzle inputs that starts with two consecutive letters. So my optimized part 2 solution was to find the one line where index("abcd...yza", line[:2]) has a hit - no decoding needed.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qvfguj/2016_day_4_in_review_security_through_obscurity/o3ih7pa/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o3ih7pa)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Feb 4, 2026, 11:53 UTC
>
> I think that ambiguity is a giant stretch just for the sake of finding a "not technically 100% spelled out" possibility. From the puzzle:
>
> > A room is real (not a decoy) if the checksum is the five most common letters in the encrypted name, in order, with ties broken by alphabetization.
>
> which to me really, really, really strongly suggests that alphabetisation occurs in the encrypted letters. The checksum comes after.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qvfguj/2016_day_4_in_review_security_through_obscurity/o3ik4vz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o3ik4vz)</sub>
>
> > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 4, 2026, 13:13 UTC
> >
> > I thought so too, but maneatingape's solution was faster by NOT requiring that extra validation, and no one has yet reported a failure on their particular input (on my particular input, all decoys were identified well before the need to disambiguate whether the 5th checksum letter skipped any earlier ties).  Whether intentional or accidental, Eric's inputs allow you to get the star even if your solution still has some slop.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qvfguj/2016_day_4_in_review_security_through_obscurity/o3iw3r1/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o3iw3r1)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Feb 4, 2026, 13:24 UTC
> > >
> > > Ah OK that's what you meant, sorry. Of course inputs are always pretty nice but maybe this was intentional for day 4, just a small gimme if you got it slightly "wrong".
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qvfguj/2016_day_4_in_review_security_through_obscurity/o3ixumz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o3ixumz)</sub>
> >
> > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Feb 4, 2026, 15:11 UTC
> > >
> > > Another point of slop is that, for my input at least, there are no decoy rooms with "northpole" in them so I don't even bother doing the valid checksum test for part 2. I don't know if anyone had input with a decoy room that had the target name, but I suspect not for an early day puzzle.
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qvfguj/2016_day_4_in_review_security_through_obscurity/o3jif7a/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o3jif7a)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Feb 4, 2026, 11:12 UTC

Looking back at my solution I was just searching for "northpole".

Thinking about it now it occurs to me that there are only 25 possible encryptions for "northpole", so you could just look for those directly. Either check all 9 letter words against a dictionary of possibilities, or run every encrypted word through a pre-built trie, something like that.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qvfguj/2016_day_4_in_review_security_through_obscurity/o3if0pt/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o3if0pt)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Feb 4, 2026, 11:43 UTC
>
> Maybe, but it is spelled "North Pole" as two words in the puzzle!
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qvfguj/2016_day_4_in_review_security_through_obscurity/o3iiv9b/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o3iiv9b)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 4, 2026, 19:13 UTC
>
>     $ sed -nE 's/^(ab|bc|cd|de|ef|fg|gh|hi|ij|jk|kl|lm|mn|op|pq|qr|rs|st|tu|uv|vw|wx|xy|yz|za)[^0-9]*([0-9]*).*/\2/p' < day4.input
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qvfguj/2016_day_4_in_review_security_through_obscurity/o3kz0gl/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o3kz0gl)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 4, 2026, 17:24 UTC

I wonder how many beginner coders brute-force the Caesar cipher by doing 343 steps of incrementing the character and special-casing z (as spelled out in the instructions), instead of the much faster (char-'a' + 343%26)%26+'a'.  With no four-digit numbers, this is still in the realm of practicable.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qvfguj/2016_day_4_in_review_security_through_obscurity/o3kb180/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o3kb180)</sub>
