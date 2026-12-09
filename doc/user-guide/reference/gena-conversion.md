# Gena to Cheby Conversion

This page documents how gena/cheburashka files are translated to Cheby
(see [Gena Compatibility](../compatibility/gena.md)).

In the tables below, *ignored* means the attribute is dropped during the
conversion.

On every node, a `note` is merged into the `description` (it is appended to
it, or used as the description if there is none).

## memory-map (root node)

Converted to `memory-map`.

| Gena                        | Cheby                                          |
| --------------------------- | ---------------------------------------------- |
| `description`               | `description`                                  |
| `comment`                   | `comment`                                      |
| `comment-encoding`          | only `PlainText` is allowed, *ignored*         |
| `name`                      | `name`                                         |
| `mem-map-access-mode`       | allows `A24/D8`, `A24/D16`, `A32/D32`          |
| `area-depth`                | `size`                                         |
| `map-version`               | `x-gena/map-version`                           |
| `ident-code`                | `x-map-info/ident`                             |
| `gen.library`               | `x-gena/gen/vhdl-library`                      |
| `gen.package`               | `x-gena/gen/package`                           |
| `gen.no-creg-mux-dff`       | `x-gena/gen/no-creg-mux-dff`                   |
| `gen.no-reg-mux-dff`        | `x-gena/gen/no-reg-mux-dff`                    |
| `gen.no-mem-mux-dff`        | `x-gena/gen/no-mem-mux-dff`                    |
| `gen.dsp`                   | `x-gena/gen/dsp`                               |
| `gen.no-hdl`                | `x-gena/gen/ignore`                            |
| `gen.split-address`         | modifies the bus name                          |
| `gen.error=on`              | modifies the bus name                          |
| `gen.include`               | *ignored*                                      |
| `driver-name`               | `x-driver-edge/name`                           |
| `equipment-code`            | `x-driver-edge/equipment-code`                 |
| `note`                      | merged into `description`                      |
| `module-type`               | `x-driver-edge/module-type`                    |
| `semantic-mem-map-version`  | `x-map-info/memmap-version`                    |
| `vme-base-addr`             | `x-driver-edge/vme-base-addr`                  |
| `vme-base-address`          | `x-driver-edge/vme-base-addr`                  |

## memory-map.constant-value

Converted to an `x-driver-edge/constant-value` list, keeping the `name`,
`value`, `description` and `comment` attributes.

## memory-map.configuration-value

Converted to an `x-fesa/configuration-value` list, keeping the `name`,
`value`, `description` and `comment` attributes.

## memory-map.fesa-class-properties

*Ignored.*

## memory-map.register-data

Converted to `reg`.

| Gena                        | Cheby                                          |
| --------------------------- | ---------------------------------------------- |
| `description`               | `description`                                  |
| `comment`                   | `comment`                                      |
| `comment-encoding`          | only `PlainText` is allowed, *ignored*         |
| `name`                      | `name`                                         |
| `access-mode`               | `access` (`ro`, `rw` or `wo`); `rmw` → `access: rw` and `x-gena/rmw=True` |
| `address`                   | `address`                                      |
| `element-width`             | `width`                                        |
| `bit-encoding`              | `type` (`unsigned`, `signed` or `float`)       |
| `note`                      | merged into `description`                      |
| `auto-clear`                | `x-gena/auto-clear`                            |
| `preset`                    | `preset` of the register, or split into the `preset` of each field; preset bits outside the fields are kept in `x-gena/holes-preset` (see `--keep-preset`) or dropped with a warning |
| `gen.write-strobe`          | `x-gena/gen/write-strobe`                      |
| `gen.srff`                  | `x-gena/gen/srff`                              |
| `gen.bus-out`               | `x-gena/gen/bus-out`                           |
| `gen.no-split`              | `x-gena/gen/no-split`                          |
| `gen.ext-creg`              | `x-gena/gen/ext-creg`                          |
| `gen.ext-acm`               | `x-gena/gen/ext-acm`                           |
| `gen.ignore`                | `x-gena/gen/ignore`                            |
| `gen.read-strobe`           | `x-gena/gen/read-strobe`                       |
| `gen.resize`                | `x-gena/gen/resize`                            |
| `gen.mux`                   | `x-gena/gen/mux`                               |
| `code-generation-rule`      | `Fesa` → `x-driver-edge/generate=False`, `HW` → `x-fesa/generate=False`, `HW,Fesa` → nothing (the default being `True`) |
| `persistence`               | `x-fesa/persistence` and `x-fesa/multiplexed` (`PPM` → both true, `Fesa` → persistent only, `None` → both false) |
| `max-val`                   | *ignored*                                      |
| `min-val`                   | *ignored*                                      |
| `unit`                      | *ignored*                                      |
| `read-conversion-factor`    | `x-conversions/read`                           |
| `write-conversion-factor`   | `x-conversions/write`                          |

## code-field

The code-fields of the following elements are converted to an enumeration:

* `memory-map.register-data.code-field`
* `memory-map.register-data.sub-reg.code-field`
* `memory-map.register-data.bit-field.code-field`

