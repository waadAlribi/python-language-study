# Python Language Study

A study of how **Python 3.13** is organized, written, checked and how it handles failures, with runnable examples for every concept.

Course project for **Computer Programming (Programming Languages)**, Umm Al-Qura University, December 2026.

## What is covered
| Section | Topic | File |
|---|---|---|
| 1 | Paradigms, hybrid implementation (bytecode), modules and entry point | `section1_structure.py` |
| 2 | Tokens and keywords, precedence and associativity, dangling else | `section2_syntax.py` |
| 2.5 | A deliberate syntax error and its diagnostic | `syn_err.py` |
| 3 | Program trace, scope, parameter passing, evaluation order, assertions | `section3_semantics.py` |
| 3.3 | Static vs dynamic semantic errors | `sem_static.py`, `sem_dyn.py` |
| 4 | Enum and subrange alternatives, mutability, conversion, references and aliasing | `section4_types.py` |
| 5 | Raising and catching, handled failures, `finally`, custom exceptions, propagation | `section5_errors.py` |

## Key findings
- Python uses a **hybrid implementation**: source is compiled to bytecode, then interpreted.
- Types are bound **dynamically**, so most type checks happen at run time, but every type error we triggered was detected (**strongly typed**).
- Blocks are defined by **indentation**, which also removes the dangling-else ambiguity.
- Exceptions propagate to the caller until handled; `with` and `finally` guarantee cleanup.

## Run
```
python3 section1_structure.py
```
`syn_err.py`, `sem_static.py` and `sem_dyn.py` fail on purpose to show each kind of error. The last `assert` in `section3_semantics.py` also fails on purpose.

## Team
A four-student team project. My part: language background and research (Sections 1 and 7), and testing.

The team's application, a command-line **Student Grade Manager** with 8 passing test cases, will be added to this repository.
