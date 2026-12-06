"""Device install script generation: gen-install-script."""
from cheby.plugin import Command, open_output
import cheby.gen_header as gen_header
from . import gen_device_script


class GenInstallScript(Command):
    name = 'gen-install-script'
    help = 'generate device install script'
    expand = False

    def run(self, args, root):
        with open_output(args.output) as f:
            gen_header.gen_file_header(f, 'none', 'python', root, 'code')
            gen_device_script.generate_device_script(f, root)


COMMANDS = [GenInstallScript]
