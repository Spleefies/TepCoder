# TepCoder

Test your code with random testcases.

## Installation

`pip install tepcoder`

## Commands

### `tepcoder gen problem <problem_name>`
Aliases: `gen p`, `gen q`

Generates a folder for a problem.

### `tepcoder gen contest <contest_name> <problem_count>`
Aliases: `gen c`, `gen t`\
Flags: `-a` names problems alphabetically, but fails if there are more than 26 problems

Generates a folder for a contest.

### `tepcoder test <problem_name> <test_count>`
To be run in the contest folder, if problem is part of a contest.

Tests `solution.cpp` against `correct.cpp` with `test_count` randomly generated testcases.

## Usage

After generating a problem, write the solution to be tested in `solution.cpp` and a known correct (e.g. brute force) solution in `correct.cpp`. 

Write a program that prints a random testcase in `generator.py`.