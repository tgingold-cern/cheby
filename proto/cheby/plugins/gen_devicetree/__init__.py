"""Linux devicetree generation: gen-devicetree."""
from cheby.plugin import Command, open_output
import cheby.gen_header as gen_header
from . import gen_devicetree


class GenDevicetree(Command):
    name = 'gen-devicetree'
    help = 'generate devicetree file'
    expand = False

    def run(self, args, root):
        with open_output(args.output) as f:
            gen_header.gen_file_header(f, 'none', 'h', root, 'code')
            gen_devicetree.generate_devicetree(f, root)


COMMANDS = [GenDevicetree]
