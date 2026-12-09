# Cheby Command-Line Tool

The `cheby` tool can generate various files from an input file.  The first
argument is the command, which selects what is generated.  It is followed by
the options of that command.  The input file must be specified with the `-i`
flag:

```shell
cheby COMMAND [OPTIONS] -i INPUT.cheby
```

The output file is specified with the `-o` flag.  If it is not present, the
result is sent to the standard output.

```shell
cheby gen-hdl -o output.vhdl -i input.cheby
cheby gen-hdl -i input.cheby
```

`cheby --help` lists the available commands, and `cheby COMMAND --help`
lists the options of a command.  The `--word-endian` option, accepted by
every command that reads an input file, overrides the word endianness of the
memory map.

Whatever the command, the input file is always fully checked (including the
`x-hdl` extensions and the expansion of repeats) before any output is
written.

`cheby example` prints a simple cheby file that can be used as a starting
point.

## Generated file header

The `gen-hdl`, `gen-consts`, `gen-wbgen-hdl` and `gen-gena-*` commands start
the generated file with a comment header.  Its content is selected with the
`--header` option:

| Option                       | Content of the header                                          |
| ---------------------------- | -------------------------------------------------------------- |
| `--header=full` (default)    | cheby command-line arguments, cheby version, user and date     |
| `--header=commit`            | cheby command-line arguments and cheby version                 |
| `--header=args`              | cheby command-line arguments only                              |
| `--header=none`              | no header                                                      |

`--no-header` is a shorthand for `--header=none`.  The `commit` and `args`
values make the output reproducible, which is useful when generated files are
committed to a version control system.

The text given by the `header` attribute of the memory map (see
[Header](file-format.md#header)) is always included, even with
`--header=none`.

!!! note
    Before version 2.0, actions were given as flags (for example
    `cheby --gen-hdl=output.vhdl -i input.cheby`) and several actions could be
    combined in one invocation.  Each action is now a separate command: run
    `cheby` once per output file.  The old options are still accepted when no
    command is given, but they are deprecated: `cheby` prints a warning with the
    equivalent commands.
