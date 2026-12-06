from cheby.plugins.gen_hdl.hdl.wbbus import WBBus
from cheby.plugins.gen_hdl.hdl.cernbus import CERNBEBus
from cheby.plugins.gen_hdl.hdl.srambus import SRAMBus
from cheby.plugins.gen_hdl.hdl.simplebus import SimpleBus
from cheby.plugins.gen_hdl.hdl.apbbus import APBBus
from cheby.plugins.gen_hdl.hdl.axi4litebus import AXI4LiteBus
from cheby.plugins.gen_hdl.hdl.avalonbus import AvalonBus


def name_to_busgen(name, root, module):
    if name.startswith('wb-'):
        return WBBus(name, root, module)
    elif name.startswith('apb-'):
        return APBBus(name, root, module)
    elif name == 'axi4-lite-32':
        return AXI4LiteBus(name, root, module)
    elif name == 'avalon-lite-32':
        return AvalonBus(name, root, module)
    elif name.startswith('cern-be-vme-'):
        return CERNBEBus(name, root, module)
    elif name == 'sram':
        return SRAMBus(name, root, module)
    elif name == 'simple-32':
        return SimpleBus(name, root, module)
    else:
        raise AssertionError("Unhandled bus '{}'".format(name))
