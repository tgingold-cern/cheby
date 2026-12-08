"""Display the memory map: print-pretty, print-simple, print-memmap."""
from cheby.plugin import Command, open_output
import cheby.print_pretty as pprint
from . import sprint


class PrintPretty(Command):
    name = 'print-pretty'
    help = 'regenerate the input in YAML'

    def add_arguments(self, parser):
        parser.add_argument('--expanded', action='store_true',
                            help='print the input after hdl expansion')

    def should_expand(self, args):
        return args.expanded

    def run(self, args, root):
        with open_output(args.output) as f:
            pprint.pprint_cheby(f, root)


class PrintSimple(Command):
    name = 'print-simple'
    help = 'display the layout with fields'

    def add_arguments(self, parser):
        parser.add_argument('--expanded', action='store_true',
                            help='display the layout after hdl expansion')

    def should_expand(self, args):
        return args.expanded

    def run(self, args, root):
        with open_output(args.output) as f:
            sprint.sprint_cheby(f, root, True)


class PrintMemmap(Command):
    name = 'print-memmap'
    help = 'display the layout without fields'
    expand = False

    def add_arguments(self, parser):
        parser.add_argument('--verbose', action='store_true',
                            help='verbose display of the layout')

    def run(self, args, root):
        with open_output(args.output) as f:
            sprint.sprint_cheby(f, root, False, args.verbose)


COMMANDS = [PrintPretty, PrintSimple, PrintMemmap]
