"""Constants generation: gen-consts.

The gen_c and gena plug-ins also use print_consts.
"""
from cheby.plugin import Command, open_output, add_header_arguments
import cheby.gen_header as gen_header
import cheby.plugins.gen_consts.print_consts as print_consts

HDL_STYLES = ('sv', 'verilog', 'vhdl', 'vhdl-ohwr', 'vhdl-orig')


class GenConsts(Command):
    name = 'gen-consts'
    help = 'generate constants'

    def add_arguments(self, parser):
        parser.add_argument(
            '--consts-style',
            choices=['h', 'matlab', 'matlab-struct', 'python', 'sv', 'tcl',
                     'verilog', 'vhdl', 'vhdl-ohwr', 'vhdl-orig'],
            default='verilog', help='select style of the constants')
        parser.add_argument('--consts-integer-width', type=int,
                            choices=[32, 64], default=32,
                            help='width of the vhdl integer type')
        add_header_arguments(parser)

    def run(self, args, root):
        with open_output(args.output) as f:
            license_kind = 'hdl' if args.consts_style in HDL_STYLES else 'code'
            gen_header.gen_file_header(f, args.header, args.consts_style,
                                       root, license_kind)
            print_consts.pconsts_cheby(f, root, args.consts_style,
                                       args.consts_integer_width)


COMMANDS = [GenConsts]
