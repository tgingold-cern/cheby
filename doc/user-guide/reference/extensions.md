# Extensions

## Changelog

### core

#### 1.0.0 -> 2.0.0

* merge `note` with `description`

### x-fesa

#### 1.0.0 -> 2.0.0

* split `persistence=PPM/Fesa/None` to `persistence=true/false` and
  `multiplexed=true/false`

### x-gena

#### 1.0.0 -> 2.0.0

* replace `code-fields` with `x-enums` extension

## Motivation

In December 2019, it was decided to add versioning for the **schema**
of the core specifications and for the schema of the extensions. The
schema version is defined using semantic versioning. The current
extensions are described in the following sections.

## x-map-info

This extension is the successor of `x-cern-info` and some attributes
previously used in `x-gena` as well.

It contains 2 possible attributes, see below.

### ident

Ident is a unique identifier of a memory map which can be fed back to a
ro register to provide information and identification about what type of
board/firmware the memory map belongs to. The value itself is not
standardized among the different CERN groups.

In RF we have a long standing list of idents (formerly named
ident-code in the old cheburashka based memory maps) for VME which are
mastered centrally by John Molendijk (`john.molendijk@cern.ch`). For
uTCA based boards we start from scratch with a new list of
idents. Currently there is no central person or location to award them
and in fact the firmware does not yet provide any meaningful data. But
a first
[confluence page](https://confluence.cern.ch/pages/viewpage.action?pageId=415713698)
has been created.

* **Previous used ident-code attribute in `x-cern-info/ident-code` and
  `x-gena/ident-code` are migrated to `x-map-info/ident`**

### memmap-version

The memory map version attribute is now a semantic version only consisting
of 3 parts with 8bits each. As an attribute value they have to be
specified as a string separated by dots. The different parts are using
the standard schema MAJOR.MINOR.PATCH as specified by
[Semantic Versioning](https://semver.org). These values are being exposed
by according registers in the firmware/IP cores.

* **Previous `x-cern-info/semantic-mem-map-version` is migrated to
  `x-map-info/memmap-version`**
* **Previous `x-gena/semantic-mem-map-version` is migrated to
  `x-map-info/memmap-version`**
* **Previous `x-gena/map-version` which was a date-code is deprecated and
  should no longer be used in new maps**

## x-gena

Attributes of this extension should NOT be used anymore with new
designs. When using the new gen-cheby generation tool, this attributes
are ignored!

## x-fesa

Attributes provided by this extension should be mainly used and/or
decided on together with the FESA class developer or HW designer with
sufficient experience with FESA.

* generate - default=True
* persistence - default=True
* multiplexed - default=True
* … way more ..

### generate

This attribute allows to specify a boolean value [True|False]. By
default (even if not present) the values is set to "True"

The FESA generator will create a matching field in the data store of the
FESA class for each register if the attribute is not specified or
explicitly declared with "True". If you want to avoid this because the
data does not need to be stored anywhere (for example because you are
reading it every time on the fly from the hardware) this attribute can
be used to suppress generation of a field.

A warning should be issued if the value is set to "False" but
additional attributes such as for example "persistence" or
"multiplexed" are specified.

### persistence

This flag existed already in the past but its usage was rather obscure.
The previous functionality has been split into 2 attributes. One of them
is the persistence attribute. It now does only what the name implies: If
specified with "True" the according setting field in the data store
will be marked as persistent as well; which means its value is
regularly written into the persistency file. Later one is used to
restore the value(s) of the fields when a FESA process is restarted.
Thus it makes for example little sense to declare a status, fault or
other acquisition field (aka ro register) as "persistence" as the
state most likely has changed in the meantime.

### multiplexed

In the past FESA provided an attribute called multiplexed. As of FESA3
v.7.0.0 this has changed. Now they distinguish between multiplexed (setting
fields) and cycle-bound (acquisition fields). For the sake of simplicity
in Reksio we provide only one attribute called "multiplexed".
Depending of the type of the register the attribute belongs to, it is
translated correctly to either of the 2 previous choices depending on
the register type (ro, rw)

## x-driver-edge

TBD: For now this is just the list of existing attributes, further
documentation needs to be added:

* name
* equipment-code
* module-type
* vme-base-addr
* endianness
* bus-type
* board-type
* driver-version
* driver-version-suffix
* edge-version
* schema-version (deprecated, use edge-version)
* description
* device-info
* interrupt-controllers
* irq-resource, dma-resource: for the `PLATFORM` bus type, add an IRQ or
  a DMA resource; each can have a `name` and a `comment`
* generate: set to False to exclude this block/reg from the driver
* fifo: set FIFO depth. To be used within a reg
* block-prefix
* expand: set to *True* to expand block, submap or repeat (with single reg)
  nodes instead of having a single line with increased depth
* include: set to *False* when a direct included submap (*True*) does not
  have a parent `block`

Might be added at some point:

* default-pci-bar-name
* generate-separate-library

### bus-type

Currently supported: VME, PCI, VME64x, PLATFORM

### edge-version

The EDGE version to be used; currently supported 3.x and 4.x.  The default
is 4.1.  The previous name of this attribute, `schema-version`, is
deprecated.

### driver-version

Even there is no clean solution and clear solution yet on the CCDE side,
it is possible to specify a specific version to be used for a specific
hardware type. On the driver (generation) side versioning is now
supported. It therefore is mandatory to specify a version for your
driver. The GUI makes sure the version follows the constraints of
MAJOR.MINOR.PATCH format. This version is directly fed into the CSV
file generated by the Reksio GUI and used by edge to generate a driver.

### driver-version-suffix

With the limitation to MAJOR.MINOR.PATCH for production the feature of
re-releasing a driver is prevented by intention. In order to deal with
this during development, this attribute allows the use of an arbitrary
suffix i.e. “_dev”.

### device-info

The PCI device info is mandatory for PCI modules as the kernel identifies
the board with this ID in order to know which driver to load to access
the hardware.

TBD: Format

It is possible to not add all of the attributes if you have a driver
which fits more than one card.

* vendor-id
* device-id
* subvendor-id
* subdevice-id
* revision-id (for VME64x)

### CHILDREN x-driver-edge

Beside the attributes above x-driver-edge provides two elements
(children) to be specified, for example in an `address-space` (see
[Address-space](../file-format.md#address-space)).

* number
* addr-mode
* data-width
* [size]
* [dma-mode]

### interrupt-controllers

With the following attributes, for each interrupt-controller:

* name
* description
* type: INTC_SR, INTC_CR
* chained
* args: enable-mask,ack-mask
* reg-role
* type: IRQ_V, IRQ_L, ASSERT
* args: min-val, max-val

## x-c-header

Attributes for the C header generator (`cheby gen-c`):

`prefix-struct`
:   On the `memory-map` (root) only.  If true, the structure tags are
    prefixed by the name of the root.  See
    [Generating C header](../generators/gen_c.md).

`name-prefix`
:   On a `block`.  If false, the block's wrapper `struct` is omitted and its
    children are placed directly in the parent structure.

## x-conversions

## x-wbgen

## x-devicetree

The `x-devicetree` extension describes how a memory map generates a
device tree (via `cheby gen-devicetree`). It can be attached to a
`memory-map` (the root) and to `submap` nodes.

Its value is a mapping with:

`label`
:   node label, e.g. `intc0`

`include`
:   sibling `submap` name whose range is added to this node's `reg`.

`children`
:   list of properties to emit.  Each item is a mapping with
    a single key:

    * string: `{name, value}` -> `name = "value";`
    * phandle: `{name, value}` -> `name = <&value>;`
    * u32: `{name, value}` -> `name = <value>;`
    * boolean: `{name}` -> `name;`

On a `memory-map` it describes the root node: any common properties,
the `#address-cells` and `#size-cells` properties, then the children
from the submaps using `[label: ]name@address`.

A runnable example can be found in `testfiles/devicetree/soc.cheby`.

## x-interrupts

The `x-interrupts` extension is tightly linked to `x-devicetree`
extension and describes the interrupt wiring between `submap`
nodes. Its value is a mapping with a `children` list of items, each a
mapping with a single key:

`out`
:   an interrupt output pin, with a mandatory `name`.

`in`
:   an interrupt input pin, making the node an interrupt
    controller, with `name`, `index`, and `source`.

A node with `in` items gets an `interrupt-controller` property and
needs a label (explicit `label` or auto-created).

## x-enums

Enumerations - reusable replacement of `x-gena/code-fields`.

Enumerations are defined under a memory-map element as its children.
They can be referenced (used) by reg and field nodes, using x-enums/name
attribute.

Each enumeration item contains:

* name
* (optional) width
* (optional) description
* (optional) comment
* children
    * item
        * name
        * value

## Deprecated extensions

### x-cern-info

This attribute is deprecated! Please use [x-map-info](#x-map-info).
