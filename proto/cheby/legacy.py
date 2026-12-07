"""Deprecated (cheby 1.x) command line.

Before the sub-command interface, generators were selected with options such
as '--gen-hdl=FILE', and several of them could be given at once:

    cheby --hdl=sv --gen-hdl=out.sv --gen-c=out.h -i in.cheby

This module translates such a command line into the equivalent commands
(here 'cheby gen-hdl --hdl sv -o out.sv -i in.cheby' and
'cheby gen-c -o out.h -i in.cheby'), and prints a deprecation warning.
"""
import sys
import argparse

from shlex import quote


def build_legacy_parser():
    """The argument parser of cheby 1.x."""
    p = argparse.ArgumentParser(
        prog='cheby', usage='cheby [DEPRECATED-OPTIONS] -i INPUT',
        epilog="This command line syntax is deprecated, see 'cheby --help'.")
    p.add_argument('--example', action='store_true')
    p.add_argument('--input', '-i')
    p.add_argument('--word-endian', choices=['default', 'big', 'little'],
                   default='default')
    # Generators; the value is the output file ('-' for stdout).
    for opt in ['--print-pretty', '--print-simple', '--print-simple-expanded',
                '--print-pretty-expanded', '--print-memmap',
                '--print-memmap-verbose', '--gen-c', '--gen-c-check-layout',
                '--gen-hdl', '--gen-consts', '--gen-edge', '--gen-edge3',
                '--gen-silecs', '--gen-devicetree', '--gen-install-script',
                '--gen-custom', '--gen-gena-memmap', '--gen-gena-regctrl',
                '--gen-gena-dsp-map', '--gen-gena-dsp-h', '--gen-gena-dsp-c',
                '--gen-wbgen-hdl', '--gen-doc']:
        p.add_argument(opt, nargs='?', const='-')
    p.add_argument('--gen-gena-dsp', action='store_true')
    p.add_argument('--doc-copy-template')
    # Generator options.
    p.add_argument('--c-style', choices=['neutral', 'arm'], default='neutral')
    p.add_argument('--gen-c-bit-struct', action='store_true')
    p.add_argument('--hdl', choices=['vhdl', 'verilog', 'sv'], default='vhdl')
    p.add_argument('--hdl-preload', action='store_true')
    p.add_argument('--consts-style', default='verilog',
                   choices=['h', 'matlab', 'matlab-struct', 'python', 'sv',
                            'tcl', 'verilog', 'vhdl', 'vhdl-ohwr',
                            'vhdl-orig'])
    p.add_argument('--consts-integer-width', type=int, choices=[32, 64],
                   default=32)
    p.add_argument('--custom', nargs='?', default='gen_custom.py',
                   const='gen_custom.py')
    p.add_argument('--gena-common-visual', action='store_true')
    p.add_argument('--no-header', action='store_const', const='none',
                   dest='header')
    p.add_argument('--header', choices=['none', 'args', 'commit', 'full'])
    p.add_argument('--doc', choices=['html', 'md', 'asciidoc', 'rest', 'latex'],
                   default='html')
    p.add_argument('--doc-hide-comments', action='store_true')
    p.add_argument('--doc-no-reg-drawing', action='store_true')
    p.add_argument('--doc-include-js-dep', action='store_true')
    p.add_argument('--rest-headers', default='#=-')
    p.add_argument('--ff-reset', choices=['sync', 'async'], default='sync')
    p.add_argument('--address-space')
    p.add_argument('--out-prefix', default='')
    p.add_argument('--wb-lib-name')
    p.add_argument('--axil-lib-name')
    return p


# Generators, in the order cheby 1.x ran them: (option dest, command,
# extra arguments of the command).
GENERATORS = [
    ('print_pretty', 'print-pretty', []),
    ('print_memmap', 'print-memmap', []),
    ('print_simple', 'print-simple', []),
    ('gen_gena_memmap', 'gen-gena-memmap', []),
    ('gen_custom', 'gen-custom', []),
    ('gen_devicetree', 'gen-devicetree', []),
    ('gen_install_script', 'gen-install-script', []),
    ('gen_edge', 'gen-edge', []),
    ('gen_edge3', 'gen-edge', []),
    ('print_memmap_verbose', 'print-memmap', ['--verbose']),
    ('gen_c', 'gen-c', []),
    ('gen_c_check_layout', 'gen-c-check-layout', []),
    ('gen_silecs', 'gen-silecs', []),
    ('print_simple_expanded', 'print-simple', ['--expanded']),
    ('print_pretty_expanded', 'print-pretty', ['--expanded']),
    ('gen_gena_regctrl', 'gen-gena-regctrl', []),
    ('gen_gena_dsp_map', 'gen-gena-dsp-map', []),
    ('gen_gena_dsp_h', 'gen-gena-dsp-h', []),
    ('gen_gena_dsp_c', 'gen-gena-dsp-c', []),
    ('gen_gena_dsp', 'gen-gena-dsp', []),
    ('gen_doc', 'gen-doc', []),
    ('doc_copy_template', 'gen-latex-template', []),
    ('gen_consts', 'gen-consts', []),
    ('gen_wbgen_hdl', 'gen-wbgen-hdl', []),
    ('gen_hdl', 'gen-hdl', []),
]

