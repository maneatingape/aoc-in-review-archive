# \[2022 Day 7\] In Review (No Space Left On Device)

`Other`

The next step in fixing the communication device we've been given is finding enough space to do an update (complete with an INTERCAL Easter Egg).  And to do that we get a log of browsing around the system with `ls` and `cd`... the filesystem apparently lacks better tools for doing this job, so we make do.

The input is a log, and it's a nicely ordered walk.  It starts with a `cd /` to establish that it begins at the root, no other cd has a `/` in it... so there's no down-two, up-two, up-and-over stuff to worry about.  And the `ls` is only done once in each directory.  So support for that stuff and sanity checks
are optional.

I did this with a recursive decent parser in Perl to start... it really fits because we're doing a tree walk, with a very standard collection of the results going back up... recurse down and return the size back up, collecting the sum of them for the current directory.  Here we also want to keep those intermediate values, so we can just add them to a hash table on the current working directory string.  Then at the end we can just extract what we need with:

    say "Part 1: ", sum grep { $_ <= 100_000 } values %dirs;

    my $needed = NEED - (DISK_SIZE - $dirs{'/'});
    say "Part 2: ", min grep { $_ >= $needed } values %dirs;

I also did another version which was iterative, because the recursion only has the parameter of the current working directory.  Which is basically a stack... you append (push) directories on the end when you cd down, and remove (pop) the last directory when you `cd ..`.  

And for Smalltalk I did a nice class to represent the system and make queries.  That's in line with the fact that this is a "work" problem.  It's a real task... I wouldn't do this specific job this way, but there have been times were I've written scripts to follow logs like this and extract information.

I suppose the cutest thing in my solutions is with the Perl, where I did this:

    $/ = '$ ';          # break input on cmd prompts

    # read input, throwing out the cmd prompts
    my @Input = map { [grep { $_ ne '$ ' } split /\n/] } <>;

... to read in the input.  Basically chopping it up with the command prompts as the delimiter.  So that I get an array of arrays where the first element is the command, and the rest is the response.  It does require a bit of mess to chop out the `$ ` delimiters, but it does the job and it means that the code that does the work doesn't need that mess.  Up here is the perfect place for such ugliness.

⇧ **7** ⇩ (90% upvoted) · 💬 **5** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1vhrc3c/2022_day_7_in_review_no_space_left_on_device/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1vhrc3c>

---

**💬 Comments** (5 archived) · Sort by: **Top**

---

**[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Aug 7, 2026, 07:22 UTC

This is fun one as we can ignore most of the input!

The commands are structured so that:
* We never return to a previously visited directory.
* Directory traversal is only up or down in steps of one.

This means that:
* `$ ls` and `dir foo` lines contain no useful information and can be ignored.
* Only the size in `12345 foo.bar` file listings is useful.
* `cd foo` commands imply a "down" direction, but the name is not needed and can be ignored.
* `cd ..` commands imply that we are finished with the current directory.

We only need 2 bits of state, a stack of in-progress directories sizes and a list of completed directory sizes.

For example, the sample input:

    $ cd /
    $ ls
    dir a
    14848514 b.txt
    8504156 c.dat
    dir d
    $ cd a
    $ ls
    dir e
    29116 f
    2557 g
    62596 h.lst
    $ cd e
    $ ls
    584 i
    $ cd ..
    $ cd ..
    $ cd d
    $ ls
    4060174 j
    8033020 d.log
    5626152 d.ext
    7214296 k

is equivalent to:

`down 14848514 8504156 down 29116 2557 62596 down 584 up up down 4060174 8033020 5626152 7214296 [implicit up up]`

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vhrc3c/2022_day_7_in_review_no_space_left_on_device/p27ye3f/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p27ye3f)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Aug 7, 2026, 10:17 UTC
>
> A stack is simpler than recursion what I used before; no need to pass around the file position or keep it as a global. I implemented it with fixed stack size and low level pop/push functions without stack pointer checks because the input is nice (but I also added a pop function that does check, to empty the stacks) which means it runs in 2.35 µs on an M4, 6.42 on a Pi5, Faster than your 10 µs on an M2, but the difference is all in abusing the niceness of the input and writing custom filter/sum methods, so of course your program is shorter and easier to read. https://github.com/ednl/adventofcode/blob/main/2022/07.c
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vhrc3c/2022_day_7_in_review_no_space_left_on_device/p28k453/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p28k453)</sub>
>
> > **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Aug 7, 2026, 12:08 UTC
> >
> > Nice result! In particular I'm impressed at the Pi 5's performance.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vhrc3c/2022_day_7_in_review_no_space_left_on_device/p2912tq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p2912tq)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 7, 2026, 10:35 UTC

My golfed m4 solution fits in a punch card, at 319 bytes:

    translit(_(,,include(I)),~ define(u,p$0shdef($@))u(_,`ifelse($4,
    ls,`_($1,$2,',$5,..,`o($2)',$3,$,`_($1,$2_(+$1,,',$3,dir,`_($1,
    $2,',$1,`O',$3,$1,O,`_(`O',$2,eval($3+(O-$3)*(O<$3&O>$2))popdef(
    `O'))',$1,,`A _(`O',O-40000000,O)',$3,,`o($2))',`_($1,$2+$3,')')
    ,(,)u(A)u(o,`u(`A',eval(A+($1)*($1<100000)))u(`O',$1)$1,'))

Once again, I'm glad none of the inputs use vowels outside of "dir", although making this run the example as well as the input meant I had to avoid lowercase a and e.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vhrc3c/2022_day_7_in_review_no_space_left_on_device/p28mmia/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p28mmia)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Aug 7, 2026, 22:36 UTC

This one was really easy to solve in Perl, even without recursion:

I just created a hash of directories, with sizes accumulated up.

I have written both recursive and iterative directory scanners in most of the languages I have used, at least asm, Basic, Pascal, Modula II, Perl, C(++) and Rust. :-)

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vhrc3c/2022_day_7_in_review_no_space_left_on_device/p2cukrp/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p2cukrp)</sub>
