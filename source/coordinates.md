(c:coords)=
# Coordinates

%---------------------------------------------------------------------------------------------------
(s:coords.version)=
## Version

**Coordinates, version 1.0.0**

The coordinate systems and transformations in this chapter are versioned separately from the
rest of PALS, so that other standards, such as the
[BeamPhysics extension](https://github.com/openPMD/openPMD-standard/blob/upcoming-2.0.0/EXT_BeamPhysics.md)
of openPMD, can refer to a fixed version of them. Each version is tagged in the PALS repository as
`coordinates-vMAJOR.MINOR.PATCH`, for example `coordinates-v1.0.0`. A reference to this chapter
from outside PALS **should** name the version or the tag.

Versions follow [Semantic Versioning 2.0.0](https://semver.org): `MAJOR` is raised when a
coordinate system, coordinate or transformation is removed or its definition changes; `MINOR` when
one is added; `PATCH` for changes to wording only.

Changes:

- 1.0.0: First version.

%---------------------------------------------------------------------------------------------------
%---------------------------------------------------------------------------------------------------
(s:phase.space)=
## Phase Space Coordinate Systems

PALS defines four different phase space coordinate systems which can be used for describing things
like initial particle coordinates and as the basis coordinates for Taylor maps. 
PALS defines phase space coordinates using kinetic momenta instead of canonical momenta
to avoid the complication of having
to deal with the vector potential (remember that the vector potential is not unique). 
Only in a field free region will the kinetic momenta be canonical.

Which phase space coordinates are used in a lattice is determined by the setting of the `phase_space_coordinates`
[option](#s:palsroot).
```{code} yaml
PALS:
  phase_space_coordinates: [enum]
```
Possible settings are:
* `ANGLE_AND_ENERGY`
* `ANGLE_AND_MOMENTUM`
* `KINETIC_AND_ENERGY`
* `KINETIC_AND_MOMENTUM`: default

In the PALS documentation, phase space coordinates are labeled `(x, px, y, py, z, pz)`.
In all cases, `x` and `y` have their natural meaning.

For `ANGLE_AND_ENERGY` and `ANGLE_AND_MOMENTUM` coordinate systems, `px` and `py` are defined to be
{math}`dx/ds = P_x/P_s` and {math}`dy/ds = P_y/P_s` where {math}`(P_x, P_y, P_s)` are the
momenta along the {math}`(x, y, s)` coordinate axes. 
For the other two coordinate systems, `KINETIC_AND_ENERGY` and `KINETIC_AND_MOMENTUM`,
`px` and `py` are defined to be {math}`P_x/P_0` and {math}`P_y/P_0` where {math}`P_0` is
the reference momentum.

For `ANGLE_AND_ENERGY` and `KINETIC_AND_ENERGY` coordinates, the `z` coordinate is defined
to be {math}`-c \Delta t` where {math}`\Delta t` is the time the particle is at the evaluation 
point relative to the reference time. `pz` is defined to be {math}`\Delta E/P_0 c` 
where {math}`\Delta E` is the particle energy relative to the reference energy. 
For the other two coordinate systems, `ANGLE_AND_MOMENTUM` and `KINETIC_AND_MOMENTUM`,
the `z` coordinate is defined to be 
{math}`-c \beta \, \Delta t` where {math}`\beta` is the particle's normalized velocity {math}`v/c`. 
The `pz` coordinate is {math}`\Delta P/P_0` where {math}`\Delta P` is the
particle momentum relative to the reference momentum.

%---------------------------------------------------------------------------------------------------
(s:spin)=
## Spin Transport

Spin transport is described using a quaternion rotation representation using 
the notation {math}`(S_{q1}, S_{qx}, S_{qy}, S_{qz})`. 

%---------------------------------------------------------------------------------------------------
(s:coords)=
## Coordinate Systems Used to Describe a Machine

```{figure} figures/coordinates.svg
:width: 70%
:name: f:coords

The coordinate systems to describe a machine: The `floor` rectangular (Cartesian) coordinate system
is independent of the accelerator.  The `branch` curvilinear coordinate system follows the bends
of the accelerator. The `branch reference curve` is the {math}`x = y = 0` curve of the curvilinear coordinate
system. Each lattice element has `element body` coordinates which, if the element has no
alignment shifts (not "misaligned"), is the same as the `branch` coordinates.
```

%---------------------------------------------------------------------------------------------------

PALS uses three coordinate systems to describe a machine as illustrated in the figure above. 
First, the `floor` coordinates are rectangular coordinates independent of the accelerator.
The position of the accelerator itself as well as external objects like the building the
accelerator is in  may be described using `floor` coordinates.

It is inconvenient to describe the position of lattice elements and the position of a 
particle beam using the `floor` coordinate system so, for each branch,
a "[branch](#s:ref.construct)" coordinate system is used. This curvilinear coordinate
system defines the nominal position of the lattice elements. The relationship between the
`branch` and `floor` coordinate systems is described in section [](#s:floor). 

The `branch reference curve` is the {math}`x = y = 0` curve of the curvilinear coordinate system. 
The branch reference curve does not have to be continuous and, in particular, the coordinate
system through a `Patch` element will generally be discontinuous. If there are no bends with a finite
[`tilt_ref`](#s:bend.params), and if the beginning element in the branch does not have any orientation
shifts, the branch reference curve will be in the {math}`(x,z)` plane with {math}`y = 0`. Since 
most machines are essentially horizontal, the {math}`x` coordinate is typically thought of as the
"horizontal" coordinate and the {math}`y` coordinate is typically thought of as the "vertical"
coordinate.
 
The "nominal" position of a lattice element is the position of the element without any
[position and orientation shifts](#s:bodyshift.params)
(which are sometimes referred to as "misalignments"). 
Each lattice element has "`element body`"
coordinates which are attached to the physical element, and the electric and magnetic
fields of an element are described with respect to `body` coordinates.  
If an element has no
alignment shifts, the `body` coordinates of the element are aligned with the 
`branch` coordinates. Exception: a `Bend` element with a finite `BendP.tilt_ref` has
body coordinates different from the branch coordinates.
The transformation between `branch` and `body` coordinates is given in
[](#s:lab.body.transform).

%---------------------------------------------------------------------------------------------------
(s:ent.exi)=
## Element Entrance and Exit Coordinates

```{figure} figures/ele-coord-frame.svg
:width: 70%
:name: f:ele.coord.frame

Lattice elements can be imagined as "LEGO blocks" which
fit together to form the branch coordinate system. How elements
join together is determined in part by their entrance and exit coordinate frames. A) For
straight line elements the entrance and exit frames are colinear. B) For bend elements, the 
transformation from entrance to exit coordinates is a rotation about the bend center of curvature.
C) For `Patch` and `FloorShift` elements the 
exit frame may be arbitrarily positioned with respect to the entrance frame.
```

%---------------------------------------------------------------------------------------------------

As discussed in the next section, the branch coordinate system is constructed starting with the first
element in a branch and then building up the coordinate system element-by-element.
Most elements have an "`entrance`" and an "`exit`" coordinate frame as
illustrated in the above figure.
These coordinate frames are attached to the element and are part of the `element body coordinates`. 
`Fiducial` elements ([](#s:fiducial)) are an exception.
`Fiducial` elements only have a single coordinate frame that is tied to floor coordinates 
and construction of the branch coordinate system starts at this coordinate system. 
See [](#s:fiducial) for more details.
Note that `Girder` elements ([](#s:girder)) also only have a single coordinate frame but they
are not included in any branch.

Most element kinds have a "straight" geometry as shown in
{numref}`f:ele.coord.frame`A. That is, the reference curve through the element is a straight line
segment with the {math}`x` and {math}`y` axes always pointing in the same direction.
For a [Bend](#s:bend) element the reference curve is a segment of a circular arc as shown in
{numref}`f:ele.coord.frame`B. With the `tilt_ref` parameter of a bend set to zero, the rotation axis
between the entrance and exit frames is parallel to the {math}`y`-axis ([](#s:floor)).
For [Patch](#s:patch) and [FloorShift](#s:floorshift)
elements ({numref}`f:ele.coord.frame`C), the exit face can be
arbitrarily oriented with respect to the entrance end.
For `FloorShift` elements the interior reference curve between the
entrance and exit faces is not defined. For the `Patch` element, the interior reference curve 
is dependent upon certain `Patch` element parameter settings ([](#s:patch)) and, in general,
will have a discontinuity.

%---------------------------------------------------------------------------------------------------
(s:ref.construct)=
## Branch Coordinates Construction

%---------------------------------------------------------------------------------------------------

```{figure} figures/patch-between.svg
:width: 70%
:name: f:patch.between

A) The branch coordinates are constructed by
connecting the `downstream` reference frame of one element with the `upstream` reference frame
of the next element in the branch. Coordinates shown are for the mating of element `A` to element
`B`.  B) Example with drift element `dft1` followed by a bend `bnd1`. Both elements have normal
(unreversed) orientation. 
C) Similar to (B) but in this case element `bnd1` is reversed.  D) Similar to (C) but
in this case a reflection patch `P` has been added in between `dft1` and `bnd1`.
In (B), (C), and (D) the {math}`(x,z)` coordinates are drawn at the `entrance` end of the elements. 
The {math}`y` coordinate is always out of the page for this example.
```

%---------------------------------------------------------------------------------------------------

Assuming for the moment that there are no [Fiducial](#s:fiducial) elements present,
the construction of a branch coordinate system starts at the [BeginningEle](#s:beginningele) element 
at the start of a branch. 
If the branch is a [root](#s:lattice.construct) branch, the orientation of the beginning
element within the [floor coordinate system](#s:coords) can be fixed by setting 
[FloorP](#s:floor.params) parameters in the `BeginningEle` element.
If the branch is not a `root` branch, the position
of the beginning element is determined by the position of the `Fork` element
from which the branch forks from. The default value of {math}`s` at the `BeginningEle` element is zero
for both root and non-root branches.

Once the beginning element in a branch is positioned, succeeding elements are concatenated together
to form the branch coordinate system. All elements have an "`upstream`" and a "`downstream`"
end as shown in {numref}`f:patch.between`A. 
The `downstream` end of an element is always farther (at greater {math}`s`-position) 
from the beginning element than the `upstream` end of the element. Normally, particles will travel
in the {math}`+s` direction, so particles will enter an element at the upstream end and exit at the
downstream end.

If there are `Fiducial` elements, the branch coordinates are constructed beginning at these
elements working both forwards and backwards along the branch. 
If there are multiple `Fiducial` elements in a branch, there must be a flexible [Patch](#s:patch)
element between them.

If an element is not [reversed](#s:direction),
the element's `upstream` end is the same as the element's `entrance` end 
({numref}`f:ele.coord.frame`) and the `downstream` end is the same 
as the element's `exit`. If the element is reversed, the `entrance` and `exit` ends are switched.
That is, for a `reversed` element, particles traveling downstream will
enter at the element's `exit` end and will exit at the `entrance` end.

The procedure to connect elements together to form the branch coordinates is to ignore 
`element body` alignment shifts and mate the `downstream` reference frame of
the element with the `upstream` reference frame of the next element in
the branch so that the {math}`(x,y,z)` coordinate axes coincide.
If there are body alignment shifts, the `entrance` and `exit` frames will move with the element. 
However, this does not affect the branch coordinate system.
This is illustrated in {numref}`f:patch.between`. {numref}`f:patch.between`A shows the general situation
with the downstream frame of element `A` mated to the upstream frame of element `B`.
The {math}`(x,z)` coordinates are drawn at the entrance end of the elements and {math}`z` will 
always point towards the element's exit end.
{numref}`f:patch.between`B shows a line
with a normal (unreversed) orientation drift named `dft1` connected to a normal (unreversed) bend named
`bnd1`. {numref}`f:patch.between`C shows the same line but with `bnd1` reversed.
This gives an unphysical situation since a
particle traveling through `dft1` will "fall off" when it gets to the drift's end.
{numref}`f:patch.between`D shows the same line as in {numref}`f:patch.between`C with the addition
of a [`reflection patch`](#s:patch.params) `P` between `dft1` and `bnd1` to give a plausible geometry. 
In this case, the patch rotates the coordinate system around the {math}`y`-axis by 180{math}`^\circ` 
(in this example leaving the {math}`y`-axis invariant). This illustrates why
a reflection patch is always needed between normal and reversed elements.

Notes:
- Irrespective of whether elements are reversed or not, the branch {math}`(x,y,z)` coordinate system
at all {math}`s`-positions will always be a right-handed coordinate system.

- Care must be taken when using reversed elements. For example, if the field of the `bnd1` element in
the above example is appropriate for, say, electrons, that is, electrons will be bent in a clockwise
fashion going through `bnd1`, an electron going in a forward direction through the
line in {numref}`f:patch.between`D will be lost in the bend
(the {math}`y`-axis and hence the field is in the same direction for both cases so electrons 
will still be bent in a clockwise fashion but with {numref}`f:patch.between`D a particle needs to be 
bent counterclockwise to get through the bend). 
That is, to get a particle going forward through the bend in {numref}`f:patch.between`D, positrons must be used.

- A `reflection Patch` that rotated the coordinates, for example, 
around the {math}`x`-axis by 180{math}`^\circ` would also produce a plausible geometry.

%---------------------------------------------------------------------------------------------------
(s:reflect.patch)=
## Reflection Patch

When a lattice branch contains both normally oriented and reversed elements
([](#s:ref.construct)), a `Patch`, or series of `patches`, which reflects the {math}`z` direction
must be placed in between. Such a `Patch`, (or patches) is called a `reflection` `Patch`.
Specifically, a `reflection` `patch` reflects the direction of the `z`-axis.
By "reflected direction" it is meant that the dot product 
{math}`{\bf z}_1 \cdot {\bf z}_2` is negative where {math}`{\bf z}_1` is the {math}`z`-axis 
vector at the `entrance` face and {math}`{\bf z}_2` is the {math}`z`-axis vector at the `exit` face. 
This condition is equivalent to the condition
that the associated {math}`\bf S` matrix (Eq. {eq}`wws`) satisfy:
```{math}
:label: s330

  S(3,3) < 0
```
Using Eq. {eq}`wws` gives, after some simple algebra, this condition is equivalent to
```{math}

  \cos(\text{x}\_\text{rot}) \, \cos(\text{y}\_\text{rot}) < 0
```
When there are a series of patches, the transformations of all the patches are concatenated together
to form an effective {math}`\bf S` which can then be used with Eq. {eq}`s330`.

%---------------------------------------------------------------------------------------------------
(s:floor)=
## Floor Coordinates

```{figure} figures/floor-coords.svg
:width: 80%
:name: f:floor.coords

The branch coordinate system (purple), which is a function of {math}`s` along the branch reference
curve, is described in the floor coordinate system (black) by a position {math}`(X(s), Y(s), Z(s))`
and by angles {math}`\theta(s)`, {math}`\phi(s)`, and {math}`\psi(s)`. The figure shows an
orientation with positive {math}`\theta(s)`, {math}`\phi(s)`, and {math}`\psi(s)`.
```

The Cartesian `floor` coordinate system is the
coordinate system "attached to the earth" that is used to describe the branch coordinate
system. Following the MAD convention, the `floor` coordinate axes are labeled {math}`(X, Y,
Z)`. Conventionally, {math}`Y` is the "vertical" coordinate and {math}`(X, Z)` are the "horizontal"
coordinates. To describe how the branch coordinate system is oriented within the floor coordinate
system, each point on the {math}`s`-axis of the branch coordinate system is characterized by its 
{math}`(X, Y, Z)` position and by three angles {math}`\theta(s)`, {math}`\phi(s)`, and {math}`\psi(s)`
that describe the orientation of the branch coordinate axes as shown in {numref}`f:floor.coords`.
These three angles are defined as follows:

- **{math}`\theta(s)` Azimuth (yaw) angle:**
Angle in the {math}`(X, Z)` plane between the {math}`Z`--axis and the projection of the 
{math}`z`--axis onto the {math}`(X, Z)` plane.
A bend with a positive bend angle (and zero `tilt_ref`) rotates the {math}`z`--axis toward the 
negative {math}`X`-direction, which makes {math}`\theta` negative. For example, starting with the
{math}`z`--axis along {math}`Z`, after a bend with a bend angle of {math}`\pi/2` the {math}`z`--axis 
points in the negative {math}`X`-direction and {math}`\theta = -\pi/2`.

- **{math}`\phi(s)` Pitch (elevation) angle:**
Angle between the {math}`z`-axis and the {math}`(X,Z)` plane. 
A positive angle of {math}`\phi = \pi/2` corresponds to the {math}`z`--axis pointing in the
positive {math}`Y` direction.
%
- **{math}`\psi(s)` Roll angle:**
Angle of the {math}`x`--axis with respect to the line formed by the intersection of the 
{math}`(X, Z)` plane with the {math}`(x, y)` plane.
A positive {math}`\psi` forms a right--handed screw with the {math}`z`--axis.

By default, at {math}`s = 0`, the branch reference curve's origin coincides with the {math}`(X, Y, Z)` 
origin and the {math}`x`, {math}`y`, and {math}`z` axes correspond to the 
{math}`X`, {math}`Y`, and {math}`Z` axes respectively. If the lattice has no
vertical bends (the [tilt_ref](#s:bend.params) parameter of all bends are zero), the {math}`y`--axis
will always be in the vertical {math}`Y` direction and the {math}`x`--axis will lie in the 
horizontal {math}`(X,Z)` plane.
In this case, {math}`\theta` decreases as one follows the branch reference curve when going through a
horizontal bend with a positive bending angle. This corresponds to {math}`x` pointing radially
outward. Without any vertical bends, the {math}`Y` and {math}`y` axes will coincide, and {math}`\phi` 
and {math}`\psi` will both be zero. 
Parameters of the [BeginningEle](#s:beginningele) element can be used to override these defaults.

Following MAD, the floor position of an element is characterized by a vector {math}`\bf V`
```{math}
  {\bf V} = 
  \begin{pmatrix}
    X \\ Y \\ Z 
  \end{pmatrix}
```
 
The orientation of an element is described by an orthogonal rotation matrix {math}`\bf W`. 
The column vectors of {math}`\bf W` are the unit vectors spanning the branch coordinate axes in
the order {math}`(x, y, z)`. {math}`\bf W` can be expressed in terms of the
orientation angles {math}`\theta`, {math}`\phi`, and {math}`\psi` via the formula
```{math}
:label: www
  {\bf W} &= {\bf R}_{y}(\theta) \; {\bf R}_{x}(-\phi) \; {\bf R}_{z}(\psi) \\
  &= \begin{pmatrix}
    \cos\theta \cos\psi - \sin\theta \sin\phi \sin\psi & 
        -\cos\theta \sin\psi - \sin\theta \sin\phi \cos\psi & 
         \sin\theta \cos\phi \\
    \cos\phi \sin\psi & \cos\phi \cos\psi & \sin\phi \\
    -\cos\theta \sin\phi \sin\psi - \sin\theta \cos\psi & 
         \sin\theta \sin\psi - \cos\theta \sin\phi \cos\psi & 
         \cos\theta \cos\phi 
  \end{pmatrix}
```
where
```{math}
:label: wtt0t
  {\bf R}_{y}(\alpha) &= 
  \begin{pmatrix}
    \cos\alpha  & 0 & \sin\alpha \\
    0           & 1 & 0          \\
    -\sin\alpha & 0 & \cos\alpha 
  \end{pmatrix}, \\
  {\bf R}_{x}(\alpha) &= 
  \begin{pmatrix}
    1 & 0          & 0           \\
    0 & \cos\alpha & -\sin\alpha \\
    0 & \sin\alpha &  \cos\alpha 
  \end{pmatrix}, \\
  {\bf R}_{z}(\alpha) &= 
  \begin{pmatrix}
    \cos\alpha & -\sin\alpha & 0 \\
    \sin\alpha &  \cos\alpha & 0 \\
    0          &  0          & 1                
  \end{pmatrix}
```
Notice that these are Tait-Bryan angles and not Euler angles. Also notice that, with
{math}`\phi` defined so that a positive {math}`\phi` tilts the {math}`z`-axis upward, 
the rotation about the {math}`x`-axis in Eq. {eq}`www` is {math}`{\bf R}_{x}(-\phi)`.

An alternative representation of the {math}`\bf W` matrix (or any other rotation matrix) is to specify the
axis {math}`\bf u` (normalized to 1) and angle of rotation {math}`\beta`
```{math}
:label: wctux2
  {\bf W} = \begin{pmatrix}
    \cos \beta + u_x^2 \left(1 - \cos \beta \right) & 
    u_x \, u_y \left(1 - \cos \beta \right) - u_z \sin \beta & 
    u_x \, u_z \left(1 - \cos \beta \right) + u_y \sin \beta \\ 
    u_y \, u_x \left(1 - \cos \beta \right) + u_z \sin \beta & 
    \cos \beta + u_y^2\left(1 - \cos \beta \right) & 
    u_y \, u_z \left(1 - \cos \beta \right) - u_x \sin \beta \\ 
    u_z \, u_x \left(1 - \cos \beta \right) - u_y \sin \beta & 
    u_z \, u_y \left(1 - \cos \beta \right) + u_x \sin \beta & 
    \cos \beta + u_z^2\left(1 - \cos \beta \right)
  \end{pmatrix}
```

%---------------------------------------------------------------------------------------------------
(s:ele.pos)=
## Lattice Element Positioning

PALS, again following MAD, computes {math}`\bf V` and {math}`\bf W`
by starting at the first element of the branch and iteratively using the equations
```{math}
:label: wws

  {\bf V}_1 &= {\bf W}_0 \; {\bf L} + {\bf V}_0, \\
  {\bf W}_1 &= {\bf W}_0 \; {\bf S}
```
where {math}`({\bf V}_0, {\bf W}_0)` and {math}`({\bf V}_1, {\bf W}_1)` are respectively
the position and orientation of the branch coordinates
at the entrance and exit ends of an element,
{math}`{\bf L}` is the displacement vector through the element, 
and matrix {math}`{\bf S}` is the rotation of
the branch coordinate system through the element.
For all elements whose reference curve
through them is a straight line, the corresponding {math}`\bf L` and {math}`\bf S` are
```{math}
:label: l00l
  {\bf L} = 
  \begin{pmatrix}
      0 \\ 0 \\ L
  \end{pmatrix},
  \quad
  {\bf S} = 
  \begin{pmatrix}
      1 & 0 & 0 \\ 
      0 & 1 & 0 \\
      0 & 0 & 1
  \end{pmatrix},
```
Where {math}`L` is the length of the element. 

%---------------------------------------------------------------------------------------------------

```{figure} figures/tilt-bend.svg
:width: 80%
:name: f:tilt.bend

A) Rotation axes (bold arrows) for four different `tilt_ref` angles of {math}`\theta_{tr} = 0`, 
{math}`\pm \pi/2`, and {math}`\pi`. 
{math}`(x_0, y_0, z_0)` are the branch coordinates at the entrance end of the bend with
the {math}`z_0` axis being directed into the page. Any rotation axis will be displaced by a distance of
the bend radius `rho` from the origin. B) The {math}`(x, y, z)` coordinates at the exit end of the bend
for the same four `tilt_ref` angles. In this case the bend angle is taken to be {math}`\pi/2`.
```

%---------------------------------------------------------------------------------------------------

For a `bend`, the axis of rotation is dependent upon the bend's [`tilt_ref`](#s:bend.params) angle
as shown in {numref}`f:tilt.bend`A. The axis of rotation points in the negative {math}`y_0`
direction for `tilt_ref` = 0 and is offset by the bend radius `rho`. Here {math}`(x_0, y_0, z_0)`
are the branch coordinates at the entrance end of the bend with the {math}`z_0` axis being directed into
the page in the figure.  For a non-zero `tilt_ref`, the rotation axis is itself rotated about the
`z_0` axis by the value of `tilt_ref`. {numref}`f:tilt.bend`B shows the exit coordinates for four
different values of `tilt_ref` and for a bend angle `angle_ref` of {math}`\pi/2`.  Notice that for a
bend in the horizontal {math}`X-Z` plane, a positive bend `angle_ref` will result in a decreasing azimuth
angle {math}`\theta`.

For a bend, {math}`\bf S` is given using Eq. [](#wctux2) with 
```{math}
:label: ustt

  {\bf u} &= (\sin\theta_{tr}, -\cos\theta_{tr}, 0) \\
  \beta &= \alpha_b
```
where {math}`\theta_{tr}` is the `tilt_ref` angle. The {math}`\bf L` vector for a `bend` is given by 
```{math}
:label: lrztt
  {\bf L} = {\bf R}_{z}(\theta_{tr}) \; {\bf \tilde L}, \quad
  {\bf \tilde L} = 
  \begin{pmatrix}
    \rho (\cos\alpha_b - 1) \\ 0 \\ \rho \, \sin\alpha_b
  \end{pmatrix}
```
where {math}`\alpha_b` is the bend angle [`angle_ref`](#s:bend.params) and {math}`\rho` is the bend radius
[`radius_ref`](#s:bend.params). Notice that since {math}`\bf u` is perpendicular to {math}`z`, the curvilinear reference coordinate
system has no "torsion". Note: The branch coordinate system can be related to a Frenet-Serret coordinate system, but 
the two coordinate systems do not coincide.
Frenet-Serret coordinates use the radial direction in a bend as a coordinate axis while
with branch coordinates the radial direction can point anywhere in the {math}`(x,y)` plane.

Note: An alternative equation for {math}`\bf S` for a bend is
```{math}
:label: srrr
  {\bf S} = {\bf R}_{z}(\theta_{tr}) \; {\bf R}_{y}(-\alpha_b) \; {\bf R}_{z}(-\theta_{tr})
```
The bend transformation above is so constructed that the transformation is equivalent to rotating
the branch coordinate system around an axis that is perpendicular to the plane of the bend. This
rotation axis is invariant under the bend transformation. 
For example, for {math}`\theta_{tr} = 0` (or {math}`\pi`) the {math}`y`-axis is
the rotation axis and the {math}`y`-axis of the branch coordinates before the bend will be
parallel to the {math}`y`-axis of the branch coordinates after the bend as shown in {numref}`f:tilt.bend`. 
That is, a lattice with only bends with {math}`\theta_{tr} = 0` or {math}`\pi` will lie in the 
horizontal plane (this assuming that the {math}`y`-axis starts out pointing along 
the {math}`Y`-axis as it does by default).
For {math}`\theta_{tr} = \pm\pi/2`, the bend axis is the {math}`x`-axis. 
A value of {math}`\theta_{tr} = +\pi/2` represents a downward pointing bend.


%---------------------------------------------------------------------------------------------------
(s:position.transform)=
## Particle Position Transformation

A point {math}`{\bf Q}_g = (X, Y, Z)` defined in the global coordinate system, when expressed in the
coordinate system defined by {math}`({\bf V}, {\bf W})` is
```{math}
:label: rwrv
  {\bf Q}_{VW} = {\bf W}^{-1} \left( {\bf Q}_g - {\bf V} \right)
```
This is essentially the inverse of Eq. {eq}`wws`. That is, position vectors transform inversely to the
transformation of the coordinate system.

Using Eq. {eq}`rwrv` with Eqs. {eq}`wws`, the transformation of a 
particle's position {math}`{\bf q} = (x,y,z)` and momentum {math}`{\bf P} = (P_x, P_y, P_z)` 
when the coordinate frame is transformed from frame
{math}`({\bf V}_{i-1}, {\bf W}_{i-1})` to frame {math}`({\bf V}_i, {\bf W}_i)` is
\begin{align}
{\bf q}_i &= {\bf S}_i^{-1} \, \left( {\bf q}_{i-1} - {\bf L}_i \right), \\
{\bf P}_i &= {\bf S}_i^{-1} \, {\bf P}_{i-1}
\end{align}

Notice that since {math}`{\bf S}` (and {math}`{\bf W}`) is the product of orthogonal 
rotation matrices, {math}`{\bf S}` is itself orthogonal and its inverse is just the transpose
```{math}
  {\bf S}^{-1} = {\bf S}^T
```

%---------------------------------------------------------------------------------------------------
(s:lab.body.transform)=
## Transformation Between Branch and Element Body Coordinates

The `element body` coordinate system is the coordinate system attached to an element. Without any
alignment shifts, the [`branch` coordinates](#s:ref.construct) and `element body` coordinates
are the same. With alignment shifts, the transformation between `branch` and `element body`
coordinates depends upon whether the branch coordinate system is [straight](#s:straight.mis) or
[bent](#s:bend.mis).

When tracking a particle through an element, the particle starts at the [`nominal`](#s:coords) 
upstream end of the element with the particle's position expressed in branch
coordinates. Tracking from the nominal upstream end to the actual upstream face of the element
involves first transforming to element body coordinates (with {math}`s = 0` in the equations below) and
then propagating the particle as in a field free drift space from the particle's starting position
to the actual element face. Depending upon the element's orientation, this tracking may involve
tracking backwards. Similarly, after a particle has been tracked through the physical element to the
actual downstream face, the tracking to the nominal downstream end involves transforming to
branch coordinates (using {math}`s = L` in the equations below) and then propagating the particle as
in a field free drift space to the nominal downstream edge.

%---------------------------------------------------------------------------------------------------
(s:straight.mis)=
### Straight Element Misalignment Transformation

For straight line elements, given a branch coordinate frame {math}`\Lambda_s` with an origin a distance
{math}`s` from the beginning of the element, misalignments will shift the coordinates to a new reference
frame denoted {math}`E_s`. Since misalignments are defined with respect to the middle of the element, the
transformation from {math}`\Lambda_s` to {math}`E_s` can be accomplished using a three step process:
```{math}
:label: llee
  \Lambda_s \longrightarrow \Lambda_\text{mid} 
  \longrightarrow E_\text{mid} \longrightarrow E_s
```
where {math}`\Lambda_\text{mid}` and {math}`E_\text{mid}` are the branch and element reference frames at the
center of the element. All transformations use Eqs. [](#wws).

The transformations are:
1. {math}`\Lambda_s \longrightarrow \Lambda_\text{mid} `: Translation to the element midpoint.
For this transformation, {math}`\bf S` is the unit matrix and {math}`{\bf L} = (0, 0, L/2 - s)`.

1. {math}`\Lambda_\text{mid} \longrightarrow E_\text{mid}`: Misalignment transformation with
```{math}
:label: swww2


{\bf L} =
\begin{pmatrix}
\text{x}\_\text{offset} \\ \text{y}\_\text{offset} \\ \text{z}\_\text{offset}
\end{pmatrix},
\qquad
{\bf S} = {\bf R}_y (\text{y}\_\text{rot}) \; {\bf R}_x (\text{x}\_\text{rot}) \; {\bf R}_z (\text{z}\_\text{rot})
```

1. {math}`E_\text{mid} \longrightarrow E_s`: Translation to body coordinates {math}`E_s`.
For this transformation, {math}`\bf S` is the unit matrix and {math}`{\bf L} = (0, 0, s - L/2)`.

Notice that with this definition of how elements are misaligned, the position of the center of a
non-bend misaligned element depends only on the offsets, and is independent of the rotations.

%-----------------------------------------------------------------------------
(s:bend.mis)=
### Bend Element Misalignment Transformation

For `Bend` element positioning, besides the standard `BodyShiftP` parameters, there is the
`tilt_ref` ({math}`\theta_{tr}`) parameter (see [](#s:bend.params)). 
The latter affects both the reference orbit and the bend position. 
Furthermore, `tilt_ref` is calculated with respect to
the coordinates at the beginning of the bend while, like straight elements, the offsets and
the rotations `x_rot`, `y_rot`, and `z_rot` are calculated with respect to the center of the bend. 
The different reference frame used
for `tilt_ref` versus everything else means that six transformations are needed to get from the
branch frame to the element body frame (see Eq. [](#llee)). Symbolically:
```{math}
  \Lambda_s \longrightarrow \Lambda_\text{mid-arc} \longrightarrow
  \Omega_\text{mid-chord} \longrightarrow \Omega_\text{offset} \longrightarrow \Omega_\text{tilt\_ref}
  \longrightarrow E_\text{mid-arc} \longrightarrow E_s
```
All transformations use Eqs. [](#wws).

The transformations are:
1. {math}`\Lambda_s \longrightarrow \Lambda_\text{mid-arc}`: Transformation from the starting 
branch coordinate system at a longitudinal position along the bend arc of {math}`s` from the upstream 
end of the bend to the branch coordinates at the center point of the arc.
This is a rotation around the center of curvature of the bend and is given by 
Eq. [](#ustt) and Eq. [](#lrztt) with the substitution {math}`\alpha_b \rightarrow (L/2 - s)/\rho`.

2. {math}`\Lambda_\text{mid-arc} \longrightarrow \Omega_\text{mid-chord}`:
This translates (no rotation) the origin of {math}`\Lambda_\text{mid-arc}` 
to the center of the bend chord.
For this transformation, {math}`\bf S` is the unit matrix and
{math}`{\bf L} = \rho(\cos(\alpha_b/2) - 1) \, (\cos\theta_{tr}, \sin\theta_{tr}, 0)` 

3. {math}`\Omega_\text{mid-chord} \longrightarrow \Omega_\text{offset}`: Element misalignment.
This transformation uses Eqs. [](#swww2).

4. {math}`\Omega_\text{offset} \longrightarrow \Omega_\text{tilt\_ref}`: Rotation by `tilt_ref`
to get the coordinate system aligned with body coordinates. This transformation uses
{math}`{\bf L} = 0` and {math}`{\bf S} = {\bf R}_z(\theta_{tr})`.

5. {math}`\Omega_\text{tilt\_ref} \longrightarrow E_\text{mid-arc}`: Translation to the mid point
on the arc. For this transformation, {math}`\bf S` is the unit matrix and
{math}`{\bf L} = \rho(1 - \cos(\alpha_b/2)) \, (1, 0, 0)` 

6. {math}` E_\text{mid-arc} \longrightarrow E_s`: Transformation along the bend arc to {math}`E_s`.
This is a rotation around the center of curvature of the bend and is given by 
Eq. [](#ustt) and Eq. [](#lrztt) with the substitution {math}`\alpha_b = (s - L/2)/\rho`
and {math}`\theta_{tr} = 0`.

Notice that with this definition of how elements are misaligned, the position of the center of a
misaligned element depends only on the offsets and is independent of the rotations.

%-----------------------------------------------------------------------------
(s:girder.mis)=
### Girder-Supported Element Misalignment Transformation

When an element is supported by a [`Girder`](#s:girder), the position and orientation of the element
body is determined by both the `BodyShiftP` parameters of the girder and the `BodyShiftP` parameters
of the element (ignore for now the possibility that the girder is supported by another girder). 
The girder alignment shift is applied first and the element `BodyShiftP`
alignment shift is applied second. That is, the element `BodyShiftP` parameters are
interpreted as a shift with respect to where the element would be if
the only shift were the shift due to the girder.
The calculation proceeds as follows:

Let {math}`({\bf V}_{E0}, {\bf W}_{E0})` be the unshifted (branch) frame of the 
supported element with respect to floor coordinates about which `BodyShiftP` shifts are measured.
For a straight element this is the frame {math}`\Lambda_\text{mid}` at the center of the
element (see [](#s:straight.mis)). For a bend this is the frame {math}`\Omega_\text{mid-chord}`
at the center of the bend chord (see [](#s:bend.mis)).

Let {math}`({\bf V}_{G0}, {\bf W}_{G0})` be the unshifted girder frame with respect to floor coordinates
as determined by the girder's [`CoordinateSetP`](#s:coordinate.set.params) parameters.
Girder rotations are about the origin {math}`{\bf V}_{G0}` of this frame.

Let {math}`({\bf L}_E, {\bf S}_E)` be the element shift and let 
{math}`({\bf L}_G, {\bf S}_G)` be the girder shift as given by Eq. [](#swww2) using the 
element's and girder's `BodyShiftP` parameters respectively.

The position {math}`{\bf L}_{E|G}` and orientation {math}`{\bf S}_{E|G}` of the element body, 
with the element shift but without the girder shift, expressed in the unshifted girder frame is
```{math}
:label: lwwl
  {\bf L}_{E|G} &= {\bf W}_{G0}^{-1} \left( {\bf V}_{E0} - {\bf V}_{G0} + {\bf W}_{E0} \; {\bf L}_E \right), \\
  {\bf S}_{E|G} &= {\bf W}_{G0}^{-1} \; {\bf W}_{E0} \; {\bf S}_E
```

The supported element moves rigidly with the girder. Applying the girder shift
using Eq. [](#wws) gives the element body position and orientation in the girder frame as
{math}`{\bf L}_G + {\bf S}_G \, {\bf L}_{E|G}` and {math}`{\bf S}_G \, {\bf S}_{E|G}`.
Converting back to the unshifted element frame gives the shifts
{math}`({\bf L}_{\text{tot}}, {\bf S}_{\text{tot}})` of the element body
taking into account both element and girder shifts:
```{math}
:label: legseg
  {\bf L}_{\text{tot}} &= {\bf W}_{E0}^{-1} 
    \left[ {\bf W}_{G0} \left( {\bf L}_{G} + {\bf S}_G \; {\bf L}_{E|G} \right) - 
    \left( {\bf V}_{E0} - {\bf V}_{G0} \right) \right], \\
  {\bf S}_{\text{tot}} &= {\bf W}_{E0}^{-1} \; {\bf W}_{G0} \; {\bf S}_G \; {\bf S}_{E|G}
    = {\bf W}_{E0}^{-1} \; {\bf W}_{G0} \; {\bf S}_G \; {\bf W}_{G0}^{-1} \; {\bf W}_{E0} \; {\bf S}_{E}
```

In floor coordinates the shifted element position
{math}`({\bf V}_{\text{tot}|F}, {\bf W}_{\text{tot}|F})` 
with both element and girder shifts is
```{math}
:label: vewe
  {\bf V}_{\text{tot}|F} &= {\bf W}_{E0} \; {\bf L}_{\text{tot}} + {\bf V}_{E0}, \\
  {\bf W}_{\text{tot}|F} &= {\bf W}_{E0} \; {\bf S}_{\text{tot}}
```

When tracking through an element supported by a girder, {math}`({\bf L}_\text{tot}, {\bf S}_\text{tot})`
is used in place of the {math}`({\bf L}, {\bf S})` of Eq. [](#swww2) in the 
{math}`\Lambda_\text{mid} \longrightarrow E_\text{mid}` transformation for a straight element or the 
{math}`\Omega_\text{mid-chord} \longrightarrow \Omega_\text{offset}` transformation for a bend.

If the element is not supported by a girder, {math}`{\bf L}_{G} = 0` and {math}`{\bf S}_{G}` is
the unit matrix, and the above reduces to the standard misalignment transformation.

If a girder is itself supported by another girder, the above procedure is used with
the supported girder taking the role of the supported element and with the unshifted frame 
{math}`({\bf V}_{E0}, {\bf W}_{E0})` being the frame set by the supported girder's `CoordinateSetP` parameters. 
The resulting effective shift {math}`({\bf L}_\text{tot}, {\bf S}_\text{tot})` of the supported girder
is then used as the girder shift {math}`({\bf L}_{G}, {\bf S}_{G})` for the elements it supports.
