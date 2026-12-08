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

!!! note
    Before version 2.0, actions were given as flags (for example
    `cheby --gen-hdl=output.vhdl -i input.cheby`) and several actions could be
    combined in one invocation.  Each action is now a separate command: run
    `cheby` once per output file.  The old options are still accepted when no
    command is given, but they are deprecated: `cheby` prints a warning with the
    equivalent commands.
