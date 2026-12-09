# Cheby File Format

## General Structure

The Cheby file format represent a hierarchy of nodes.  A node contains
a list of attribute and children.  An attribute is designated by a name and
has a value (a string, a boolean or an integer).  The children are nodes,
organized as a list.

The Cheby file format described in this manual is based on YAML, so
that there is no new format to invent and many text editors have
already support for it.  However the file extension is usually
`.cheby`.

The nodes are `memory-map`, `reg`, `field`, `memory`, `repeat`, `block`,
`submap` and `address-space`.

Some attributes are common to all nodes:

* `name`: The name of the node.  This is required for all nodes.  The name is
  also used to create HDL or C names in generated files.

* `comment`: A short text that explain the purpose. It is copied into the code
  (as a comment). This attribute is not required but it is recommended to always
  provide it.

* `description`: A longer text that explain the purpose in detail. It is copied
  into the generated documentation. Newlines are honored according to the YAML
  specification. In regular strings, you can add an empty line to generate a
  newline. Alternatively, you can also explicitly add them in double-quoted
  strings, e.g. `description: "line1 \n line2"`.

* `children`: For nodes that have children, this is a list of the children.

* `address`: An optional byte address relative to the parent.  The address must
  be correctly aligned.  If not provided or if the value is `next`, then the
  address is computed using the previous one and the alignment.  It is possible
  to go backward by providing explicit address (e.g.: the first child has address
  4 and the second one has address 0), but this is not recommended and be a source
  of errors (in particular with automatic addresses that are always computed
  from the previous node). Overlapping addresses are detected by the tools.

* `x-NAME`: Extensions for tool or feature `NAME`. The Cheby file
  format is extensible so that new tools can be easily created without
  backward compatibility issues.

* `x-hdl`: Extensions for hdl generation.

* `x-gena`: Extensions for Gena compatibility.

* `x-wbgen`: Extensions for wbgen compatibility.

More extensions and their arguments are documented in a
[dedicated chapter](reference/extensions.md).

## Header

A cheby file is an associative array named `memory-map`.  The only purpose of
this name is to easily refuse a random YAML file.

The `bus` attribute specifies which bus will be used to interface the CPU with
the HW module.  It can be:

* `apb-32`: APB bus with 32 bit of data

* `avalon-lite-32`: AVALON bus with 32 bit of data

* `axi4-lite-32`: AXI4 lite bus with 32 bit of data

* `cern-be-vme-SZ`: CERN VME-like bus using `SZ` data bit.  `SZ` can be
  8, 16 or 32.

* `cern-be-vme-split-SZ`: CERN vme-like bus with split read and write address lines

* `cern-be-vme-err-SZ`, `cern-be-vme-err-split-SZ`: like the above, with a
  bus error output

* `wb-32-be`, `wb-16-be`: wishbone with 32 or 16 bit of data using the
  big-endian convention

* `wb-32-le`, `wb-16-le`: wishbone with 32 or 16 bit of data using the
  little-endian convention

* `wb-16`, `wb-32`: wishbone using 16 or 32 bit of data and
  big-endian convention by default

* `simple-32`: a simple bus (with 32 bit of data) based on strobe and ack pulses.

* `sram`: an even simpler bus (with 32 bit of data) without ack signal
  so data is expected on the next clock tick. As such, it can **not**
  be used as a `bus` but only as an `interface` for RAM or Submap
  elements.

The attribute `word-endian` can be used to specify the word endianness
(how multi-word registers are laid out in memory).  It is optional,
and the default is set according to the bus: `big` by default for
`wb-32-be` and `cern-be-vme`, `little` for `wb-*-le`, `apb-32`, `axi4-lite-32`,
`simple-32` and `avalon-lite-32`.  It is possible to use `none` to
disallow any multi-word registers, and thus having also a portable
memory map.

