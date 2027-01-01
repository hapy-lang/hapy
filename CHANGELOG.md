# Change Log
All notable changes to this project will be documented in this file. Hopefully

The format is based on [Keep a Changelog](http://keepachangelog.com/)
and this project adheres to [Semantic Versioning](http://semver.org/).

## [0.2.0] - 2021-10-24

### Added
- Package `VERSION.txt` now included in a central place
- Well, this CHANGELOG is new :)

### Changed
- `hapy exec` command is now `hapy do`
- The default REPL command is now `hapy repl`. Meaning, that running `hapy` alone activates the REPL
- Added option to print Hapy version from CLI `hapy --version | -v`

### Fixed
- Smelling error caused by clashing names when running the previous `hapy eval`
- Removed dict and list from list of keywords

## [0.5.2] - 2023-05-20

### Changed
- updated Project description, prepare for publishing on main PyPi

## [0.5.3] - 2023-05-25

### Changed
- chnaged name to lowercase 'hapy'

## [0.6.0] - 2027-01-01

### Added
- Negative values (`-5`, `x = -y`) and `ba`/`not` before a value (`ba Karya`). Between two values, `ba` still means `!=`
- `//` (floor division) and `**` (power) now work. They used to crash
- Lists and dicts can be indexed, also when assigning and in chains: `grid[0][1] = 5`
- A bare `return`
- More example programs

### Changed
- `{1, 2, 3}` and invalid class properties now give a clear syntax error
- A string now ends at the same kind of quote it started with, so `"it's"` works
- `hapy <filename>` looks for imported modules next to the file it runs
- The package no longer installs its tests

### Fixed
- The `hapy` command crashed on newer versions of Python (`No module named 'pkg_resources'`)
- Hapy couldn't be built from its source package
- `while` loops crashed, and functions run through `hapy.exector.run` couldn't call themselves
- `.hapy` files are always read as UTF-8, so Hausa letters such as ƙ and ɗ aren't garbled on Windows
- Names of imported modules and saved files could lose letters, e.g. `py_pygame` or `cocoa.hapy`
- The REPL miscounted `{` and `}` inside strings
