# Five by Five

Given a word list, count the unordered groups of five distinct five-letter words that share no letters. Each group uses 25 of the 26 letters in the English alphabet. Any letter can be left out.

For example, `brews flock japyx vingt zhmud` uses every letter except `q`. All five entries appear in both word lists.

Rearranging the words in a valid group gives the same solution. Replacing a word with an anagram from the input gives a separate solution.

Inspired by [Matt Parker’s five five-letter words puzzle](https://www.youtube.com/watch?v=_-AfhLQfb6w).

## Solver interface

Every solver takes one argument, the path to a UTF-8 text file with one word per line. It trims surrounding whitespace, ignores blank lines, and converts ASCII uppercase letters to lowercase. Each remaining line must contain exactly five letters from `a` to `z`. Duplicate spellings are merged and words with repeated letters are excluded.

The solver prints exactly one nonnegative integer to standard output, including `0` when there are no solutions. Every algorithm must return the same count for the same file.

## Word lists

| File | Unique words | Words with five distinct letters |
| --- | ---: | ---: |
| [`data/small.txt`](data/small.txt) | 100 | 70 |
| [`data/large.txt`](data/large.txt) | 15,921 | 10,176 |

Every word in the small list also appears in the large list. Both files include words with repeated letters, which solvers skip.

## Benchmarking

From the repository root, put the runner flags first, followed by the solver command and its input file.

```sh
python3 run.py -r 3 -t 60 python3 solvers/brute_force.py data/small.txt
```

- `-r` / `--repeat` sets the number of attempts. The default is one.
- `-t` / `--timeout` sets the limit in seconds per attempt. By default there is no limit.

Each attempt starts a fresh process. Timing includes startup, input loading, and search. The runner prints each completed time, then the solution count and mean time. It skips timed-out attempts when calculating the mean and stops on a solver error, invalid output, or a count that differs between repeats.

To try the runner with a sample count:

```sh
python3 run.py -r 3 -t 2 python3 -c 'print(1)'
```