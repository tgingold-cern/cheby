"""Linux devicetree generation: gen-devicetree, gen-install-script."""
from cheby.plugin import Command, open_output
import cheby.gen_header as gen_header
from . import gen_devicetree, gen_device_script


class GenDevicetree(Command):
    name = 'gen-devicetree'
    help = 'generate devicetree file'
    expand = False

    def run(self, args, root):
        with open_output(args.output) as f:
            gen_header.gen_file_header(f, 'none', 'h', root, 'code')
            gen_devicetree.generate_devicetree(f, root)


class GenInstallScript(Command):
    name = 'gen-install-script'
    help = 'generate device install script'
    expand = False

    def run(self, args, root):
        with open_output(args.output) as f:
            gen_header.gen_file_header(f, 'none', 'python', root, 'code')
            gen_device_script.generate_device_script(f, root)

COMMANDS = [GenDevicetree, GenInstallScript]
