# Data Structures and Algorithms: Six Patterns

A one-day course for the KGPractica desktop app. Learners meet six common patterns, watch each one solved step by step, and solve easy problems with them. The aim is **recognition, not speed**: brute force first, then the better way, then its Big-O.

| Session | Module | Core content | Practice problems | Going further (if time allows) |
|---|---|---|---|---|
| 1 · 9:00–10:00 | Big-O, arrays and hashing | Big-O from loops: O(1), O(n), O(n²); a dict or set instead of a nested loop | Contains Duplicate, Two Sum | Valid Anagram |
| 2 · 10:00–11:00 | Two pointers and sliding window | Two pointers from both ends; a fixed-size sliding window | Valid Palindrome, Max Sum Subarray of Size K | Pair with Target Sum |
| 3 · 11:10–12:10 | Stack and queue | LIFO and FIFO; a list as a stack, `collections.deque` as a queue | Valid Parentheses, Queue using Stacks | Min Stack |
| 4 · 1:00–2:00 | Binary search | Halving the search space; iterative binary search; why O(log n) | Binary Search, First Bad Version | Search Insert Position |
| 5 · 2:00–3:00 | Recursion, trees and grid search | Base case and call stack; Fibonacci traced; root, child, leaf, depth; tree depth recursively; flood fill as recursive DFS and as BFS with a queue | Maximum Depth of Binary Tree, Flood Fill | Power of Two (recursive), Number of Islands |
| 6 · 3:20–4:20 | Lab: revision and practice round | The six patterns and their clue words (25 min); practice round of 3 problems in pairs (35 min); 4:20 quiz | Valid Anagram, Search Insert Position, Two Sum | Intro to DP: Climbing Stairs with memoisation |

All problems are LeetCode Easy. BFS and DFS appear only on a grid; weighted graphs and dynamic programming are left for later courses.

## How a module works

Each module is a row of **levels**. A level is a short Learn card, sometimes a story, then one task: a question, predict-the-output, fill-in, ordering, debugging, or coding with automatic tests. The flow in every module is the same: idea → watch it → small check → brute force → better way → its Big-O → the problem → **Going further**.

The checkpoint opens when every level is done, and the full lesson stays readable as reference. All Python runs inside the app; learners do not need to install Python.

**Speed tests.** The coding problems have a separate test on a large input (50,000 to 1,000,000 items). A correct brute-force answer passes the other tests and fails only this one, which shows why the pattern matters. For binary search, the test counts how many list items the code reads rather than timing it.

**Outcome.** Read an easy problem, name the pattern that fits from its clue words, solve it in Python first by brute force and then the better way, and state the Big-O of both. The course lists 9 skills ("I can …"); a skill counts as **Can do** when the checkpoint of every module that teaches it is passed.

**Placement test.** Learners who already know some of this can take an optional 14-question test. It opens the modules they already know, but they still need to pass those modules' checkpoints. The lab has no placement questions: everyone does it.

**Cheat sheet.** [`resources/cheat-sheet.md`](resources/cheat-sheet.md) is the one-page take-home sheet: each pattern, its clue words and a code template. The same content closes the lab's lesson.

Requires KGPractica 0.3.1 or newer. Learners' forks are named `<register number>_dsa01`.

## For learners

Install KGPractica, paste this course's address on the welcome screen, and choose the latest release.

## For trainers

- The lab's checkpoint is the 4:20 quiz: ten questions, 15 minutes. The learner's accommodation setting extends the limit.
- Releases are Git tags (`v1.0.0`, …). Publish a new tag to offer learners an update; learners keep their progress.
- Answer keys and test cases are part of this public repository, because the app checks answers offline. A determined learner can read them. Assessments here are for practice and self-checking, not for high-stakes grading.
- Learner submissions arrive in each learner's fork under `submissions/`. This repository must never contain a `submissions/` folder.
