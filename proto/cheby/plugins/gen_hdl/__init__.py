"""HDL generation: gen-hdl.

Contains the HDL generator (gen_hdl, hdl/), the HDL optimisation helpers
(hdlopt, hdlutils) and the VHDL/Verilog printers (print_vhdl, print_verilog,
print_hdl).  The gena, gen_wbgen_hdl and gen_doc plug-ins also use them.
"""
import sys
from cheby.plugin import (Command, open_output, add_header_arguments,
                          add_hdl_lang_argument)
import cheby.gen_header as gen_header
import cheby.plugins.gen_hdl.gen_hdl as gen_hdl
import cheby.plugins.gen_hdl.print_verilog as print_verilog
from cheby.plugins.gen_hdl.print_hdl import print_hdl
import cheby.plugins.gen_hdl.hdl.globals
from cheby.plugins.gen_hdl.hdl.globals import gconfig


class GenHdl(Command):
    name = 'gen-hdl'
    help = 'generate hdl file'

    def add_arguments(self, parser):
        add_hdl_lang_argument(parser)
        parser.add_argument(
            '--hdl-preload', action='store_true',
            help='preload registers with their preset value if it exists '
                 '(if this flag is not supplied, the preset value is only '
                 'written to the registers by the reset routine).')
        parser.add_argument('--ff-reset', choices=['sync', 'async'],
                            default='sync',
                            help='select synchronous or asynchronous reset '
                                 'for flip-flops')
        parser.add_argument('--address-space',
                            help='address space to generate (required if the '
                                 'memory map has address spaces)')
        parser.add_argument('--units', action='store_true',
                            help='generate one file per unit, named '
                                 'OUT_PREFIX<unit>.sv (verilog/sv only); '
                                 '--output is not used')
        parser.add_argument('--out-prefix', default='',
                            help='path prefix for the --units output files')
        parser.add_argument('--wb-lib-name', default=cheby.plugins.gen_hdl.hdl.globals.libname,
                            help='name of the VHDL library where wishbone_pkg '
                                 'is compiled')
        parser.add_argument('--axil-lib-name', default=cheby.plugins.gen_hdl.hdl.globals.libname,
                            help='name of the VHDL library where AXI_pkg is '
                                 'compiled')
        add_header_arguments(parser)

    def check_arguments(self, parser, args):
        if args.units and args.hdl == 'vhdl':
            parser.error('--units requires --hdl=verilog or --hdl=sv')

    def run(self, args, root):
        gconfig.hdl_lang = args.hdl
        gconfig.rst_sync = (args.ff_reset != 'async')
        gconfig.preload_reg_preset = args.hdl_preload

        if not root.c_address_spaces_map:
            if args.address_space is not None:
                sys.stderr.write('error: --address-space not allowed (no address space)\n')
                sys.exit(2)
            top = root
        else:
            if args.address_space is None:
                sys.stderr.write('error: --address-space required\n')
                sys.exit(2)
            top = root.c_address_spaces_map.get(args.address_space)
            if top is None:
                sys.stderr.write('error: no address space "{}"\n'.format(args.address_space))
                sys.exit(2)
        h = gen_hdl.generate_hdl(top, args.wb_lib_name, args.axil_lib_name)
        if args.units:
            print_verilog.print_verilog_per_units(h, args.out_prefix)
        else:
            with open_output(args.output) as f:
                gen_header.gen_file_header(f, args.header, args.hdl, root,
                                           'hdl', root.version)
                print_hdl(f, args.hdl, h)


COMMANDS = [GenHdl]
