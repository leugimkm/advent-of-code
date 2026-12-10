# Advent of Code Solutions

Solutions for [Advent of Code](https://adventofcode.com), an annual programming
event featuring daily challenges throughout December.
The challenges cover a variety of topics, including algorithms, data structures,
mathematics, problem-solving, and programming concepts.

## Getting Started

This workspace is managed using [AoKI](https://github.com/leugimkm/aoki),
a command-line toolkit for automating Advent of Code workflows (distributed
through [PyPI](https://pypi.org/project/aoki/)).

If you haven't initialized your workspace yet, run:

```bash
aoki init
```

Configure your Advent of Code session cookie in `.env`:

```bash
AOC_COOKIE="your-session-cookie"
```

## Usage

Run these commands from the workspace root:

|   Command | Description                                               |
| --------: | :-------------------------------------------------------- |
| `aoki -n` | Create puzzle files, download input, and open puzzle page |
| `aoki -t` | Run solution with sample data                             |
| `aoki -r` | Run solution with downloaded puzzle input                 |
| `aoki -a` | Run all available solutions for the selected year         |
| `aoki -d` | Download puzzle input                                     |
| `aoki -u` | Update or regenerate puzzle README file                   |
| `aoki -s` | Verify solutions against expected answers                 |

You can target a specific puzzle by providing its year and day:

```bash
aoki 2022 1
```

Run `aoki --help` for the complete command reference.

## Workspace Structure

```text
.
├── .aoki/
│   └── settings.toml
├── .env
├── README.md
├── data/
│   ├── <YYYY>/
│   │   ├── inputs/
│   │   ├── readmes/
│   │   └── samples/
│   └── tests/
└── solutions/
    └── <YYYY>/
        ├── day_<DD>.py
        └── README.md
```

## Privacy

> [!IMPORTANT]
> `data/` stores personal inputs, puzzle descriptions, sample inputs, and
> expected answers. Keep `data/` in a private repository, a private Git submodule,
> or exclude it from version control entirely
> (see the Advent of Code [FAQ](https://adventofcode.com/2026/about#faq_copying)).
>
> Keep `.env` private and never commit your `AOC_COOKIE`.

<!-- AOC:TOC:START -->

## Table of Contents

Explore the solutions organized by year:

- [AOC-2015](solutions/2015/README.md)
- [AOC-2016](solutions/2016/README.md)
- [AOC-2017](solutions/2017/README.md)
- [AOC-2018](solutions/2018/README.md)
- [AOC-2019](solutions/2019/README.md)
- [AOC-2020](solutions/2020/README.md)
- [AOC-2021](solutions/2021/README.md)
- [AOC-2022](solutions/2022/README.md)
- [AOC-2023](solutions/2023/README.md)
- [AOC-2024](solutions/2024/README.md)
- [AOC-2025](solutions/2025/README.md)
- [AOC-2026](solutions/2026/README.md)

<!-- AOC:TOC:END -->
