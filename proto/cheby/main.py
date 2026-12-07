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


def load_trees(filename):
    """Parse, lay out and name FILENAME.  Return the tree and an expanded
    copy of it.  The input is always fully processed so that the same errors
    and warnings are reported whatever the command, and before any output
    is written."""
    t = cheby.parser.parse_yaml(filename)
    layout.layout_cheby(t)
    # Generate names (for C code, ports...)
    gen_name.gen_name_memmap(t)
    e = copy.deepcopy(t)
    expand_tree(e)
    return t, e


def run_commands(filename, jobs):
    """Run each (COMMAND, ARGS) of JOBS on FILENAME, which is loaded once.
    Errors in the input are reported and exit with status 2."""
    try:
        named, expanded = load_trees(filename)
        for cmd, args in jobs:
            root = expanded if cmd.should_expand(args) else named
            if len(jobs) > 1:
                # Commands may modify the tree, keep them independent.
                root = copy.deepcopy(root)
            cmd.run(args, root)
    except cheby.parser.ParseException as e:
        sys.stderr.write("{}:{}\n".format(filename, e))
        sys.exit(2)
    except layout.LayoutException as e:
        sys.stderr.write(str(e) + '\n')
        sys.exit(2)


def is_legacy_command_line(argv):
    """True if ARGV uses the deprecated (cheby 1.x) syntax: it starts with
    an option instead of a command."""
    return (len(argv) > 0 and argv[0].startswith('-')
            and argv[0] not in ('-h', '--help', '--version'))


def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]
    commands = discover_commands()
    aparser = build_parser(commands)
    if is_legacy_command_line(argv):
        import cheby.legacy
        jobs, word_endian, filename = cheby.legacy.translate(argv, aparser)
    else:
        args = aparser.parse_args(argv)
        args.cmd.check_arguments(args.cmd_parser, args)
        jobs = [(args.cmd, args)]
        word_endian = getattr(args, 'word_endian', 'default')
        filename = getattr(args, 'input', None)

    if filename is None:
        # Only commands that do not read an input file.
        for cmd, args in jobs:
            cmd.run(args, None)
        return
    layout.word_endianness = word_endian
    run_commands(filename, jobs)


if __name__ == '__main__':
    main()
