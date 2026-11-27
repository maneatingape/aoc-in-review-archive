# \[2016 Day 21\] In Review (Scrambled Letters and Hash)

`Other`

We're finally on task today with breaking into the Easter Bunny's computer system, and need to encrypt/decrypt a password to break in.

Part 1 is a fairly simple task of string manipulation.  It breaks up into a bunch of small pieces that can be written and tested independently.  Parsing the input is one of the bigger jobs.  And, as I've stated before, with sentence inputs like this, I'll sometimes just grab the text from the input or the problem description and add captures to turn it into a regex... this is nice and self documenting.  In this case, I went with just if-else:

        if (m#swap position (\d) with position (\d)#) {
            ...
        } elsif (m#swap letter (\w) with letter (\w)#) {
            .
            .
            .

Had I wanted to do it as a table, I would have taken the first two words as the key, and all the one character words as the parameters.  Which makes for:

    my %rules = (
        'swap position' => sub { ... },
        'swap letter'   => sub { ... },
            .
            .
            .

With a process block of:

    while (<>) {
        my ($cmd) = m#^(\w+ \w+)#;
        my @args  = m#\b(\w)\b#g;

        &{$rules{$cmd}}( @args );
    }

Part 2 adds the complication that be need to decrypt, and go backwards.  This sort of continues the early theme of having to change from processing the input in the nature sequential way to a less natural one: backwards by line.

And we need to do inverses of the operations.  Most of which are self-inverses already, and the rotate left/right are mutual inverses (so you just need to swap them).  The only real job is "rotate based on position of letter X".  And for that, I built a table from position of the target letter, to the left rotation needed.  This can be hardcoded by hand rather simply because it's only 8 long:

The encryption does this (reading left to right):

    pos >+> rot >>> end  (mod 8)
     0       1       1
     1       2       3
     2       3       5
     3       4       7
     4       6       2
     5       7       4
     6       0       6
     7       1       0

And conveniently enough we see the mapping is a bijection (one-to-one and onto).  So if we sort the third column, we get the rotation table to decrypt (in the center column):

    pos <=< rot <-< end  (mod 8)
     7       1       0
     0       1       1
     4       6       2
     1       2       3
     5       7       4
     2       3       5
     6       0       6
     3       4       7

And that's what I did for my initial solution.  But I later replaced it with building the table, which is also pretty simple.  Because you do the same thing... calculate the rotation and the end result of going forwards and then set `Inverse[end] = rotation` in the table.

⇧ **4** ⇩ (75% upvoted) · 💬 **2** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1ramigj/2016_day_21_in_review_scrambled_letters_and_hash/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1ramigj>

---

**💬 Comments** (3 archived; Reddit counted 2) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Feb 22, 2026, 08:33 UTC

Looking back at my solution I didn't even check to see if that step was invertible; I should have known that of course Eric would have picked a function that was!

The encrypted text size is pretty small so it's nice and quick to brute force all possible permutations. If I had to guess then I think the people at the top of the leaderboard did likewise for speed.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ramigj/2016_day_21_in_review_scrambled_letters_and_hash/o6qps2b/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o6qps2b)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Feb 22, 2026, 09:30 UTC
>
> Yeah, when you look at it, the +1 for >= 4 isn't there to complicate the problem, it's to make the transformation 1-to-1.  Otherwise the map would be completely 2-to-1... so each line would potentially double the number of valid answers going backwards (there would probably be some collisions).  That wouldn't make for a very good password hash.
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ramigj/2016_day_21_in_review_scrambled_letters_and_hash/o6qvrly/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o6qvrly)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Feb 24, 2026, 20:07 UTC

I was  most worried about the reverse of the rotate  based on character position, so I tested for multiple possibilities:

    elsif (/rotate based on position of letter (\S+)/) {
      my $p = $part2;
      my $l = $1;
      my $p2;
      for (my $r = 0; $r < length($part2); $r++) {
        $part2 = rotate_left($p,$r);
        my $i = index($part2, $l);
        $i = ($i + 1 + ($i >= 4)) % length($part2);
        if ($i == $r) {
          printf("Rot = %d\n",$r);
          if (defined($p2)) {
            printf("Found another possibility!\n");
          }
          $p2 = $part2;
        }
      }
      $part2 = $p2;
    }

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ramigj/2016_day_21_in_review_scrambled_letters_and_hash/o775a98/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o775a98)</sub>
