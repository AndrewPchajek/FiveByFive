# Five by Five

Given a word list, count the unordered groups of five distinct five-letter words that share no letters. Each group uses 25 of the 26 letters in the English alphabet. Any letter can be left out.

For example, `brews flock japyx vingt zhmud` uses every letter except `q`. All five entries appear in every word list.

Rearranging the words in a valid group gives the same solution. Replacing a word with an anagram from the input gives a separate solution.

Inspired by [Matt Parker’s five five-letter words puzzle](https://www.youtube.com/watch?v=_-AfhLQfb6w).

## Solver Rules

| Step | Rule |
| --- | --- |
| **Input** | Take exactly one argument: the path to a UTF-8 file with one word per line. |
| **Prepare** | Trim whitespace from both ends of each line. Skip lines that are now empty. Make words lowercase. Each word must contain exactly five letters from a to z, with no internal spaces. |
| **Filter** | Merge identical spellings after trimming and lowercasing. |
| **Count** | Count groups of five words with no shared letters. Word order does not matter. Each distinct anagram spelling in the file counts separately as a replacement. |
| **Output** | Print a single nonnegative integer to stdout. Print `0` if there are no valid groups. |

## Word Lists

| File | Unique Words | Words With Five Distinct Letters | Solutions |
| --- | ---: | ---: | ---: |
| [`data/tiny.txt`](data/tiny.txt) | 10 | 8 | 1 |
| [`data/small.txt`](data/small.txt) | 100 | 70 | 1 |
| [`data/medium.txt`](data/medium.txt) | 1,000 | 684 | 98 |
| [`data/large.txt`](data/large.txt) | 15,921 | 10,176 | 831 |


## Benchmarking

From the repository root, put the runner flags first, followed by the solver command and its input file.

```sh
python3 run.py -r 3 -t 60 python3 solvers/01_brute_force.py data/small.txt
```

- `-r` / `--repeat` sets the number of attempts. The default is one.
- `-t` / `--timeout` sets the limit in seconds per attempt. By default there is no limit.

Each attempt starts a fresh process. Timing includes startup, input loading, and search. The runner prints each completed time, then the solution count and mean time. It skips timed-out attempts when calculating the mean and stops on a solver error, invalid output, or a count that differs between repeats.

To try the runner with a sample count:

```sh
python3 run.py -r 3 -t 2 python3 -c 'print(1)'
```