By default, an `enum` is added to the root `x-enums` list, named after the
path of the element (for example `block_reg_field`), and the element refers
to it with `x-enums/name` (see [x-enums](extensions.md#x-enums)).

| Gena          | Cheby (`x-enums` item)        |
| ------------- | ----------------------------- |
| `name`        | `name`                        |
| `code`        | `value`                       |
| `description` | `description`                 |
| `comment`     | `comment`                     |

With the `--no-enums` option of `gena2cheby`, the code-fields are instead
kept as an `x-gena/code-field` list with the `name`, `code`, `description`
and `comment` attributes.

## memory-map.register-data.bit-field-data

Converted to `field`.

| Gena                        | Cheby                                          |
| --------------------------- | ---------------------------------------------- |
| `description`               | `description`                                  |
| `comment`                   | `comment`                                      |
| `comment-encoding`          | only `PlainText` is allowed, *ignored*         |
| `name`                      | `name`                                         |
| `bit-preset`                | `preset`                                       |
| `bit`                       | `range`                                        |
| `autoclear`                 | `x-gena/auto-clear`                            |
| `gen.ext-codes`             | `x-gena/gen/ext-codes`                         |
| `alarm-level`               | `x-fesa/alarm-level`                           |

## memory-map.register-data.sub-reg

Converted to `field`.

| Gena                        | Cheby                                          |
| --------------------------- | ---------------------------------------------- |
| `description`               | `description`                                  |
| `comment`                   | `comment`                                      |
| `comment-encoding`          | only `PlainText` is allowed, *ignored*         |
| `name`                      | `name`                                         |
| `range`                     | `range`                                        |
| `sub-reg-preset-mask`       | `preset`                                       |
| `auto-clear-mask`           | `x-gena/auto-clear`                            |
| `gen.ext-codes`             | `x-gena/gen/ext-codes`                         |
| `gen.ignore`                | `x-gena/gen/ignore`                            |
| `unit`                      | *ignored*                                      |
| `read-conversion-factor`    | *ignored*                                      |
| `write-conversion-factor`   | *ignored*                                      |
| `constant-value`            | *ignored*                                      |

## memory-map.memory-data

Converted to `memory`, with a single `reg` child.

| Gena                        | Cheby                                          |
| --------------------------- | ---------------------------------------------- |
| `description`               | `description`                                  |
| `comment`                   | `comment`                                      |
| `comment-encoding`          | only `PlainText` is allowed, *ignored*         |
| `name`                      | `name`, `reg.name`                             |
| `access-mode`               | `reg.access`                                   |
| `address`                   | `address`                                      |
| `element-width`             | `reg.width` (widened to the bus width if smaller, with an error message) |
| `element-depth`             | `memsize`                                      |
| `gen.ignore`                | `x-gena/gen/ignore`                            |
| `persistence`               | `x-fesa/persistence` and `x-fesa/multiplexed`  |
| `note`                      | merged into `description`                      |

### memory-map.memory-data.memory-channel

Converted to `x-gena/memory-channel`, with the attributes:

* `name`
* `description`
* `acq-base-freq`
* `acq-width`
* `buffer-alignment`
* `channel-select-code`
* `ors-definition`
* `note`
* `comment`
* `comment-encoding`

### memory-map.memory-data.memory-channel.memory-buffer

Converted to `memory-buffer`, with the attributes:

* `name`
* `description`
* `buffer-type`
* `buffer-select-code`
* `read-conversion-factor`
* `write-conversion-factor`
* `unit`
* `bit-encoding`
* `note`
* `comment`
* `comment-encoding`

### memory-map.memory-data.memory-channel.memory-buffer.bit-field-data

Converted to `bit-field-data`, with the attributes:

* `name`
* `bit`
* `description`
* `comment`
* `comment-encoding`

## memory-map.area

Converted to `block`.

| Gena                        | Cheby                                          |
| --------------------------- | ---------------------------------------------- |
| `description`               | `description`                                  |
| `comment`                   | `comment`                                      |
| `comment-encoding`          | only `PlainText` is allowed, *ignored*         |
| `name`                      | `name`                                         |
| `address`                   | `address`                                      |
| `element-depth`             | `size`                                         |
| `is-reserved`               | `x-gena/reserved`                              |
| `note`                      | merged into `description`                      |
| `gen.ext-area`              | `x-gena/gen/ext-area`                          |
| `gen.no-creg-mux-dff`       | `x-gena/gen/no-creg-mux-dff`                   |
| `gen.no-reg-mux-dff`        | `x-gena/gen/no-reg-mux-dff`                    |
| `gen.no-mem-mux-dff`        | `x-gena/gen/no-mem-mux-dff`                    |
| `gen.ext-creg`              | *ignored*                                      |
| `persistence`               | *ignored*                                      |

## memory-map.submap

Converted to `submap`.

| Gena                        | Cheby                                          |
| --------------------------- | ---------------------------------------------- |
| `description`               | `description`                                  |
| `comment`                   | `comment`                                      |
| `comment-encoding`          | only `PlainText` is allowed, *ignored*         |
| `name`                      | `name`                                         |
| `address`                   | `address`                                      |
| `filename`                  | `filename` (replacing the extension with `.cheby`) |
| `gen.include` (no value)    | error                                          |
| `gen.include=ext`           | `include: False`                               |
| `gen.include=int`           | `include: True`                                |
| `gen.include=generate`      | `include: True`                                |
| no `gen.include`            | `include: False` (with a warning)              |
| `gen.no-hdl`                | `x-gena/gen/ignore`                            |
| `gen.no-creg-mux-dff`       | `x-gena/gen/no-creg-mux-dff`                   |
| `gen.no-reg-mux-dff`        | `x-gena/gen/no-reg-mux-dff`                    |
| `gen.no-mem-mux-dff`        | `x-gena/gen/no-mem-mux-dff`                    |
| `gen.generate`              | `x-gena/gen/generate`                          |
| `ro2wo`                     | `x-gena/ro2wo`                                 |
| `access-mode-flip`          | `x-gena/access-mode-flip`                      |

With the `-r` option of `gena2cheby` (and `-f`), the files of the submaps are
converted too.
