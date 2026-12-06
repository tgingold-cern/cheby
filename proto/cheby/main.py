#!/usr/bin/env python
"""cheby command line driver.

The command line is 'cheby COMMAND [OPTIONS]'.  Commands are provided by
plug-ins, see cheby.plugin.
"""
import sys
import copy
import argparse
import cheby
import cheby.parser
import cheby.layout as layout
import cheby.expand_hdl as expand_hdl
import cheby.gen_name as gen_name
from cheby.plugin import discover_commands


def build_parser(commands):
    aparser = argparse.ArgumentParser(
        prog='cheby', description='cheby utility',
        epilog="Use 'cheby COMMAND --help' for the options of a command.")
    aparser.add_argument('--version', action='version',
                         version='%(prog)s ' + cheby.__version__)
    subparsers = aparser.add_subparsers(dest='command', metavar='COMMAND')
    # 'required' keyword of add_subparsers needs python 3.7
    subparsers.required = True

    for cmd in sorted(commands, key=lambda c: c.name):
        p = subparsers.add_parser(cmd.name, help=cmd.help,
                                  description=cmd.help)
        if cmd.needs_input:
            p.add_argument('--input', '-i', required=True,
                           help='input file')
            p.add_argument('--word-endian',
                           choices=['default', 'big', 'little'],
                           default='default',
                           help='override the word-endianness in memory maps')
        if cmd.has_output:
            p.add_argument('--output', '-o', default='-',
                           help='output file (default: standard output)')
        cmd.add_arguments(p)
        p.set_defaults(cmd=cmd, cmd_parser=p)
    return aparser


def expand_tree(t):
    """Expand named tree T: decode x-hdl and unroll repeats."""
    expand_hdl.expand_hdl(t)
    # Regenerate names and sorted children after unrolling.
    gen_name.gen_name_memmap(t)
    layout.sort_tree(t)


def load_tree(filename, expand):
    """Parse, lay out and name FILENAME.  Expand it if EXPAND is true."""
    t = cheby.parser.parse_yaml(filename)
    layout.layout_cheby(t)
    # Generate names (for C code, ports...)
    gen_name.gen_name_memmap(t)
    if expand:
        expand_tree(t)
    else:
        # Always fully process the input (on a copy) so that the same errors
        # and warnings are reported whatever the command, and before any
        # output is written.
        expand_tree(copy.deepcopy(t))
    return t


def main(argv=None):
    aparser = build_parser(discover_commands())
    args = aparser.parse_args(argv)
    cmd = args.cmd
    cmd.check_arguments(args.cmd_parser, args)

    if not cmd.needs_input:
        cmd.run(args, None)
        return

    layout.word_endianness = args.word_endian
    try:
        t = load_tree(args.input, cmd.should_expand(args))
        cmd.run(args, t)
    except cheby.parser.ParseException as e:
        sys.stderr.write("{}:{}\n".format(args.input, e))
        sys.exit(2)
    except layout.LayoutException as e:
        sys.stderr.write(str(e) + '\n')
        sys.exit(2)


if __name__ == '__main__':
    main()
