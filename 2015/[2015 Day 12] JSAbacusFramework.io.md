# \[2015 Day #12\] In Review (JSAbacusFramework.io)

`Other`

I've heard of all sorts of Elves, but never Accounting-Elves.  I wonder what base stats and abilities they get?  Do they get a special glamour?  Roll a save versus insolvency?

Here we're getting input in JSON format.

Me:
"Find, install, learn a JSON package" (Blech!)
"Stacks and recursive descent parsing" (Yeah!)

There are some things I don't balk at.  Stacks and parsers feel natural and fun (it's a return of day 1, where we get to work with it!).  Finding and learning a package has more inertia.

Still, for part 1, if you recall, I have a template line for "just grab all the numbers".  And there's hardly a reason to go to script for it here:

    perl -ne'print join("+", m#-?\d+#g), "\n"' <input | bc

Done... it's the classic, "let's see the next part before we commit".

(Yes, sometimes I do use `bc` (the usurper of the package).  Here it was because there are negative numbers... unary prefix negation in `dc` is done with `_` so I'd need to translate as well.)

(And, yes, I do recall that the regex masters came out and did part 2 on commandline as well.)

I used regex to turn things into a stream of tokens (six types: numbers, brackets, braces, "red"), getting rid of the rest as junk.  Then it's just a simple recursive structure parse with two types of container.  For handling "red", when I encounter it in an object, I just gobble everything until the nesting ends and return 0.  Otherwise I just continue with the running sum for that object (including the returns of its children)... pretty standard recursion stuff.

It's a good approach for me, but others might want to use an existing JSON parser.  Puzzle-wise doing things with a format like this provides a way for giving an input that is a tree, but doesn't require the solver to write code to build it.  Later on we get similar with puzzles like Snailfish numbers where the input is nested lists in brackets... a lot of modern languages can simply evaluate that to load the data structure into arrays of arrays.  Maybe with some mangling to meet a language's exact syntax.

So, we've got another early one using specific stuff (like the MD5).  Personally, I didn't mind completely ignoring that and doing my own thing.  If I had a JSON package put things into a tree for me, I'd be recursively walking it and doing pretty much the same stuff.  Parsing probably upped my enjoyment of this puzzle a bit.

⇧ **0** ⇩ (40% upvoted) · 💬 **1** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1qam6yy/2015_day_12_in_review_jsabacusframeworkio/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1qam6yy>

---

**💬 Comments** (1 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 12, 2026, 13:14 UTC

>a stream of tokens (six types: numbers, brackets, braces, "red"), getting rid of the rest as junk

In fact, my m4 solution had only four token types: numbers, braces, and the six-byte sequence `:"red"` (since in objects, "red" only occurs on the right side of "key":"value" with no extra spacing; and in arrays there are no `:`).

>(And, yes, I do recall that the regex masters came out and did part 2 on commandline as well.)

Well, I'm not a regex master, but my bash solution for part 2 in 2017 did use a jq one-liner to pre-process my input file into something that then reuses the part 1 shell one-liner:

        exec < <(jq 'delpaths([path(..|select(type=="object" and .[] == "red"))])')

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qam6yy/2015_day_12_in_review_jsabacusframeworkio/nz5nae9/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nz5nae9)</sub>
