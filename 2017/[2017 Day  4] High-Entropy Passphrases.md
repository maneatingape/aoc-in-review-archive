# \[2017 Day 4\] In Review (High-Entropy Passphrases)

`Other`

Today we're back to doing some string validation.  And it's not letter based, it's word based.

Part 1 basically is just making sure you know how to test for uniqueness/duplicates.  Typically, that means a hash/dictionary/set thing.  However, sometimes that's not an option.  The words are up to 7 characters long so there are 26<sup>7</sup> possibilities, and dc arrays (which can often substitute for this as the GNU version did decide to go with "sparse"... just awfully implemented) only allow indexes up to 2<sup>31</sup> - 1.  So for my dc solution, rather than build a hash table and handle collisions, I just double-nested loop compared.  And with the size of the input, it runs instantly anyway on old hardware in a language that shouldn't be doing this job (I didn't even do early breaks because conditionals and multilevel breaking would just be a headache of stack management).  There are only 512 lines and 4-10 words on each.

Part 2 just tests if you can work out the "trick" to comparing if things are anagrams.  Which is to sort the letters.  Not exactly an amazingly hard problem today, but it is only day 4.  It might seem like a step down from day 3... and sure enough, December 4, 2017 was a Monday.

⇧ **1** ⇩ (67% upvoted) · 💬 **3** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1rkeuhm/2017_day_4_in_review_highentropy_passphrases/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1rkeuhm>

---

**💬 Comments** (3 archived) · Sort by: **Top**

---

**[u/herocoding](https://www.reddit.com/user/herocoding/)** · Mar 4, 2026, 08:19 UTC

What do you mean with \`dc arrays\` and \`dc solution\`, what does \`dc\` stand for?

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rkeuhm/2017_day_4_in_review_highentropy_passphrases/o8k83yr/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o8k83yr)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Mar 4, 2026, 08:47 UTC
>
> The Unix command line desk calculator.  It's a stack based concatenative language... like Forth, but much, much simpler.  The spec is completely contained on its short man page.  It is terse, and my toy language of choice.  This is the solution (I had to turn the words into numbers to make it understand them at all... so I just replaced non-spaces with hex ASCII):
>
>     perl -pe's#(\S)#sprintf"%X",ord$1#eg' <input | dc -e'16i[0sv]sV?[zsn[z:az0<L]dsLx1svln[d1-[d3Rd3R;ar;a=Vr1-d0<J]dsJx+1-d1<I]dsIxs.lplv+sp?z0<M]dsMxlpp'
>
> It's not a great solution (it's clearly quickly written... there's probably a bunch of strokes to golf off it).
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rkeuhm/2017_day_4_in_review_highentropy_passphrases/o8kb0jy/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o8kb0jy)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 4, 2026, 14:04 UTC

My original C solution for this did not use a hash table, but instead used memmem() to detect for duplicates, where part 2 adds in a qsort of the characters first.  In short, determining if "abc" occurs more than once in the line is possible by checking whether " rest of line " (note the intentional leading and trailing space) as haystack has " abc " (also with leading and trailing space) as a needle.  Yeah, it's O(n\^2) (for each line with n words, I'm doing an O(n) memmem() per word) compared to the O(n) duplicate check via a hash table, but fine for the size of this puzzle.  And for my m4 solution, I found it was easier to do a radix sort of the words (26 consecutive calls to translit() to delete all but one letter leaves a resulting sorted set of letters that comprised the original word) rather than write up a bubble sort acting on one character at a time (the number of macro calls required to access one character at a time and then compare them was faster for a 2-letter word, broke even at 3 letters, but cost more in runtime and macros required for 4- and 5-letter words than the blind 26-macro radix sort).

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rkeuhm/2017_day_4_in_review_highentropy_passphrases/o8lgbcg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o8lgbcg)</sub>