If you need to reserve area in a module, you can use the `size`
attribute to specify the size (in bytes) of the memory space used by
the module.  The suffixes k, M and G are allowed.

To add file header comments to generated files, the `header` attribute supports the
following possible fields:

* `all`: Text included in all supported generated file.

* `code`: Text included in generated code files.

* `doc`: Text included in generated documentation files.

* `hdl`: Text included in generated HDL files.

* `default`: Text used when no target-specific field is defined.

`all` is emitted first, followed by the matching target-specific text.
If that field is absent, `default` is used instead.

It is possible to specify a semantic version using the `version`
attribute.  The version consists of 3 numbers between 0 and 255
separated by a dot.  The version appears in generated files. Note that
`memory-map/version` **is now deprecated**, use
`x-map-info/memmap-version` instead - see [x-map-info](reference/extensions.md#x-map-info).

The following attributes under `x-hdl` are supported:

`busgroup`
:   Use an input and an output record (in vhdl) for the bus.  The
    value is a boolean.

`iogroup`
:   Use an input and an output record (in vhdl) for the I/O. This
    will also generate a package to declare the records.  The value of this
    attribute is the name of the port.

`iogroup-flatten`
:   When set to `false` on a block or repeat that also has
    an `iogroup` attribute, the signals are grouped into a nested VHDL record
    instead of being merged into the parent interface.  This allows hierarchical
    access such as `top_regs_o.sub_regs.field`.  The default is `true`.
    Only supported for VHDL; ignored for Verilog and SystemVerilog.

`repeat-idx-separator`
:   For `repeat` nodes, sets the string used between the
    repeat name and the expanded index when generating names.  The default is `_`.
    Set it to an empty string (`""`) to disable the separator.  Any other string
    value can be used as a custom separator.

`repeat-indexing`
:   When set to `true` on a `repeat` node, the repeat
    children are accessed using array indexing instead of flat expanded names.
    In VHDL this generates arrays of records accessed as `itf_o(0).field`;
    in Verilog and SystemVerilog it generates an interface array accessed as
    `itf[0].field` (where `itf` is the `iogroup` name).  The default is
    `false`.  Can be combined with `iogroup` and `iogroup-flatten` for nested
    record arrays.

`repeat-type-prefix`
:   When set to `true` on a `repeat` node with
    `repeat-indexing`, the element type is prefixed with the enclosing block
    (e.g. `t_filter_adc` instead of `t_adc`).  Use it when two repeats with the
    same name are in different blocks, which would otherwise both generate the
    same type.  Only the type name changes, signal access is unchanged.  It has
    no effect when the repeat is not inside a record, or when the element type is
    reused from a submap.  The default is `false`.

`reg-prefix`
:   If false, discard register prefix and every prefix before
    register.  So only the name of the field is kept. This creates shorter names.
    This attribute is inherited.

`block-prefix`
:   If false, discard block prefix, in order to create shorter
    names.  This attribute is inherited.

`name-prefix`
:   If false on a block, repeat or submap, the node's own name is
    excluded from the prefix used to generate HDL identifiers and documentation
    names for its descendants.  Unlike `block-prefix`, this attribute is **not**
    inherited: it only affects the single node where it is set.  This is useful
    when a block exists purely for address grouping and its name should not appear
    in the generated signal names.

`pipeline`
:   Finely define the pipelining.  In case of timing closure issues,
    you can set this value to "all".  Possible values are "rd-in", "rd-out",
    "wr-in", "wr-out".  Values starting with "wr-" act on signals for write
    commands, while values starting with "rd-" act on signals for read commands.
    Values finishing with "-in" acts on input signals, while values finishing
    with "-out" acts on output signals.  So for example "wr-in" adds a
    registers on input signals for write commands.  It is possible to use a
    set of values separated by commas.  The default is "wr-in,rd-out", except
    for the `avalon-lite-32` bus where it is "none" (the Avalon interface
    already inserts a pipeline stage).
    There are also aliases: "wr" is for "wr-in,wr-out", "rd" for "rd-in,rd-out",
    "in" for "wr-in,rd-in" and "out" for "wr-out,rd-out".
    Finally it is possible to use "none" not to use any pipelining.
    The pipelining is a single barrier of registers inserted on an internal bus,
    which is created from the external bus.
    Please note, that without correct pipelining of the write request and read
    response ("wr-in,rd-out"), the `apb-32` interface might complete its write and
    read request without the access phase and hence, in a single clock cycle only
    (contrary to the standard's specifications). Also in case of a write request,
    the updated data might be applied earlier than at the end of the access phase
    (contrary to the standard's specifications).

`name-suffix`
:   The name of the hdl entity or module is by default the name of
    the memory map.  This attribute adds a suffix to those names.

`bus-granularity`
:   Specify the granularity of the addresses. If set to
    `word`, the address bus LSB bits are omitted.  So if a word is 4
    bytes, the address bus start at bit 2.  If set to `byte`, the address
    bus start at 0 (but those extra bits are ignored).  The default is
    `word` and this option is currently only supported by the `axi4-lite-32`
    and `apb-32` buses and ignored by the other buses.  The purpose of this option is for
    compatibility with Xilinx Vivado graphical tools.

`bus-error`
:   Use the dedicated bus features to signal an error in case of
    an addressing error, i.e. when accessing an address without corresponding
    mapping, or an invalid request, i.e. when making a write request to a
    write-only register. The value is a boolean. By default this option is
    disabled. Only the following bus interfaces are supported:

    * `apb-32`: In case of an error, the APB slave error signal (`PSLVERR`) is
      asserted as soon as the request is acknowledged (`PREADY` is asserted).

    * `axi4-lite-32`: In case of an error, the AXI4 Lite response signal (`BRESP`
      or `RRESP`) is non-zero returning `SLVERR` (`0b10`).

    * `wb-*`: In case of an error, the request is not acknowledged (`ACK` stays
      deasserted) but instead an error is returned (`ERR` is asserted).

`wmask`
:   Enable the masking of the write data in a write request through the
    dedicated bus features. The value is a boolean. By default this option is
    disabled. Only the following bus interfaces are supported:

    * `apb-32`: Using the `PSTRB` signal a Byte-wise mask is applied.

    * `avalon-lite-32`: Using the `BE` signal a Byte-wise mask is applied.

    * `axi4-lite-32`: Using the `WSTRB` signal a Byte-wise mask is applied.

    * `wb-*`: Using the `SEL` signal a Byte-wise mask is applied.

`lock-port`
:   Adds a single-bit input port to the interface used as a lock
    indication. If asserted, all registers and fields with a `lock` attribute
    cannot be written to and their value remains constant or changes to a
    predefined value.

`bus-attribute`
:   Specify here `Xilinx` in order to add dedicated
    `X_INTERFACE_INFO` port attributes to the bus signals, which can help
    for bus recognition by Xilinx/AMD IP Integrator tool.

## Registers

A register uses one (usual case) or two (for 64-bit registers) words address.
It can be directly read or written by the CPU and each used bit or group of
bits generates a port.

The access mode is defined from the point of view of the software.  It slightly
change the generated hardware:

* `rw` (read/write): This generates flip-flops whose value is directly
  available to the hardware.  The software can write to modify the value or
  read to get the current value.  The hardware cannot change the value.

* `wo` (write-only): Like `rw`, but the software cannot read the current value.

* `ro` (read-only): This creates no hardware but just a port.  The software can
  read the current value of the port, and cannot modify it.

The size (in bits) of the register can be specified by the `width` attribute.
The size can be larger than a word (but then you have to consider word
endianness issues).

It is possible to have fields in a register.  A field is a group of
consecutive bits and has a name.

If there is no field, this is a plain register.

The following attributes under `x-hdl` are supported:

`write-strobe`
:   True to generate an additional signal that is
    asserted when the register is written by the host.  The name of the
    signal is `_wr_o` appended to the name of the register.  The strobe
    signal is asserted for one cycle when a write request for this
    register is detected.

`read-strobe`
:   True to generate an additional signal that is asserted
    when the register is read by the host.  The name of the signal is
    `_rd_o` appended to the name of the register.  The strobe signal is
    asserted for one cycle.

`write-ack`
:   True to generate an additional signal for the write ack.  The
    user must assert this signal for one cycle to acknowledge the write.  It
    doesn't make sense to have this signal without the write strobe signal.  The
    name of the signal is `_wack_i` appended to the name of the register.

`read-ack`
:   True to generate an additional signal for the read ack.  The user
    must assert this signal for one cycle to acknowledge the read.  It doesn't
    make sense to have this signal without the read strobe signal.  The name of
    the signal is `_rack_i` appended to the name of the register.

`port`
:   Defines how ports are created and only when there are fields.
    When set to `reg`, only one port per direction is created using the
    size of the register.  User has to extract the fields from this port.  When
    set to `field` (the default), ports are created for each field.

`type`
:   Provide a default value for the `type` attribute of fields.  A field
    can overwrite the value.  See [fields](#fields) for the values.

### Plain Registers

A plain register has a type, which could be `unsigned` (the default), `signed` or
`float`.  The type has no impact on the hardware, but changes the
software view.

It is possible to define the initial (just after a reset) value of a
register using the `preset` attribute.  It is also possible, but not enabled
by default, to set the value of the register when the device starts (if
supported by your platform) to the `preset` attribute (see `--hdl-preload`).

Using the `constant` attribute, a register gets a constant value taken from
the root.  When `constant` is set to `memmap-version`, the value of the
register is the `x-map-info/memmap-version` of the root; when it is set to
`ident`, the value is the `x-map-info/ident` of the root.  Bits 0 to 7 of a
version are set to the patch level, bits 8 to 15 to the minor version and
bits 16 to 23 to the major.  For 32 bit registers, `constant: version` uses
the deprecated root `version` attribute instead.  You cannot have both
`preset` and `constant` attributes.

Setting the `lock` attribute of `x-hdl` to true, a writable register or field
can be temporarily locked. While being locked, the register or field maintains
its current value and ignores any write requests. Alternatively, the
`lock-value` attribute of `x-hdl` sets a value that the output takes while
being locked; the register itself can still be written.  `lock` and
`lock-value` cannot be used together. The locking
behavior is controlled via an external signal (defined through the
`lock-port` attribute of `x-hdl` on the memory map).

The `type` attribute within `x-hdl` is available and behaves as
defined below in the section for fields.

Example of a plain register:

```yaml
    - reg:
        name: reg1
        description: a reg without fields
        width: 32
        access: rw
        type: unsigned
        preset: 0x123
```

### Fields

There can be several fields in a register, and all of them have the same
access right.  Bits used by a field are specified by the `range` attribute.
The range is a single number if the field is 1 bit, or in the form of `hi-lo`
where `lo` is the lowest bit and `hi` is the highest bit.  Bits are numbered
using the little endian convention.

It is possible to define the initial (reset) value of a field using the
`preset` attribute.

It is possible to use a different type than the register type (which
acts as the default type). The `float` type is not available for
fields. It is however possible to use an enumeration type by using the
[x-enums extension](reference/extensions.md#x-enums), where its name must be defined in
the root `x-enums` extension.  The width of the field must be the same
as the width of the enumeration.

The `type` attribute within `x-hdl` is available.  It can be set to:

`reg`
:   A register is created which can be read or written from the
    bus.  The value of the register is available on the ports.  This is
    the default unless register access type is `ro`.

`no-port`
:   A register is created that can be read or written from the bus but
    has no input or output ports. It can be used like a small memory.

`wire`
:   No logic is created.  In case of read from the bus, the current
    value on the input ports is returned.  The output ports are directly connected
    to the data bus.  It doesn't make sense not to also have a strobe port for
    write.  The `preset` attribute of a `wire` is ignored by `gen-hdl` (with a
    warning), but still used by other generators such as `gen-consts`.  This
    is the default when the access type is `ro`.

`const`
:   No output available, the value is a constant, set by the `preset`
    attribute.

`autoclear`
:   Only for outputs.  In case of a write from the bus, the value
    is set on the output ports for only one clock cycle and then cleared.

`or-clr`, `or-clr-out`
:   A register is created, and the current value is or-ed
    with the input port. The register is cleared on a write (when bits are 1).
    This allows to capture events. The `or-clr-out` also outputs the resulting
    signal. This can be particularly useful to implement  level-based interrupts.
    Software developers should be careful when using these registers: they should
    only clear bits that were read as 1; otherwise they could miss events.

Example of a register with two fields:

```yaml
    - reg:
        name: reg0
        description: a normal reg with some fields
        width: 32
        access: rw
        children:
          - field:
              name: field0
              description: 1-bit field
              range: 1
          - field:
              name: field1
              description: a field with a preset value
              range: 10-8
              preset: 2
```

## Blocks

A block is simply a group of elements (registers, rams, submaps or blocks).
This is used only to create a hierarchy, but also offers the possibility
to specify an address or an alignment.

It is possible to reserve space at the end of a block with the `size`
attribute.  It specifies the size (in bytes) of the block. The suffixes k, M
and G are allowed.

The `block-prefix`, `reg-prefix` and `name-prefix` attributes are available
within `x-hdl`, to control name generation.  While `block-prefix` and
`reg-prefix` are inherited by all descendants, `name-prefix` only affects the
single node where it is set: when false, that node's name is removed from the
prefix passed to its children.

Example of a block:

```yaml
    - block:
        name: block1
        description: A block of registers
        children:
        - reg:
           name: b1reg0
           access: wo
           width: 32
```

Example using `name-prefix` to suppress the block name from identifiers:

```yaml
    - block:
        name: grouping_blk
        x-hdl:
          name-prefix: false
        x-c-header:
          name-prefix: false
        children:
        - reg:
           name: ctrl
           access: rw
           width: 32
```

In this example, the generated HDL signal name for the register will be
`ctrl` rather than `grouping_blk_ctrl`.  With `x-c-header/name-prefix: false`,
the C header also omits the block wrapper struct so `ctrl` appears directly in
the parent struct.  `x-hdl/name-prefix` does not affect C generation; use
`x-c-header/name-prefix` for that.

When a child block or repeat declares its own `iogroup` inside a parent
that also has one, setting `iogroup-flatten` to `false` generates a nested
VHDL record instead of flat signals.

Example of a nested iogroup:

```yaml
memory-map:
  bus: wb-32-be
  name: nested_iogroup1
  x-hdl:
    iogroup: regs
  children:
    - reg:
        name: areg
        width: 32
        access: rw
    - block:
        name: blk
        x-hdl:
          iogroup: blk_regs
          iogroup-flatten: false
        children:
        - reg:
            name: breg1
            width: 32
            access: rw
        - reg:
            name: breg2
            width: 32
            access: ro
```

The registers of `blk` are then accessed as `regs_o.blk_regs.breg1` and
`regs_o.blk_regs.breg2`.

## RAMs

A RAM is represented by an `memory` element with one register as a
child.  The total size of the ram is specified by the `memsize`
attribute (usually it should be a power of 2) and allows k, M or G
suffixes.  Instead of the total size, the number of elements can be
specified by the `memdepth` attribute.  Note that the width of the ram
(the number of address lines) is computed from the size of the ram and
the size of the register.

Unless the attribute `interface` is present, the memory is
automatically instantiated using `cheby_dpssram` (Dual Port Simple
SRAM) from [OHWR general-cores](https://ohwr.org/project/general-cores).
Otherwise the attribute specifies the type of
[bus](#header), like for an external submap.

If the `dual-clock` attribute of `x-hdl` is set to True, the external memory
port is clocked by an external input.

Example of a ram:

```yaml
    - memory:
        name: ram_ro1
        memsize: 16
        children:
          - reg:
              name: value
              access: rw
              width: 32
```

## Repetition

It is possible to replicate elements using `repeat`.  The number of
repetitions is set by the `count` attribute.

Be careful that such a repetition can generate a lot of hardware.

Example of a replication:

```yaml
    - repeat:
        name: arr1
        count: 2
        children:
          - reg:
              name: areg1
              access: rw
              width: 32
```

For generated names, the separator between the repeat name and the index can
be controlled with `x-hdl/repeat-idx-separator` on the repeat node.  By
default it is `_`; setting `""` removes the separator.

Examples of generated HDL prefixes for `name: chan`, `count: 2`,
and `name: cfg`:

* default separator (`_`): `chan_0_cfg`, `chan_1_cfg`
* no separator (`""`): `chan0_cfg`, `chan1_cfg`
* custom separator (`"_n"`): `chan_n0_cfg`, `chan_n1_cfg`

The separator is used as-is, so it must produce valid HDL identifiers (for
example `"-"` would not).

Example with separator disabled:

```yaml
    - repeat:
        name: chan
        count: 2
        x-hdl:
          repeat-idx-separator: ""
        children:
          - reg:
              name: cfg
              access: rw
              width: 32
```

When `repeat-indexing` is set to `true`, the repeat generates an array that
can be indexed rather than expanding each instance with a flat name.  The
ports are named after the `iogroup`: in VHDL the access looks like
`itf_o(0).ctrl`; in Verilog/SystemVerilog it becomes `itf[0].ctrl`.

Example with array indexing:

```yaml
    - repeat:
        name: chan
        count: 4
        x-hdl:
          iogroup: itf
          iogroup-flatten: false
          repeat-indexing: true
        children:
          - reg:
              name: ctrl
              access: rw
              width: 32
          - reg:
              name: status
              access: ro
              width: 32
```

This produces, for instance in VHDL:

```vhdl
  type t_itf_master_out is record
    ctrl             : std_logic_vector(31 downto 0);
  end record t_itf_master_out;
  type t_itf_slave_out is record
    status           : std_logic_vector(31 downto 0);
  end record t_itf_slave_out;
  subtype t_itf_master_in is t_itf_slave_out;
  type t_itf_master_out_array is array(natural range <>) of
    t_itf_master_out;
  type t_itf_master_in_array is array(natural range <>) of
    t_itf_master_in;
  ...
    itf_i                : in    t_itf_master_in_array(3 downto 0);
    itf_o                : out   t_itf_master_out_array(3 downto 0)
  ...
  itf_o(0).ctrl <= chan_0_ctrl_reg;
```

And in Verilog/SystemVerilog:

```verilog
interface t_itf;
  logic [31:0] ctrl;
  logic [31:0] status;
  modport master(
    input status,
    output ctrl
  );
  ...
endinterface
  ...
    t_itf.master itf[4]
  ...
  assign itf[0].ctrl = chan_0_ctrl_reg;
```

The element types of an indexed repeat are named after the repeat
(`t_<repeat>_master_out`, `t_<repeat>_master_in`, ...).  Two repeats with
the same name in different blocks therefore generate the same types, and the
VHDL package fails to compile.  Set `repeat-type-prefix` to `true` to prefix
the types with the enclosing block.

For example, two blocks, each with a repeat of 4 ADCs:

```yaml
memory-map:
  name: adcs
  bus: wb-32-be
  x-hdl: {iogroup: regs}
  children:
    - block:
        name: ctrl
        x-hdl: {iogroup: ctrl, iogroup-flatten: false}
        children:
          - repeat:
              name: adc
              count: 4
              x-hdl: {repeat-indexing: true}
              children:
                - reg: {name: cfg, access: rw, width: 32}
    - block:
        name: filter
        x-hdl: {iogroup: filter, iogroup-flatten: false}
        children:
          - repeat:
              name: adc
              count: 4
              x-hdl: {repeat-indexing: true, repeat-type-prefix: true}
              children:
                - reg: {name: depth, access: rw, width: 32}
```

|                                 | `ctrl.adc` type    | `filter.adc` type                     |
| ------------------------------- | ------------------ | ------------------------------------- |
| Without `repeat-type-prefix`    | `t_adc_master_out` | `t_adc_master_out` (already declared) |
| With `repeat-type-prefix: true` | `t_adc_master_out` | `t_filter_adc_master_out`             |

Only the type names change.  The signals are still accessed as
`regs_o.ctrl.adc(0).cfg` and `regs_o.filter.adc(0).depth`.

!!! note
    In the current version, `gen-hdl` fails when blocks with
    `iogroup-flatten: false` contain an indexed repeat but the root has no
    `iogroup`.  Set an `iogroup` on the root as in the example above.

## Submap

If the `filename` attribute is not present, then this is a generic
submap and a bus port is generated in the HDL. The size of the submap
is required. The attribute `interface` specifies which interface is
used for the connection, see the [bus](#header) attribute.

Example of a generic submap:

```yaml
    - submap:
        name: sub3
        size: 0x1000
        description: A bus
        interface: wb-32-be
```

If the `filename` attribute is present, the `size` attribute is not allowed as
the size of the submap is defined by the memory map given by the file.  If the
`include` attribute is present and set to `True`, then the memory map
described by the file is included directly, otherwise a bus interface is
generated in the HDL.

Example of a normal submap:

```yaml
    - submap:
        name: sub1
        description: A normal submap
        filename: demo_all_sub.cheby
```

Example of an included submap:

```yaml
    - submap:
        name: sub2
        description: An included submap
        filename: demo_all_sub.cheby
        include: True
```

By default, when a submap is included, the record types of its `iogroup` are
duplicated in the parent's VHDL package.  Setting the `x-hdl/reuse-submap-types`
attribute to `True` makes the parent reuse the package generated for the submap
when compiled standalone, instead of duplicating its record types.  This avoids
type duplication and keeps a single source of truth for the submap's interface.

This option requires `include: True` and is only supported for VHDL (it is
ignored with a warning for Verilog and SystemVerilog).  The included file must
define a top-level `iogroup`.

Example of an included submap reusing the submap's package types:

```yaml
# leaf.cheby
memory-map:
  name: leaf
  bus: wb-32-be
  x-hdl:
    iogroup: io
  children:
    - reg:
        name: ctrl
        width: 32
        access: rw

# top.cheby
memory-map:
  name: top
  bus: wb-32-be
  children:
    - submap:
        name: leaf_inst
        filename: leaf.cheby
        include: True
        x-hdl:
          reuse-submap-types: True
```

The generated `top.vhd` imports `leaf_pkg` and references its types directly
rather than re-declaring them in `top_pkg`:

```vhdl
use work.leaf_pkg.all;
...
entity top is
  port (
    ...
    leaf_inst_o : out t_io_master_out;  -- type from leaf_pkg
    leaf_inst_i : in  t_io_slave_out;
  );
```

## Address-space

This concept was introduced for more complex memory maps where there might be
an address overlap software-side due to the use of for instance PCI BARs.
It is mainly used in conjunction with the `x-driver-edge` extension.

Its use is restricted to the top level only. For HDL generation the
address-space needs to be specified as follows:

```shell
cheby gen-hdl --address-space bar0 -i INPUT.cheby
```

An address-space requires a `name` and `children` nodes.
