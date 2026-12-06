"""Gena compatible generation: gen-gena-memmap, gen-gena-regctrl,
gen-gena-dsp, gen-gena-dsp-map, gen-gena-dsp-h, gen-gena-dsp-c."""
import os
from cheby.plugin import Command, open_output, add_header_arguments
import cheby.gen_header as gen_header
import cheby.plugins.gen_hdl.print_vhdl as print_vhdl
from cheby.plugins.gen_hdl.hdl.globals import gconfig
from . import gen_gena_memmap, gen_gena_regctrl, gen_gena_dsp


class GenGenaMemmap(Command):
    name = 'gen-gena-memmap'
    help = 'generate Gena MemMap file'
    expand = False

    def add_arguments(self, parser):
        add_header_arguments(parser)

    def run(self, args, root):
        gconfig.hdl_lang = 'vhdl'
        with open_output(args.output) as f:
            h = gen_gena_memmap.gen_gena_memmap(root)
            gen_header.gen_file_header(f, args.header, 'vhdl', root, 'hdl')
            print_vhdl.print_vhdl(f, h)


class GenGenaRegctrl(Command):
    name = 'gen-gena-regctrl'
    help = 'generate Gena RegCtrl file'

    def add_arguments(self, parser):
        parser.add_argument('--gena-common-visual', action='store_true',
                            help='use CommonVisual library in gena code')
        add_header_arguments(parser)

    def run(self, args, root):
        gconfig.hdl_lang = 'vhdl'
        # RegCtrl needs the names computed by the MemMap generator.
        gen_gena_memmap.gen_gena_memmap(root)
        with open_output(args.output) as f:
            h = gen_gena_regctrl.gen_gena_regctrl(root, args.gena_common_visual)
            gen_header.gen_file_header(f, args.header, 'vhdl', root, 'hdl')
            print_vhdl.print_vhdl(f, h)


class _GenGenaDspPart(Command):
    gen = None

    def add_arguments(self, parser):
        add_header_arguments(parser)

    def run(self, args, root):
        with open_output(args.output) as f:
            gen_header.gen_file_header(f, args.header, 'h', root, 'code')
            type(self).gen(f, root)


class GenGenaDspMap(_GenGenaDspPart):
    name = 'gen-gena-dsp-map'
    help = 'generate Gena DSP MemMap file'
    gen = gen_gena_dsp.gen_gena_dsp_map


class GenGenaDspH(_GenGenaDspPart):
    name = 'gen-gena-dsp-h'
    help = 'generate Gena DSP access header file'
    gen = gen_gena_dsp.gen_gena_dsp_h


class GenGenaDspC(_GenGenaDspPart):
    name = 'gen-gena-dsp-c'
    help = 'generate Gena DSP access C file'
    gen = gen_gena_dsp.gen_gena_dsp_c


class GenGenaDsp(Command):
    name = 'gen-gena-dsp'
    help = 'generate all Gena DSP files (in DSP/ and DSP/include/)'
    has_output = False

    def add_arguments(self, parser):
        add_header_arguments(parser)

    def run(self, args, root):
        os.makedirs("DSP/include", exist_ok=True)
        for filename, gen in [
                ("DSP/include/MemMapDSP_{}.h", gen_gena_dsp.gen_gena_dsp_map),
                ("DSP/include/vmeacc_{}.h", gen_gena_dsp.gen_gena_dsp_h),
                ("DSP/vmeacc_{}.c", gen_gena_dsp.gen_gena_dsp_c)]:
            with open_output(filename.format(root.name)) as f:
                gen_header.gen_file_header(f, args.header, 'h', root, 'code')
                gen(f, root)


COMMANDS = [GenGenaMemmap, GenGenaRegctrl, GenGenaDsp,
            GenGenaDspMap, GenGenaDspH, GenGenaDspC]
