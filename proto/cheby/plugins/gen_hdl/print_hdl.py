import cheby.plugins.gen_hdl.print_vhdl as print_vhdl
import cheby.plugins.gen_hdl.print_verilog as print_verilog


def print_hdl(out, lang, h):
    """Print HDL tree H to OUT in language LANG (vhdl, verilog or sv)."""
    if lang == 'vhdl':
        print_vhdl.print_vhdl(out, h)
    elif lang == 'verilog' or lang == 'sv':
        print_verilog.print_verilog(out, h)
    else:
        raise AssertionError('unknown hdl language {}'.format(lang))
