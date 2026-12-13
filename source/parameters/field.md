%---------------------------------------------------------------------------------------------------
(s:field.params)=
## FieldP: Electromagnetic Field Parameters

The `FieldP` parameter group describes the electromagnetic field of a lattice element in cases
where the longitudinally uniform, hard edge fields of the
[`MagneticMultipoleP`](#s:mag.mult.params), [`ElectricMultipoleP`](#s:elec.mult.params),
[`SolenoidP`](#s:solenoid.params), and [`RFP`](#s:rf.params) parameter groups are not sufficient.
Typical cases are a magnet whose measured three dimensional field has been tabulated on a grid,
and an element where the variation of the field along the longitudinal direction must be
represented.

`FieldP` has a single component, `fields`, whose value is a list of **field sources**:
```{code} yaml
FieldP:
  fields:
    - field:
        ...             # Components of the first field source.
    - field:
        ...             # Components of the second field source.
```
A list is used since an element may have more than one field source and since a given
[parameter group may only appear once](#s:param.groups) in an element.
Examples where multiple sources are needed are an RF cavity represented by several modes and a
magnet represented by a measured field along with a separately powered correction coil.

%---------------------------------------------------------------------------------------------------
(s:field.common)=
### Components Common to all Field Sources

Independent of the setting of `representation`, every `field` in the `fields` list has the
following components:
```{code} yaml
representation: null                  # [enum] How the field is represented. Must be set.
anchor: CENTER                        # [enum] Element point the field is positioned with respect to.
r_origin: [0, 0, 0]                   # [m] Vector from the anchor point to the field origin.
field_geometry: FOLLOWS_REF_GEOMETRY  # [enum] Coordinates the field is expressed in.
BodyShiftP: null                      # [struct] Orientation of the field source.
field_scale: 1                        # [-] Scale factor applied to the field.
master_parameter: null                # [string] Element parameter that scales the field.
master_value: null                    # [real] Value of `master_parameter` the field corresponds to.
frequency: null                       # [Hz] Frequency of an oscillating field.
harmonic: null                        # [int] Harmonic of the RF frequency.
phase: 0                              # [rad] Phase offset of an oscillating field.
is_on: true                           # [logical] Turns this field source on or off.
```
%
- **representation**

  The `representation` component selects how a given source is represented. The possible settings are:
  ```{code} yaml
  GRID                  # Field tabulated on a grid of points.
  CYLINDRICAL_HARMONIC  # Expansion in cylindrical harmonic modes.
  ```

  ```{note}
  Additional settings of `representation` are expected to be added to the standard.
  See the [Field Representations Not Yet in the Standard](#s:field.future) section.
  ```
%
- **anchor**

  The `anchor` component selects the point of the element that the field source is positioned
with respect to. Possible settings are:
  ```{code} yaml
  ENTRANCE          # Origin of the entrance coordinate frame.
  CENTER            # Default. Center of the element on the reference curve.
  EXIT              # Origin of the exit coordinate frame.
  ```
The entrance and exit coordinate frames are discussed in the
[Element Entrance and Exit Coordinates](#s:ent.exi) section. All three points lie on the
{math}`x = y = 0` curve of the element body coordinates.
%
- **r_origin**

  The `r_origin` component is the vector from the `anchor` point to the origin of the field
source, expressed in [element body coordinates](#s:coords).
Like all position vectors in PALS, `r_origin` is Cartesian. This is true even when the field
itself is expressed in a non-Cartesian geometry.
%
- **field_geometry**

  The `field_geometry` component selects the coordinate system that the field of the source is
expressed in. The possible settings are the same as for the
[`multipole_geometry`](#s:bend.params) component of `BendP`:
  ```{code} yaml
  FOLLOWS_REF_GEOMETRY  # Default. Use geometry equivalent to the setting of `ref_geometry`.
  VERTICALLY_PURE       # Vertically pure multipoles with arc geometry.
  HORIZONTALLY_PURE     # Horizontally pure multipoles with arc geometry.
  CHORD                 # Z-axis along the chord connecting the entrance origin point to the exit origin point.
  ENTRANCE_COORDS       # Rectangular coordinates commensurate with the entrance coordinates.
  EXIT_COORDS           # Rectangular coordinates commensurate with the exit coordinates.
  ```
For an element whose reference curve is a straight line, all settings are equivalent and
`field_geometry` may be ignored. For a [`Bend`](#s:bend) with `ref_geometry` set to `ARC`, a
setting of `FOLLOWS_REF_GEOMETRY` means that the longitudinal axis of the field source follows
the reference arc. This differs from `multipole_geometry`, for which `FOLLOWS_REF_GEOMETRY` in such
a bend is equivalent to `VERTICALLY_PURE`.

  With the `CHORD`, `ENTRANCE_COORDS`, and `EXIT_COORDS` settings, the longitudinal axis of the
field source is the straight line through the origin of the field source, that is through the
point located by `anchor` and `r_origin`, in the direction of the chord, of the {math}`z` axis of
the entrance coordinates, or of the {math}`z` axis of the exit coordinates respectively. For
example, with `CHORD` the axis is the chord itself when `anchor` is `ENTRANCE` or `EXIT` and
`r_origin` is zero, and is parallel to the chord and displaced from it by the sagitta when
`anchor` is `CENTER` and `r_origin` is zero.

  The `VERTICALLY_PURE` and `HORIZONTALLY_PURE` settings characterize a multipole expansion and
are not applicable to a field tabulated on a grid. It is an error to use either setting with
`representation` set to `GRID`.
%
- **BodyShiftP**

  A field source may be given a [`BodyShiftP`](#s:bodyshift.params) parameter group to orient the
source with respect to its nominal position. The components have the same meaning as when
`BodyShiftP` is applied to an element except that the shift is measured with respect to the
origin of the field source, that is with respect to the point located by `anchor` and `r_origin`,
and not with respect to the center of the element.

  A `BodyShiftP` group applied to the element as a whole moves the element body and hence moves
all of the element's field sources along with it. A `BodyShiftP` group applied to a field source
moves that source alone and can be used to represent, for example, a coil that is misaligned
within its yoke.
%
- **field_scale**

  The `field_scale` component is a dimensionless factor that multiplies the field of the source.
%
- **master_parameter**, **master_value**

  The `master_parameter` component names the element parameter that sets the strength of the field
source. The `master_value` component gives the value of that parameter which corresponds to the
field as tabulated or as given by the expansion coefficients. The field of the source is scaled by
the ratio of the two:
  ```{math}
  :label: fieldmaster
  \text{field} = \text{field\_scale} \cdot
    \frac{\text{value of master\_parameter}}{\text{master\_value}} \cdot \text{tabulated field}
  ```
With `master_parameter` set, a simulation program that changes the value of the named parameter
will scale the field of the source accordingly. This makes it possible to vary the strength of a
magnet that is represented by a measured field without modifying the field data.

  If `master_parameter` is set, `master_value` must be set as well and must be nonzero.
If `master_parameter` is not set, the field of the source is `field_scale` times the tabulated
field and is independent of the element's other parameters.

  Setting `master_parameter` scales the field of the source and nothing else. It does not change
what the element's other parameter groups contribute. See the
[Field Superposition](#s:field.superposition) section.
%
- **frequency**, **harmonic**

  The frequency at which the field of the source oscillates may be set using either `frequency` or
`harmonic` but not both. The `frequency` component gives the frequency directly. The `harmonic`
component gives the frequency in terms of the [`RFP`](#s:rf.params) `frequency` of the element:
  ```{code} yaml
  frequency = harmonic * RFP.frequency
  ```
The field is static if neither `frequency` nor `harmonic` is set, which is the default, or if the
one that is set is zero. The field of a static source must be real.

  A nonzero `harmonic` requires the element to have an `RFP` parameter group with the RF
frequency set. It is an error if this is not the case. There is no such requirement when
`frequency` is used, so `frequency` can be used with an element that does not have an `RFP` group,
such as an [`ACKicker`](#s:ackicker), or for a cavity mode whose frequency is not a harmonic of the
RF frequency.
%
- **phase**

  The `phase` component is the phase offset of an oscillating field. With {math}`f` being the
frequency of the source, the field at time {math}`t` is
  ```{math}
  :label: fieldosc
  {\bf F}({\bf r}, t) = \text{Re} \left[ \widehat{\bf F}({\bf r}) \,
    e^{i (2 \pi \, f \, t \, + \, \text{phase} \, + \, \phi_{RF})} \right]
  ```
where {math}`\widehat{\bf F}` is the complex field of the source and {math}`\phi_{RF}` is the value
at {math}`t = 0` of the RF phase `phase_RF` of the element as defined in the [`RFP`](#s:rf.params)
section. If the element does not have an `RFP` group, {math}`\phi_{RF}` is zero. The `phase`
component of the field source is thus an offset added to the phase of the element as a whole, so
that the relative phase of several sources of one cavity is preserved when the cavity phase is
changed.
%
- **is_on**

  The `is_on` component turns the individual field source on or off. When off, the source
contributes no field. This is independent of the element's own
[`is_on`](#s:non.params) parameter, which turns off all of the fields of the element.

%---------------------------------------------------------------------------------------------------
(s:field.superposition)=
### Field Superposition

The total field of an element at a given point and time is the sum of:

1. The fields of all entries in the `FieldP` `fields` list whose `is_on` is `true`, and
2. The fields given by the element's other parameter groups, that is by
   [`MagneticMultipoleP`](#s:mag.mult.params), [`ElectricMultipoleP`](#s:elec.mult.params),
   [`SolenoidP`](#s:solenoid.params), and [`RFP`](#s:rf.params).

A field source never removes a field that the element's other parameter groups give. In
particular, a parameter named by the `master_parameter` component of a field source scales that
source as in Eq. [](#fieldmaster) and otherwise contributes exactly as it would if the source
were not present. Whether the field of a parameter that is also represented by a field source
should be counted is a question for the lattice designer, who answers it by what is put in the
file, in the same way as for the normalized and length integrated multipole components of
[`MagneticMultipoleP`](#s:mag.mult.params).

If the element's `is_on` parameter is `false`, all of the fields of the element are zero
irrespective of the settings of the individual field sources.

Elements may overlap longitudinally, either through a [`UnionEle`](#s:unionele) element or
through the [`placement`](#s:placement) or [`superposition`](#s:superposition) constructs.
Where elements overlap, the total field is the sum of the fields of the overlapping elements.

%---------------------------------------------------------------------------------------------------
(s:field.grid)=
### GRID: Field Tabulated on a Grid

With `representation` set to `GRID`, the field is given by its values at the points of a
regularly spaced grid. The recommended way to supply the data is to reference an external
[openPMD](https://github.com/openPMD/openPMD-standard) file:
```{code} yaml
FieldP:
  fields:
    - field:
        representation: GRID
        file: "q01w-field.h5"           # [string] File holding the field data.
        path: "/ExternalFieldMesh/01/"  # [string] Path to the field group within the file.
```
The `file` component names a file holding an external field mesh group as defined by the
openPMD [BeamPhysics extension](#s:field.openpmd). The `path` component gives the path of the
group within that file. As with [included files](#s:includefiles), a relative `file` path is
interpreted relative to the location of the file that contains the `file` component.

Field data is kept in a separate file, and not in the PALS file itself, since the data for a
single magnet is commonly many megabytes in size. Keeping the data external also means that a
field shared by many elements is stored once.

Alternatively, and primarily for small grids such as those used in examples and in test suites,
the data may be given inline:
```{code} yaml
    - field:
        representation: GRID
        grid_geometry: RECTANGULAR      # [enum] Geometry of the grid.
        grid_size: [3, 3, 11]           # [int] Number of points along each axis.
        grid_lower_bound: [1, 1, 1]     # [int] Index of the first point along each axis.
        grid_spacing: [0.01, 0.01, 0.05]  # [m] Spacing between grid points.
        axis_labels: [x, y, z]          # [list] Names of the grid axes.
        magnetic_field: ...             # [list] [T] Field at the grid points.
        electric_field: ...             # [list] [V/m] Field at the grid points.
```
%
- **grid_geometry**

  Possible settings are:
  ```{code} yaml
  RECTANGULAR       # Default. Field given as a function of (x, y, z).
  CYLINDRICAL       # Field given as a function of (r, theta, z).
  ```
With `CYLINDRICAL`, the components of `grid_spacing` have units of `[m]`, `[rad]`, and `[m]`.
A `grid_size` of one in the `theta` direction signifies a field that is independent of `theta`.
%
- **axis_labels**

  The `axis_labels` component gives the names of the grid axes ordered from the outermost to the
innermost index of the `magnetic_field` and `electric_field` data. The default is `[x, y, z]` for
`RECTANGULAR` geometry and `[r, theta, z]` for `CYLINDRICAL` geometry.
%
- **magnetic_field**, **electric_field**

  These components give the field at the grid points. The data is nested lists, with the
outermost list running over the first axis of `axis_labels` and the innermost entry being the
three field components at a point. The components are
{math}`(B_x, B_y, B_z)` or {math}`(B_r, B_\theta, B_z)` for `magnetic_field`, and
{math}`(E_x, E_y, E_z)` or {math}`(E_r, E_\theta, E_z)` for `electric_field`, according to the
setting of `grid_geometry`. A component that is not present is zero everywhere.
Where the field is oscillating, each field component is a two element list `[re, im]` giving the
real and imaginary parts of the complex field of Eq. [](#fieldosc).

The field components of a grid are expressed in the coordinate system of the grid itself, that is
in {math}`(x, y, z)` for `RECTANGULAR` geometry and in {math}`(r, \theta, z)` for `CYLINDRICAL`
geometry. That coordinate system is positioned by `anchor`, `r_origin`, and any `BodyShiftP`
group of the source, and its longitudinal axis is set by `field_geometry`.

The values on the grid are the field at the grid points and are not averages over a cell.
How the field is evaluated away from the grid points is not part of this standard. Interpolation
is an algorithmic choice and a program specific setting for it belongs in
[`TrackingP`](#s:tracking.params).

%---------------------------------------------------------------------------------------------------
(s:field.cylindrical)=
### CYLINDRICAL_HARMONIC: Expansion in Cylindrical Harmonic Modes

With `representation` set to `CYLINDRICAL_HARMONIC`, the field is given as a sum of modes, each
mode being a solution of Maxwell's equations in a source free region that is regular on the
reference curve. This is the natural representation of an RF cavity, whose field is commonly
computed as a set of modes in the first place, and it is also an efficient representation of a
periodic magnetic field such as that of a [`Wiggler`](#s:wiggler).

This representation can describe a general source free field, apart from the exceptions noted
below, and unlike the [`GRID`](#s:field.grid) representation the field satisfies Maxwell's
equations throughout the interval in which it is defined and the data is small.

%---------------------------------------------------------------------------------------------------
(s:field.cylindrical.expansion)=
#### The Expansion

Write {math}`\omega` for the angular frequency of the field, which is {math}`2 \pi` times the
frequency of the field source as set by its [`frequency` or `harmonic`](#s:field.common) component,
with {math}`\omega = 0` for a static field. Any field in a source free region, apart from the
exceptions noted below, can be written as the sum of two families of modes, each family derived
from a scalar function that satisfies the Helmholtz equation
```{math}
:label: cylhelm
\nabla^2 \psi + \frac{\omega^2}{c^2} \, \psi = 0
```
The two families are:
```{math}
:label: cylfamilies
\begin{aligned}
\text{E family:} \quad
  \widehat{\bf E} &= \nabla \! \left( \frac{\partial \psi}{\partial z} \right)
    + \frac{\omega^2}{c^2} \, \psi \, {\bf \hat z}, &
  \widehat{\bf B} &= \frac{i \, \omega}{c^2} \, \nabla \psi \times {\bf \hat z} \\
\text{B family:} \quad
  \widehat{\bf B} &= \nabla \! \left( \frac{\partial \chi}{\partial z} \right)
    + \frac{\omega^2}{c^2} \, \chi \, {\bf \hat z}, &
  \widehat{\bf E} &= -i \, \omega \, \nabla \chi \times {\bf \hat z}
\end{aligned}
```
where {math}`\widehat{\bf E}` and {math}`\widehat{\bf B}` are the complex fields of
Eq. [](#fieldosc). The E family has {math}`\widehat B_z = 0` and the B family has
{math}`\widehat E_z = 0`, so the two families are the transverse magnetic and transverse electric
modes of the usual waveguide terminology. For a static field, {math}`\omega = 0`, the E family
reduces to an electrostatic field and the B family to a magnetostatic field, and a static
magnetic field described by the B family may equivalently be described by the scalar potential
{math}`V = -\partial \chi / \partial z`.

Each of {math}`\psi` and {math}`\chi` is expanded in modes labeled by an azimuthal index
{math}`m` and a longitudinal Fourier index {math}`n`:
```{math}
:label: cylmodes
\psi(r, \theta, z) = \sum_{m} \sum_{n} e_{m,n} \,
   I_m(\kappa_n \, r) \, e^{i (m \theta + k_n z)}
```
and likewise for {math}`\chi` with coefficients {math}`b_{m,n}`, where
```{math}
:label: cylwave
k_n = \frac{2 \pi \, n}{L}, \qquad
\kappa_n = \sqrt{k_n^2 - \frac{\omega^2}{c^2}}
```
{math}`L` is the period of the expansion, given by the `z_period` component, and {math}`I_m` is
the modified Bessel function of the first kind. Where {math}`\kappa_n^2` is negative,
{math}`\kappa_n` is imaginary and
{math}`I_m(\kappa_n r) = i^m J_m(|\kappa_n| \, r)` with {math}`J_m` the ordinary Bessel function
of the first kind. The indices {math}`m` and {math}`n` both range over the integers, positive,
negative, and zero, and only the modes with nonzero coefficients need be given. Since
{math}`I_{-m} = I_m`, a negative {math}`m` differs from the corresponding positive {math}`m` only
in the sense of the {math}`\theta` dependence. Both signs are needed to describe a field with a
{math}`\cos m\theta` or {math}`\sin m\theta` dependence that does not rotate in time, and
they are needed for a static field to be real.

The field of a single mode follows from Eqs. [](#cylfamilies) and [](#cylmodes) by substituting
```{math}
\frac{\partial}{\partial r} \to \kappa_n I_m'(\kappa_n r), \qquad
\frac{\partial}{\partial \theta} \to i \, m, \qquad
\frac{\partial}{\partial z} \to i \, k_n
```
For the E family this gives
```{math}
:label: cylefield
\begin{aligned}
\widehat E_r &= i \, k_n \, \kappa_n \, e_{m,n} \, I_m'(\kappa_n r) \, e^{i(m\theta + k_n z)} &
\widehat B_r &= -\frac{\omega \, m}{c^2 \, r} \, e_{m,n} \, I_m(\kappa_n r) \, e^{i(m\theta + k_n z)} \\
\widehat E_\theta &= -\frac{k_n \, m}{r} \, e_{m,n} \, I_m(\kappa_n r) \, e^{i(m\theta + k_n z)} &
\widehat B_\theta &= -\frac{i \, \omega \, \kappa_n}{c^2} \, e_{m,n} \, I_m'(\kappa_n r) \, e^{i(m\theta + k_n z)} \\
\widehat E_z &= -\kappa_n^2 \, e_{m,n} \, I_m(\kappa_n r) \, e^{i(m\theta + k_n z)} &
\widehat B_z &= 0
\end{aligned}
```
and the B family field is obtained from Eq. [](#cylefield) by the substitutions
{math}`\widehat{\bf E} \to \widehat{\bf B}`,
{math}`\widehat{\bf B} \to -\widehat{\bf E} / c^2`, and
{math}`e_{m,n} \to b_{m,n}`.

The expansion cannot represent a mode with {math}`\kappa_n = 0`, that is with
{math}`k_n = \omega / c`, since with {math}`\kappa_n = 0` Eq. [](#cylefield) gives a zero field.
A source free field with {math}`k_n = \omega / c` is a transverse electromagnetic field, which
neither family includes. It is an error for a mode with nonzero coefficient to have
{math}`k_n = \omega / c`. There are two consequences:
- For a field at a nonzero frequency {math}`\omega`, the period {math}`L` must not be an integer
multiple of the free space wavelength {math}`2 \pi c / \omega`. Since {math}`L` can be chosen
freely, this is easily avoided.
- For a static field, {math}`\omega = 0`, the mode {math}`n = 0` has {math}`\kappa_0 = 0` and is
excluded. A static field described by this representation therefore has zero average over the
period {math}`L`. A static field with a nonzero average, such as the uniform part of the field of
a solenoid, is described with the [`GENERALIZED_GRADIENT`](#s:field.future) representation or by
the element's other parameter groups.

For the {math}`m = 0` modes of the E family, Eq. [](#cylefield) gives the longitudinal electric
field on the reference curve as
```{math}
:label: cylonaxis
\widehat E_z(0, 0, z) = -\sum_n \kappa_n^2 \, e_{0,n} \, e^{i k_n z}
```
so that {math}`-\kappa_n^2 \, e_{0,n}` are the Fourier coefficients of the accelerating field on
the reference curve. This is the usual way of calibrating the coefficients of an accelerating
cavity.

The expansion is periodic in {math}`z` with period {math}`L`. For an element whose field is not
periodic, such as a single cavity, {math}`L` must be taken large enough that the field has fallen
to a negligible value at the ends of the period, or, for a cavity closed by conducting walls at
its ends, may be the distance between the walls as in the example below. For an element whose
field is periodic, such as a wiggler, {math}`L` is the period of the field itself.

The coefficients {math}`e_{m,n}` have units of `[V m]` and the coefficients {math}`b_{m,n}` have
units of `[T m^2]`, which are the units that make {math}`\widehat{\bf E}` come out in `[V/m]` and
{math}`\widehat{\bf B}` in `[T]`.

Eqs. [](#cylhelm) through [](#cylonaxis) hold in straight, cylindrical coordinates and do not
satisfy Maxwell's equations in the curvilinear coordinates of a curved reference curve.
For an element whose reference curve is curved, the [`field_geometry`](#s:field.common) component
of a `CYLINDRICAL_HARMONIC` source must therefore be set to `CHORD`, `ENTRANCE_COORDS`, or
`EXIT_COORDS`. The axis of the expansion, {math}`r = 0`, is then the straight longitudinal axis
of the field source, which passes through the origin of the field source in the direction that
the setting selects. A cylindrical harmonic expansion in curvilinear coordinates is not part of
this standard.

%---------------------------------------------------------------------------------------------------
(s:field.cylindrical.components)=
#### Components

The components of a `CYLINDRICAL_HARMONIC` source, in addition to the
[components common to all field sources](#s:field.common), are:
```{code} yaml
z_period: null        # [m] Period L of the expansion. Must be set.
z0: 0                 # [m] Position of the start of the period from the field origin.
modes: null           # [list] The modes of the expansion. Must be set.
```
The `z0` component gives the longitudinal position, measured from the origin of the field source,
of the {math}`z = 0` point of Eq. [](#cylmodes). The field of the source is taken to be zero
outside the interval from `z0` to `z0` + `z_period`, so that the periodicity of the expansion is
not mistaken for a field that extends beyond the element.

Each entry of the `modes` list is one azimuthal mode:
```{code} yaml
modes:
  - m: 0              # [int] Azimuthal index. Must be set.
    family: null      # [enum] E or B. Must be set.
    coefficients:     # [list] Fourier index and complex coefficient of each term.
      - [1, 1.3e6, 0]
      - [2, -2.7e5, 4.1e4]
```
The `family` component selects which of the two families of Eq. [](#cylfamilies) the mode belongs
to:
```{code} yaml
E      # Transverse magnetic. The field derives from psi of Eq. (cylfamilies).
B      # Transverse electric. The field derives from chi of Eq. (cylfamilies).
```
Each entry of `coefficients` is a three element list giving the Fourier index {math}`n` and the
real and imaginary parts of {math}`e_{m,n}` or {math}`b_{m,n}`. For a static source, the field must
be real, which requires
{math}`e_{-m,-n} = e_{m,n}^*` and {math}`b_{-m,-n} = b_{m,n}^*`.

Example of a 1.3 GHz standing wave cavity closed by conducting walls at its ends, whose
longitudinal field on the reference curve is {math}`E_0 \cos(k_4 z)` with
{math}`k_4 = 8 \pi` m{sup}`-1`:
```{code} yaml
rf1:
  kind: RFCavity
  length: 1.0
  RFP:
    frequency: 1.3e9
    voltage: 2.5e6
    phase: 0
  FieldP:
    fields:
      - field:
          representation: CYLINDRICAL_HARMONIC
          anchor: CENTER
          harmonic: 1
          master_parameter: RFP.voltage
          master_value: 2.5e6
          z_period: 1.0
          z0: -0.5
          modes:
            - m: 0
              family: E
              coefficients:
                - [4, 2.635e4, 0]
                - [-4, 2.635e4, 0]
```
Here {math}`\kappa_4^2 = k_4^2 - \omega^2/c^2 = -110.7` m{sup}`-2`, so that by
Eq. [](#cylonaxis) the two coefficients {math}`e_{0,\pm 4} = -E_0 / (2 \kappa_4^2)` give
{math}`E_0 = 5.83` MV/m. This is the field for which the energy gain of a particle moving at the
speed of light, at the optimum phase, is the 2.5 MV of `master_value`. The radial electric field
is proportional to {math}`\sin(k_4 z)` and so vanishes at the end walls, as a conducting wall
requires. The field is that of the {math}`\text{TM}_{018}` mode of a pillbox cavity of length
1 m and radius 22.9 cm, the radius at which {math}`E_z` vanishes.

%---------------------------------------------------------------------------------------------------
(s:field.openpmd)=
### Correspondence with the openPMD BeamPhysics Extension

External field meshes are also described by the
[BeamPhysics extension](https://github.com/openPMD/openPMD-standard/blob/upcoming-2.0.0/EXT_BeamPhysics.md)
of the openPMD standard. A PALS `GRID` field source and an openPMD external field mesh group
describe the same thing and the components correspond as follows:

```{list-table} Correspondence between PALS and openPMD field mesh components
:width: 100%
:header-rows: 1

* - PALS
  - openPMD
  - Notes
* - `anchor`
  - `eleAnchorPt`
  - `ENTRANCE`, `CENTER`, `EXIT` correspond to `beginning`, `center`, `end`.
* - `r_origin`
  - `gridOriginOffset`
  - Cartesian in both standards.
* - `field_geometry`
  - `gridCurvatureRadius`
  - Not equivalent. See point 2 below.
* - `field_scale`
  - `fieldScale`
  - Dimensionless in both standards.
* - `frequency`
  - `harmonic`, `fundamentalFrequency`
  - `frequency` is the product of the two openPMD attributes. See point 3 below.
* - `harmonic`
  - `harmonic`
  - Zero signifies a static field in both standards.
* - `phase`
  - `RFphase`
  - Different units and sign convention. See point 3 below.
* - `grid_geometry`
  - `gridGeometry`
  - `RECTANGULAR` and `CYLINDRICAL` correspond to `rectangular` and `cylindrical`.
* - `grid_size`
  - `gridSize`
  - Direct correspondence.
* - `grid_lower_bound`
  - `gridLowerBound`
  - Direct correspondence.
* - `grid_spacing`
  - `gridSpacing`
  - Direct correspondence.
* - `axis_labels`
  - `axisLabels`
  - openPMD orders the labels according to the data order of the file.
* - `magnetic_field`
  - `magneticField`
  - Complex valued in both standards.
* - `electric_field`
  - `electricField`
  - Complex valued in both standards.
* - `master_parameter`, `master_value`
  - None
  - No openPMD equivalent.
```

The openPMD extension leaves several points open that PALS must settle in order for field data to
be exchanged unambiguously:

1. **Units.** The openPMD extension does not give units for the field values, the grid spacing, or
   the frequency. PALS uses the units of the [Units](#s:units) section throughout, that is Tesla,
   Volts/m, meters, and Hz. Field data in an openPMD file is expected to carry the `unitSI` and
   `unitDimension` attributes of the core openPMD standard, and these must be consistent with the
   PALS units.

2. **The coordinate system of the field vectors.** The openPMD extension does not state whether
   the field components of a mesh are expressed in a curvilinear or in a Cartesian frame. In PALS
   the components are expressed in the coordinate system of the grid, which is positioned by
   `anchor`, `r_origin`, and `BodyShiftP` and whose longitudinal axis is set by `field_geometry`.
   The openPMD `gridCurvatureRadius` attribute covers the case of a grid curved in the
   {math}`(x, z)` plane only. A PALS `field_geometry` of `FOLLOWS_REF_GEOMETRY` in a `Bend` whose
   `ref_geometry` is `ARC` corresponds to a `gridCurvatureRadius` equal to the
   [`radius_ref`](#s:bend.params) of the bend, and all other settings of `field_geometry`
   correspond to a `gridCurvatureRadius` of zero.

3. **Phase and frequency.** The openPMD extension does not state how the oscillation frequency is
   related to the `harmonic` and `fundamentalFrequency` attributes. PALS takes it to be the product
   of the two. In a PALS field source, this product is the value of `frequency`. Alternatively,
   the PALS `harmonic` is equal to the openPMD `harmonic` if `fundamentalFrequency` is equal to the
   `RFP` `frequency` of the element.

   The two standards use different conventions for the phase of an oscillating field. openPMD
   takes the physical field to be the real part of
   {math}`\widehat{\bf F} \, e^{-2 \pi i (f t + \text{RFphase})}` with `RFphase` in units of
   {math}`2\pi`, while PALS uses Eq. [](#fieldosc) with `phase` in radians. The same physical
   field is therefore obtained by taking the complex conjugate of the field data and setting
   ```{code} yaml
   phase = 2*pi*RFphase - phi_RF
   ```
   where `phi_RF` is the {math}`\phi_{RF}` of Eq. [](#fieldosc). Writing data in the other direction
   reverses both steps. Note that a field read from an openPMD file without conjugating the data
   will have the wrong sign of its imaginary part, and hence the wrong sign of time dependence,
   while remaining correct at the phase where the field is purely real.

4. **Point samples.** The openPMD extension does not state whether the tabulated values are field
   values at the grid points or averages over a cell. In PALS they are the values at the points.

The openPMD extension describes field data on a grid only. The field representations that PALS
expects to add, listed in the next section, have no openPMD equivalent at present.

%---------------------------------------------------------------------------------------------------
(s:field.future)=
### Field Representations Not Yet in the Standard

The `GRID` representation is the most general way to describe a field but it is also the most
expensive to use and it does not by itself satisfy Maxwell's equations away from the grid points.
The following settings of `representation` are under discussion and are expected to be added:

```{code} yaml
GENERALIZED_GRADIENT  # Multipole coefficients as functions of the longitudinal position.
```

%---------------------------------------------------------------------------------------------------
(s:field.sharing)=
### Sharing a Field Description

A field description is commonly shared by many elements. For example, all magnets of a given type
in a storage ring are typically represented by the same measured field. Since `FieldP` is a
parameter group, it can be [named and inherited](#s:inherit.params) like any other:
```{code} yaml
- q_field:
    kind: FieldP
    fields:
      - field:
          representation: GRID
          file: "cesr-quad-field.h5"
          path: "/ExternalFieldMesh/"
          master_parameter: MagneticMultipoleP.Kn1
          master_value: 1.0

- q01w:
    kind: Quadrupole
    length: 0.6
    MagneticMultipoleP:
      Kn1: 0.37
    FieldP:
      inherit: q_field

- q02w:
    kind: Quadrupole
    length: 0.6
    MagneticMultipoleP:
      Kn1: -0.41
    FieldP:
      inherit: q_field
```
Here both quadrupoles use the same field data, scaled by their own `Kn1`.