# Options passed on to the commands that accept them:
# (option dest, option of the command).
OPTIONS = [
    ('c_style', '--c-style'),
    ('gen_c_bit_struct', '--bit-struct'),
    ('hdl', '--hdl'),
    ('hdl_preload', '--hdl-preload'),
    ('ff_reset', '--ff-reset'),
    ('address_space', '--address-space'),
    ('out_prefix', '--out-prefix'),
    ('wb_lib_name', '--wb-lib-name'),
    ('axil_lib_name', '--axil-lib-name'),
    ('consts_style', '--consts-style'),
    ('consts_integer_width', '--consts-integer-width'),
    ('custom', '--custom'),
    ('gena_common_visual', '--gena-common-visual'),
    ('doc', '--doc'),
    ('doc_hide_comments', '--doc-hide-comments'),
    ('doc_no_reg_drawing', '--doc-no-reg-drawing'),
    ('doc_include_js_dep', '--doc-include-js-dep'),
    ('rest_headers', '--rest-headers'),
    ('header', '--header'),
    ('word_endian', '--word-endian'),
]


def _command_parsers(aparser):
    """Map command names to their sub-parser."""
    for action in aparser._subparsers._group_actions:
        if isinstance(action, argparse._SubParsersAction):
            return action.choices
    raise AssertionError('no sub-commands')


def _options_for(lparser, largs, cmd_parser):
    """The options of LARGS (that differ from their default) that are
    accepted by CMD_PARSER, as a list of arguments."""
    res = []
    accepted = cmd_parser._option_string_actions
    for dest, opt in OPTIONS:
        value = getattr(largs, dest)
        if value == lparser.get_default(dest) or opt not in accepted:
            continue
        if value is True:
            res.append(opt)
        else:
            res.extend([opt, str(value)])
    return res


def translate_argv(argv, aparser):
    """Translate the cheby 1.x command line ARGV into a list of command lines
    for the sub-command parser APARSER.  Also return the parsed ARGV."""
    lparser = build_legacy_parser()
    largs = lparser.parse_args(argv)
    if largs.example:
        return [['example']], largs
    if largs.input is None:
        lparser.error('argument --input/-i is required')
    parsers = _command_parsers(aparser)

    res = []
    for dest, name, extra in GENERATORS:
        value = getattr(largs, dest)
        if value is None or value is False:
            continue
        if dest == 'gen_edge3':
            sys.stderr.write('warning: --gen-edge3 is deprecated, '
                             'use gen-edge instead\n')
        if dest == 'doc_copy_template' and largs.doc != 'latex':
            lparser.error('--doc-copy-template requires --doc latex')
        if name not in parsers:
            lparser.error("command '{}' (for --{}) is not available".format(
                name, dest.replace('_', '-')))
        cmd_parser = parsers[name]
        cmd_argv = [name] + extra
        if dest == 'gen_hdl' and value == '+units':
            cmd_argv.append('--units')
        elif value is not True and value != '-':
            cmd_argv.extend(['-o', value])
        if dest == 'doc_copy_template':
            # Doesn't read the input file.
            res.append(cmd_argv)
            continue
        cmd_argv.extend(_options_for(lparser, largs, cmd_parser))
        cmd_argv.extend(['-i', largs.input])
        res.append(cmd_argv)
    return res, largs


def translate(argv, aparser):
    """Translate the cheby 1.x command line ARGV.  Print a deprecation
    warning with the equivalent commands.  Return the jobs (list of
    (command, args)), the word endianness and the input file name (None
    if no command reads it)."""
    cmd_lines, largs = translate_argv(argv, aparser)
    msg = 'warning: this command line syntax is deprecated'
    if cmd_lines:
        msg += ', use instead:\n' + ''.join(
            '  cheby {}\n'.format(' '.join(quote(a) for a in c))
            for c in cmd_lines)
    else:
        msg += " (and no generator was given), see 'cheby --help'\n"
    sys.stderr.write(msg)

    jobs = []
    for c in cmd_lines:
        args = aparser.parse_args(c)
        args.cmd.check_arguments(args.cmd_parser, args)
        jobs.append((args.cmd, args))
    # Without generators, the input is still checked (as cheby 1.x did).
    filename = None
    if not jobs or any(cmd.needs_input for cmd, _ in jobs):
        filename = largs.input
    return jobs, largs.word_endian, filename
