# \[2020 Day 4\] In Review (Passport Processing)

`Other`

Upon getting to the airport we discover long lines and that we have the wrong paperwork.  We decide to kill two birds with one stone and replace the slow automatic passport scanner with our own data validator (that conveniently ignores the lack of a county code... which our North Pole Credentials does not have).  And so we get the AoC version of "Papers, Please".

The first thing that stands out is that the input is a bit of mess.  Passports aren't all on one line and the fields are in any order.  How much of a problem this is depends on the language you use.  For a language like Perl, this is simple... `$/ = '';` to set the input into paragraph mode (where blank lines are the delimiter).  And then you can just break things up like:

    my %id = ('cid' => 1, map { split /:/ } split);

This showing one way to deal with the country ID... we just assign one to everyone.  Then the number of keys in a valid passport is always 8.  But, that, of course, also assumes that the data problems are only in the values and never in the keys.  My C and Smalltalk solutions don't have that problem... the C uses bitflags and the mask used for checking doesn't include the cid, and the Smalltalk has an array of the valid field symbols (again not including #cid), which it checks that the all conform.

As for the validating code.  For Perl, I went with the hash table of anonymous subs/dispatch table:

    my %validate = (
        'byr' => sub { $_ = shift; return ($_ >= 1920 && $_ <= 2002)            },
        'iyr' => sub { $_ = shift; return ($_ >= 2010 && $_ <= 2020)            },
        'eyr' => sub { $_ = shift; return ($_ >= 2020 && $_ <= 2030)            },

        'hcl' => sub { $_ = shift; return (m/^#[[:xdigit:]]{6}$/)               },
        'ecl' => sub { $_ = shift; return (m#^(amb|blu|brn|gry|grn|hzl|oth)$#)  },
        'pid' => sub { $_ = shift; return (m#^[[:digit:]]{9}$#)                 },

        'hgt' => sub { $_ = shift; return (m#^(1([5-8][0-9]|9[0-3])cm|(59|6[0-9]|7[0-6])in)$#) },

        'cid' => sub { return (1) },
    );

Just simple predicates we can call for each key in the field by name, sending the value.  In C, this is switch statement.

The input file for this problem is particularly fun, because there are Easter Eggs in it.  One is shown in the examples in the problem description: `ecl:zzz` (sleepy eyes).  To go along with: dne, gmt, utc, grt, lzr, and xry eyes.  Some passports have eye colour as hex colour codes... which when looked-up you'll find mostly regular colours with a few things like lavender, yellow, and pink (I did have a friend in University who was an albino with pink eyes... and also had vision so bad he was legally blind).

There's also lots of pretty obvious errors... wrong units on a height, colour/height data in the passport id field, and a surprising number of time travelers born in the future (which might just be the wrong years in the wrong places for some of them... others are just impossible no matter how you order those fields).

As for fellow travelers without country codes... my input has about 100 of them.  About 70 of which are valid for all other fields, so we really can't tell which one is "us".  And also that more than half the people I let through also had no country on their passport.

⇧ **7** ⇩ (100% upvoted) · 💬 **6** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1twi09w/2020_day_4_in_review_passport_processing/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1twi09w>

---

**💬 Comments** (6 archived) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 4, 2026, 09:16 UTC

These types of puzzles are a lot of work in C, obviously there are other languages way more suited to text processing. That said, I still did it for today, but for example not yet for day 7. My switch uses multichar constants which is a compiler extension but supported for a long time by gcc and clang:

    switch (*c << 8 | *(c + 1)) {  // *(i16*)c is technically UB, and reverses the case constants
        // Multichar constants are compiler extension (here: little-endian)
        case 'by': present |= 1U << BYR; correct |= byr(&c); break;
        case 'ec': present |= 1U << ECL; correct |= ecl(&c); break;
        // etc.
        default: for (c += 4; *c != '\n' && *c != ' '; c++); break;  // skip optional 'cid' key/val
    }

So if you absolutely have to avoid warnings when compiling, you should use `-Wno-multichar`. As noted, this relies on the arch being little-endian. I have never worked with big-endian machines.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1twi09w/2020_day_4_in_review_passport_processing/opof46j/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opof46j)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 4, 2026, 10:48 UTC

It appears that all input files are nice in the sense that there are never duplicated or unknown keys - the only problems are missing keys or bad data. All fields are three letters long, and data is never more than ten bytes, so I used a `translit(abc_(defghijklm),abc:defghijklm,$1)` to turn each whitespace-separated chunk into a validation call that produced 0 or 1 for 7 fields, and blank for cid_. Then part one checks length, and part 2 checks popcount, of the resulting string built up by each blank line separator. Another assumption made in my code: hgt either ends in cm, in, or blank, but never any other set of letters, and never has letters anywhere besides the end. All told, m4 gets both answers in under 40ms as a side effect of parsing.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1twi09w/2020_day_4_in_review_passport_processing/opoqpnd/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opoqpnd)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 4, 2026, 20:20 UTC

This one was of course very easy in Perl, even though my code was a lot more ugly than [u/musifter](https://www.reddit.com/user/musifter/) 😞

I started by splitting on '\\n\\n', then any whitespace to pick apart the fields, then part1 checked that I had all the required fields while part2 was ugly:

I used a 7-fold nested if, one for each of the required fields testing that it was correct/in range.

That one ran in about 2 ms so I switched to Rust where a match key {} was used to pick the required fields, setting two bitmasks: One for having the field and another for being valid/in range.

Each time I found a double newline I updated part1/part results, then reset the bitmasks.

I was hoping the speed would be competitive, but I'm using about 3x [u/maneatingape](https://www.reddit.com/user/maneatingape/)'s so I can do a bit more thinking before I check his reference code. 😄

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1twi09w/2020_day_4_in_review_passport_processing/ops1itu/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ops1itu)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 4, 2026, 21:16 UTC
>
> For reference, [/u/maneatingape](https://www.reddit.com/user/maneatingape/) 's times are listed at https://github.com/maneatingape/advent-of-code-rust#2020 and 2020 day 4 is 33 us.
>
> My C version runs in 16.7 us on an Apple M4 but it could be down to the measurement protocol: internal timer, without reading from disk, with all parsing. No internal timing loops in this one which is always another boost, though mostly for shorter ones in the single us range. There are no ultra clever algorithms, it's almost boiler plate validation code. https://github.com/ednl/adventofcode/blob/main/2020/04.c
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1twi09w/2020_day_4_in_review_passport_processing/opsdazo/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opsdazo)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 5, 2026, 07:58 UTC
> >
> > So twice as fast, or 6x my own? I have work to do! 😄
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1twi09w/2020_day_4_in_review_passport_processing/opv4fdv/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opv4fdv)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 5, 2026, 09:03 UTC
> > >
> > > My M4 CPU (regular, not pro) is about twice as fast as my M1, so I imagine the Ape's M2 Max is in between, meaning I get about a 1.5x speedup for free compared to his times.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1twi09w/2020_day_4_in_review_passport_processing/opvbsir/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opvbsir)</sub>
