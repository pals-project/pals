(c:beamphysics)=
# Beam Physics Data

This chapter defines the data that describes a set of particles, such as the particles in a
bunch, and the data that describes the electric and magnetic fields of a lattice element given on
a grid. It defines the names and meanings of the data, not how the data is stored in a file.
The [BeamPhysics extension](https://github.com/openPMD/openPMD-standard/blob/upcoming-2.0.0/EXT_BeamPhysics.md)
of the openPMD standard is one way of storing it.

Units are not set by this chapter. They are given by the file format that stores the data; in
openPMD files, by the `unitSI` and `unitDimension` attributes of each record.

%---------------------------------------------------------------------------------------------------
(s:beamphysics.version)=
## Version

**Beam Physics Data, version 1.0.0**

The definitions in this chapter are versioned separately from the rest of PALS, so that other
standards, such as openPMD, can refer to a fixed version of them. Each version is tagged in the
PALS repository as `beamphysics-vMAJOR.MINOR.PATCH`, for example `beamphysics-v1.0.0`. A
reference to this chapter from outside PALS **should** name the version or the tag.

Versions follow [Semantic Versioning 2.0.0](https://semver.org): `MAJOR` is raised when an
attribute or record is removed, renamed, or changes meaning; `MINOR` when one is added; `PATCH`
for changes to wording only.

Changes:

- 1.0.0: First version, taken from the `Particle Group` and `External Mesh Fields` sections of
  the openPMD BeamPhysics extension.

%---------------------------------------------------------------------------------------------------
(s:particle.group)=
## Particle Group

A **particle group** specifies a set of particles, such as the particles in a bunch. A file may
hold several particle groups.

Particle positions and momenta are given with respect to a **particle coordinate system**. Some
programs use [`floor`](#s:floor) coordinates as the particle coordinate system, while others use a
coordinate system derived from the curvilinear [`branch`](#s:coords) coordinates. When `branch`
coordinates are used, the `position` components are {math}`(x, y, s)` or {math}`(x, y, z)` where,
nominally, {math}`x` is the "horizontal" component, {math}`y` is the "vertical" component, and
{math}`s` or {math}`z` is the longitudinal coordinate.

Some programs measure quantities from a reference, such as a **reference time** or
**reference energy**. For example, the reference position may be the position of the center of
the bunch.

%---------------------------------------------------------------------------------------------------
(s:particle.group.attributes)=
### Particle Group Attributes

These attributes apply to the particle group as a whole:

- `chargeLive`
  - type: Optional *(real)*
  - description: The total charge of all the live particles.

- `chargeUnitSI`
  - type: *(real)*. Only required if `chargeLive` or `totalCharge` is present.
  - description: Unit conversion factor to multiply `chargeLive` or `totalCharge` by in order to
    convert to SI units.

- `latticeElementName`
  - type: Optional *(string)*
  - description: The name of the lattice element the particles are in. This only makes sense if
    all particles are in the same element. If lost particles are also included, not all particles
    may be in the same element. Also see `locationInElement`.

- `numParticles`
  - type: Required *(int)*
  - description: The number of particles in the group.

- `speciesType`
  - type: Required *(string)*
  - description: The name of the particle species, as defined in the
    [Particle Species](#c:species) chapter.
  - Example: `electron`, `H2O`.

- `totalCharge`
  - type: Optional *(real)*
  - description: The total charge of all the particles, alive and dead.

%---------------------------------------------------------------------------------------------------
(s:particle.group.records)=
### Per-Particle Records

These records hold data for each particle:

- `branchIndex`
  - type: Optional *(int)*
  - description: The unique index number assigned to the lattice branch the particle is in.

- `chargeState`
  - type: Optional *(int)*
  - description: The charge state of the particles. Used for atoms and molecules. Not needed if
    the charge can be computed from the `speciesType` (that is, for a fundamental particle). Also
    see `weight`.

- `electricField`
  - type: Optional 3-vector *(real)*
  - description: External electric field at the particle.
  - components: (`x`, `y`, `z`).

- `elementIndex`
  - type: Optional *(int)*
  - description: The unique index number assigned to the lattice element the particle is in.

- `id`
  - type: Optional *(int)*
  - description: The ID number some programs give each particle.

- `locationInElement`
  - type: Optional *(int)*
  - description: A program may model a lattice element using a "hard edge" model where the fringe
    fields at the ends of the element have zero longitudinal length. In such a case, if a particle
    is at the end of the element, it is important to know whether the particle is outside the
    fringe or inside it, within the body of the element. With a hard edge fringe, the longitudinal
    {math}`s` position does not necessarily give enough information to determine where a particle
    is with respect to an edge field. `locationInElement` is also useful with zero length elements
    that affect the particle transport, such as zero length multipole elements. If the program
    does **not** use any hard edge models or zero length non-marker elements, `locationInElement`
    should not be present since it is meaningless in this case.
  - Possible values:
    - `-1`: Upstream end of the element, outside the upstream fringe edge.
    - `0`: Inside the element.
    - `1`: Downstream end of the element, outside the downstream fringe edge.

- `magneticField`
  - type: Optional 3-vector *(real)*
  - description: External magnetic field at the particle.
  - components: (`x`, `y`, `z`).

- `momentum`
  - type: Optional 3-vector *(real)*
  - description: The momentum vector of the particles relative to `momentumOffset`. That is,
    true momentum = `momentum + momentumOffset`.
  - components: (`x`, `y`, `z`).

- `momentumOffset`
  - type: Optional 3-vector *(real)*
  - description: Base momentum from which `momentum` is measured. That is, true momentum =
    `momentum + momentumOffset`. Assumed zero if not present.
  - components: (`x`, `y`, `z`).

- `particleCoordinatesToGlobalTransformation`
  - type: Optional group.
  - description: Defines the transformation from the particle coordinate system to
    [`floor`](#s:floor) coordinates.
  - `R_frame`:
    - type: Required 3-vector *(real)*
    - description: The (`x`, `y`, `z`) position, in `floor` coordinates, of the origin of the
      particle coordinate system.
  - `W_matrix`:
    - type: Required 3 x 3 matrix *(real)*
    - description: The rotation matrix from the particle coordinate system to `floor`
      coordinates.
  - Position transformation: position_floor = `W_matrix * (position + positionOffset) + R_frame`
  - Momentum transformation: momentum_floor = `W_matrix * (momentum + momentumOffset)`

- `particleStatus`
  - type: Optional *(int)*
  - description: Whether a particle is "alive" or "dead" (for example, has hit the vacuum chamber
    wall). A value of one indicates the particle is alive. A value of zero indicates the particle
    is within the body of a material (for example, a cathode emitter) waiting to be emitted. Any
    other value indicates that the particle is dead. Programs are free to distinguish how a
    particle died by using different values. For example, a program might distinguish particles
    that hit the side walls from particles that reversed direction longitudinally in an RF cavity.

- `pathLength`
  - type: Optional *(real)*
  - description: Length that a particle has traveled.

- `photonPolarizationAmplitude`
  - type: Optional 2-vector *(real)*
  - description: Polarization amplitude of the photon.
  - components: (`x`, `y`).

- `photonPolarizationPhase`
  - type: Optional 2-vector *(real)*
  - description: Polarization phase of the photon.
  - components: (`x`, `y`).

- `position`
  - type: Required 3-vector *(real)*
  - description: Particle position relative to `positionOffset`. That is, true position relative
    to the coordinate origin = `position + positionOffset`.
  - components: (`x`, `y`, `z`).

- `positionOffset`
  - type: Optional 3-vector *(real)*
  - description: Offset of each particle position component relative to the coordinate origin.
    Assumed zero if not present.
  - components: (`x`, `y`, `z`).

- `sPosition`
  - type: Optional *(real)*
  - description: The longitudinal position in the curvilinear [`branch`](#s:coords) coordinate
    system.

- `spin`
  - type: Optional 3-vector *(real)*
  - description: Particle spin.
  - components: (`x`, `y`, `z`) or (`r`, `theta`, `phi`). In polar form, `r` is the length,
    `theta` is the angle from the {math}`z` or {math}`s` axis, and `phi` is the azimuthal angle
    of the projection in the {math}`(x, y)` plane.

- `time`
  - type: Optional *(real)*
  - description: Time relative to `timeOffset`. That is, absolute time = `time + timeOffset`.

- `timeOffset`
  - type: Optional *(real)*
  - description: Base time from which `time` is measured. That is, absolute time =
    `time + timeOffset`. Assumed zero if not present. Some programs use `timeOffset` to store the
    reference time, in which case `time` is the deviation from the reference. The reference time
    may depend on the longitudinal position of a particle and so may differ between particles.

- `totalMomentum`
  - type: Optional *(real)*
  - description: Total momentum relative to `totalMomentumOffset`. That is, true total momentum =
    `totalMomentum + totalMomentumOffset`.

- `totalMomentumOffset`
  - type: Optional *(real)*
  - description: Base total momentum from which `totalMomentum` is measured. That is, true total
    momentum = `totalMomentum + totalMomentumOffset`. Assumed zero if not present. Some programs
    use `totalMomentumOffset` to store the reference momentum, in which case `totalMomentum` is
    the deviation from the reference.

- `velocity`
  - type: Optional 3-vector *(real)*
  - description: Velocity vector. Meant for photons, where `momentum` is not appropriate.
  - components: (`x`, `y`, `z`).

- `weight`
  - type: Optional *(real)*
  - description: Typically used when macro-particles, simulation particles that each represent
    many real particles, are simulated. `weight` is a weighting factor to be used in calculations
    and will generally, but not necessarily, be proportional to the number of particles a
    macro-particle represents. For example, `weight` may be the total charge of a macro-particle,
    or the intensity (in, say, particles per second) it represents. Also see `chargeState`.

%---------------------------------------------------------------------------------------------------
(s:particle.group.moments)=
### Records for the Whole Group

These records give properties of the particle group as a whole:

- `phaseSpaceFirstOrderMoment`
  - type: Optional 6-vector *(real)*
  - description: First order beam moments of `(x, px, y, py, z, pz)`.

- `phaseSpaceSecondOrderMoment`
  - type: Optional 6x6 matrix *(real)*
  - description: Second order beam moments of `(x, px, y, py, z, pz)`.

%---------------------------------------------------------------------------------------------------
(s:particle.record.attributes)=
### Record Attributes

These attributes can be used with any record:

- `minValue`
  - type: Optional *(real)*
  - description: Minimum of the data.

- `maxValue`
  - type: Optional *(real)*
  - description: Maximum of the data.

%---------------------------------------------------------------------------------------------------
(s:external.field.mesh)=
## External Field Mesh

An **external field mesh** specifies the electric and/or magnetic fields due to a lattice element
at regularly spaced grid points. For example, the fields of an RF cavity or of a DC magnet. A file
may hold several external field meshes.

Oscillating (AC) fields are described using complex numbers. The actual field is the real part of
```{math}
:label: beamphysics.fieldosc
Z \exp[-2 \pi i (f \, t + \text{RFphase})]
```
where {math}`Z` is the complex field, {math}`f` is the oscillation frequency, {math}`t` is the
time, and `RFphase` is a reference phase.

%---------------------------------------------------------------------------------------------------
(s:external.field.mesh.attributes)=
### External Field Mesh Attributes

- `axisLabels`
  - type: Required *(string array)*
  - description: Names of the grid axes. With Fortran-like ordering of the grid, the labels are
    `["z", "y", "x"]` or `["z", "theta", "r"]`. With C-like ordering of the grid, the labels are in
    the opposite order.

- `eleAnchorPt`
  - type: Required *(string)*
  - description: Point on the lattice element that the grid origin is referenced to. Possible
    values are `beginning`, `center`, and `end`. The `beginning` point is at the entrance end of
    the element, the `center` point is at the center of the element, and the `end` point is at the
    exit end of the element. All three points are on the reference orbit.

- `fieldScale`
  - type: Optional *(real)*
  - description: A scale factor for the fields. Default is 1.

- `fundamentalFrequency`
  - type: Optional *(real)*
  - description: The fundamental RF frequency. Used for AC fields.

- `gridCurvatureRadius`
  - type: Optional *(real)*
  - description: Only used with {math}`(x, y, z)` field components. A zero value (the default)
    indicates that the grid is rectilinear. A non-zero value indicates that the grid is curved.
    The curvature is in the {math}`(x, z)` plane, with positive {math}`x` pointing away from the
    center of curvature if `gridCurvatureRadius` is positive and toward it if negative.
    `gridCurvatureRadius` is the radius of the line {math}`x = 0` at constant {math}`y`.

- `gridGeometry`
  - type: Required *(string)*
  - description: The coordinate system of the grid. Either `rectangular`, for fields given as a
    function of {math}`(x, y, z)`, or `cylindrical`, for fields given as a function of
    {math}`(r, \theta, z)`.

- `gridLowerBound`
  - type: Required 3-vector *(int)*
  - description: Lower bound of the grid index. The grid upper bound is
    `gridLowerBound + gridSize - 1`.

- `gridOriginOffset`
  - type: Required 3-vector *(real)*
  - description: Cartesian (`x`, `y`, `z`) distance from `eleAnchorPt` to the grid origin.
    Cartesian coordinates are used here whatever the coordinates of the grid itself.

- `gridSize`
  - type: Required 3-vector *(int)*
  - description: Size of the grid.

- `gridSpacing`
  - type: Required 3-vector *(real)*
  - description: Spacing between grid points.

- `harmonic`
  - type: Required *(int)*
  - description: Harmonic number of the fundamental frequency. A value of zero means a DC field.

- `name`
  - type: Optional *(string)*
  - description: Name to identify the grid.

- `RFphase`
  - type: Optional *(real)*
  - description: Phase offset for oscillating fields, as in Eq. [](#beamphysics.fieldosc).
    Default is zero. The units are {math}`2\pi`, not radians.

%---------------------------------------------------------------------------------------------------
(s:external.field.mesh.records)=
### External Field Mesh Records

Each field component is a 3-dimensional table giving the field on a grid. With
{math}`(x, y, z)` field components, each component holds an {math}`(x, y, z)` spatial grid. With
{math}`(r, \theta, z)` field components, each component holds an {math}`(r, \theta, z)` spatial
grid; in this case, if the grid size in the {math}`\theta` direction is 1, the field is taken to
be axially symmetric.

A field component that is not present is zero everywhere.

- `electricField`
  - type: Optional 3-vector *(complex)*
  - description: Electric field. If the field is DC, only the real part should be nonzero. The
    components are {math}`(E_x, E_y, E_z)` or {math}`(E_r, E_\theta, E_z)`, according to
    `gridGeometry`.

- `magneticField`
  - type: Optional 3-vector *(complex)*
  - description: Magnetic field. If the field is DC, only the real part should be nonzero. The
    components are {math}`(B_x, B_y, B_z)` or {math}`(B_r, B_\theta, B_z)`, according to
    `gridGeometry`.
