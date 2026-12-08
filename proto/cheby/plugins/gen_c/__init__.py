"""C generation: gen-c, gen-c-check-layout."""
from cheby.plugin import Command, open_output
import cheby.gen_header as gen_header
from . import gen_c, gen_laychk


class GenC(Command):
    name = 'gen-c'
    help = 'generate c header file'
    expand = False

    def add_arguments(self, parser):
        parser.add_argument('--c-style', choices=['neutral', 'arm'],
                            default='neutral', help='select style of the header')
        parser.add_argument('--bit-struct', action='store_true',
                            help='generate structures for bit fields in registers')

    def run(self, args, root):
        with open_output(args.output) as f:
            gen_header.gen_file_header(f, 'none', 'h', root, 'code')
            gen_c.gen_c_cheby(f, root, args.c_style, args.bit_struct)


class GenCCheckLayout(Command):
    name = 'gen-c-check-layout'
    help = 'generate c file to check layout of the header'
    expand = False

    def run(self, args, root):
        with open_output(args.output) as f:
            gen_header.gen_file_header(f, 'none', 'h', root, 'code')
            gen_laychk.gen_chklayout_cheby(f, root)


COMMANDS = [GenC, GenCCheckLayout]
