(s:multiwire.params)=
## MultiWireP: Multi-Wire Parameters

The `MultiWireP` parameter group describes a multi-wire profile monitor, also called a harp. A
harp is a fixed grid of thin wires that intercepts a particle beam to measure, in a single shot,
one-dimensional projections of the beam's transverse distribution.
The components of this group and their defaults are:
```{code} yaml
MultiWireP:
  n_wires_x: 0        # [integer] Number of wires that measure the horizontal profile.
  n_wires_y: 0        # [integer] Number of wires that measure the vertical profile.
  wire_spacing_x: 0   # [m] Spacing between the wires that measure the horizontal profile.
  wire_spacing_y: 0   # [m] Spacing between the wires that measure the vertical profile.
  wire_diameter: 0    # [m] Diameter of each wire.
  mirror_x: false     # [logical] Is the horizontal wire ordering reversed?
  mirror_y: false     # [logical] Is the vertical wire ordering reversed?
```

All parameters are in the transverse plane of the element's [body coordinates](#s:coords).
The wires that measure the horizontal profile are parallel to the {math}`y`-axis and are spaced
`wire_spacing_x` apart, center to center, along the {math}`x`-axis. The wires that measure the
vertical profile are parallel to the {math}`x`-axis and are spaced `wire_spacing_y` apart along
the {math}`y`-axis. Each set of wires is centered on the {math}`x = y = 0` axis. A harp that
measures only one profile has zero wires in the other set. A harp whose wires are rotated in the
transverse plane can be described using the `z_rot` parameter of
[`BodyShiftP`](#s:bodyshift.params).

Wires are numbered starting from one within each set.
If `mirror_x` is `false`, the index of the horizontal profile wires increases in the {math}`+x`
direction. If `mirror_x` is `true`, the index increases in the {math}`-x` direction. `mirror_y`
does the same for the vertical profile wires and the {math}`y`-axis. These parameters let a
simulated profile be compared wire by wire with a measured one.

The parameters must satisfy the following constraints:
- `n_wires_x` and `n_wires_y` must be nonnegative. If both are zero, the element has no wires
  and measures nothing. This is not an error.
- If `n_wires_x` is greater than one, `wire_spacing_x` must be positive. If `n_wires_x` is zero
  or one, `wire_spacing_x` is not used. The same holds for `n_wires_y` and `wire_spacing_y`.
- `wire_diameter` must be nonnegative. A zero diameter describes an idealized wire of negligible
  thickness. In each set that has more than one wire, `wire_diameter` must be less than the wire
  spacing of that set, so that the wires do not overlap.
