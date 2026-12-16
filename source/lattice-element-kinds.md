(c:ele.kinds)=
# Lattice Element Kinds

The following details the different kinds of lattice elements and the associated parameter groups.
For documentation on lattice elements in general see [here](#c:lat.ele).

%---------------------------------------------------------------------------------------------------
(s:magnets)=
## Magnets and RF Cavities

The following element kinds involve external electromagnetic fields,
along with the field-free `Drift`.

- [ACKicker](#s:ackicker)
- [Bend](#s:bend)
- [CrabCavity](#s:crabcavity)
- [Drift](#s:drift)
- [Kicker](#s:kicker)
- [Multipole](#s:multipole)
- [Octupole](#s:octupole)
- [Quadrupole](#s:quadrupole)
- [RFCavity](#s:rfcavity)
- [Sextupole](#s:sextupole)
- [Solenoid](#s:solenoid)
- [Wiggler](#s:wiggler)

%---------------------------------------------------------------------------------------------------
(s:beam)=   
## Beam and Plasma Elements 

The following element kinds involve interactions with the mean field of a particle distribution.

- [BeamBeam](#s:beambeam)

%---------------------------------------------------------------------------------------------------
(s:sources)=
## Sources and Collimation  

The following element kinds are for producing or removing beam particles. 

- [Converter](#s:converter)
- [EGun](#s:egun)
- [Foil](#s:foil)
- [Mask](#s:mask)

%---------------------------------------------------------------------------------------------------
(s:instrumentation)=
## Instrumentation and Diagnostics

The following element kinds are for instrumentation and diagnostics.

- [Instrument](#s:instrument)
- [Screen](#s:screen)
- [Wire](#s:wire)

%---------------------------------------------------------------------------------------------------
(s:map)=
## Map Elements

The following element kinds specify transport maps through an element without regard to the physical fields
present.

- [Match](#s:match)
- [Taylor](#s:taylor)

%---------------------------------------------------------------------------------------------------

(s:bookkeeping)=         
## Bookkeeping Elements                

The following element kinds provide relationships among branches and coordinate systems.

- [BeginningEle](#s:beginningele)
- [Fiducial](#s:fiducial)
- [FloorShift](#s:floorshift)
- [Fork](#s:fork)
- [Marker](#s:marker)
- [Patch](#s:patch)
- [Placeholder](#s:placeholder)
- [ReferenceChange](#s:reference.change)

%---------------------------------------------------------------------------------------------------
(s:grouping)=         
## Structural and Grouping Elements

The following element kinds describe composite elements and support structures.

- [Girder](#s:girder)
- [UnionEle](#s:unionele)

%---------------------------------------------------------------------------------------------------
(s:external)=
## External Circuits

The following element kinds describe machine components "external" to any beam lines. 
For example, control or feedback circuits.

- [Feedback](#s:feedback)

%---------------------------------------------------------------------------------------------------
(s:super.groups)=
## Parameter Group Collections

To keep the parameter group lists in the [Kinds Definitions](#s:ele.kinds) section short,
parameter groups that are commonly found together are bundled into the collections defined below.
These collections are a documentation convenience only. They are not parameter groups themselves
and never appear in a lattice file.

(s:ftm.groups)=
### Floor-Tracking-Meta parameter groups

Bookkeeping, global position, and tracking method parameters:
- [**FloorP**](#s:floor.params): Floor position and orientation without any `BodyShiftP` or `Girder` alignment shifts.
- [**MetaP**](#s:meta.params): Meta parameters.
- [**ShiftedFloorP**](#s:shifted.floor.params): Floor position and orientation with `BodyShiftP` and/or `Girder` alignment shifts included.
- [**TrackingP**](#s:tracking.params): Tracking parameters.

(s:body.groups)=
### Body parameter groups

Parameters describing the physical body of an element:
- [**ApertureP**](#s:aperture.params): Aperture parameters.
- [**BodyShiftP**](#s:bodyshift.params): Orientation of element with respect to its nominal position.

(s:multipole.groups)=
### Multipole parameter groups

Multipole fields in addition to any fields specific to the element kind:
- [**MagneticMultipoleP**](#s:mag.mult.params): Magnetic multipoles.
- [**ElectricMultipoleP**](#s:elec.mult.params): Electric multipoles.

(s:output.groups)=
### Output parameter groups

Parameters computed by a program and not set by the user. The exception is a
[`BeginningEle`](#s:beginningele) element where these groups are inputs that set initial values:
- [**ParticleP**](#s:particle.params): **Output Parameters.** Particle coordinates.
- [**ReferenceP**](#s:ref.params): **Output Parameters.** Reference parameters.
- [**TwissP**](#s:twiss.params): **Output Parameters.** Twiss, coupling, and dispersion parameters.

%---------------------------------------------------------------------------------------------------
(s:ele.kinds)=
## Kinds Definitions


%---------------------------------------------------------------------------------------------------
(s:ackicker)=
### ACKicker Element

An ACKicker element simulates a time-dependent kicker.
It is like a Kicker element except that the field varies in time.
This element requires a user supplied time-dependent expression.

Element parameter groups associated with this element kind are:
- [**Floor-Tracking-Meta parameter groups**](#s:ftm.groups): [`FloorP`](#s:floor.params), [`MetaP`](#s:meta.params), 
  [`ShiftedFloorP`](#s:shifted.floor.params), [`TrackingP`](#s:tracking.params).
- [**Body parameter groups**](#s:body.groups): [`ApertureP`](#s:aperture.params), [`BodyShiftP`](#s:bodyshift.params).
- AC kicker parameters: [`ACKickerP`](#s:ackicker.params).
- [**Output parameter groups**](#s:output.groups): [`ParticleP`](#s:particle.params), [`ReferenceP`](#s:ref.params), [`TwissP`](#s:twiss.params).

Example:
```{code} yaml
ack1:
  kind: ACKicker
  length: 0.3
  ACKickerP:
```

%---------------------------------------------------------------------------------------------------
(s:beambeam)=
### BeamBeam Element

A BeamBeam element defines the parameters of an oppositely moving "strong" beam that generates electromagnetic fields at the interaction point. This strong beam is assumed to have a three-dimensional (3D) Gaussian density distribution.

Element parameter groups associated with this element kind are:
- [**Floor-Tracking-Meta parameter groups**](#s:ftm.groups): [`FloorP`](#s:floor.params), [`MetaP`](#s:meta.params), 
  [`ShiftedFloorP`](#s:shifted.floor.params), [`TrackingP`](#s:tracking.params).
- [**Body parameter groups**](#s:body.groups): [`ApertureP`](#s:aperture.params), [`BodyShiftP`](#s:bodyshift.params).
- Beam-beam interaction parameters: [`BeamBeamP`](#s:beambeam.params).
- [**Output parameter groups**](#s:output.groups): [`ParticleP`](#s:particle.params), [`ReferenceP`](#s:ref.params), [`TwissP`](#s:twiss.params).

Example:
```{code} yaml
bb1:
  kind: BeamBeam
  BeamBeamP:
    sigma_x: 0.1e-3
    sigma_y: 0.1e-3
    sigma_z: 5.0e-2
    energy: 1.0e10
    N_particle: 1.0e11
```

The length of this element is considered to be zero so if `length` is specified, it must be zero.


%---------------------------------------------------------------------------------------------------
(s:beginningele)=
### BeginningEle Element

A `BeginningEle` element is used as the initial element at the start of a branch
and holds initial values for floor coordinates, reference parameters, etc.
If the beginning element (first element in the line)
is the destination element for some `Fork` element, and if this `Fork` element
has `ForkP.propagate_reference` set to true, it is optional that the first
element in the branch is a `BeginningEle` element. For all other branches,
the beginning element must be a `BeginningEle`.

Element parameter groups associated with this element kind are:
- [**Floor-Tracking-Meta parameter groups**](#s:ftm.groups): [`FloorP`](#s:floor.params), [`MetaP`](#s:meta.params), 
  [`ShiftedFloorP`](#s:shifted.floor.params), [`TrackingP`](#s:tracking.params).
- [**Body parameter groups**](#s:body.groups): [`ApertureP`](#s:aperture.params), [`BodyShiftP`](#s:bodyshift.params).
- Fork-from parameters: [`ForkFromP`](#s:fork.from.params). List of `Fork` elements forking to this element.
- [**Output parameter groups**](#s:output.groups): [`ParticleP`](#s:particle.params), [`ReferenceP`](#s:ref.params), [`TwissP`](#s:twiss.params).

The length of this element is considered to be zero so if `length` is specified, it must be zero.


%---------------------------------------------------------------------------------------------------
(s:bend)=
###  Bend Element

Dipole bend. The major difference between this element and other physical elements is that with
a `Bend` the curvilinear coordinate system is an arc with finite curvature and for the other elements
the curvilinear coordinate system is straight. 

Element parameter groups associated with this element kind are:
- [**Floor-Tracking-Meta parameter groups**](#s:ftm.groups): [`FloorP`](#s:floor.params), [`MetaP`](#s:meta.params), 
  [`ShiftedFloorP`](#s:shifted.floor.params), [`TrackingP`](#s:tracking.params).
- [**Body parameter groups**](#s:body.groups): [`ApertureP`](#s:aperture.params), [`BodyShiftP`](#s:bodyshift.params).
- [**Multipole parameter groups**](#s:multipole.groups): [`ElectricMultipoleP`](#s:elec.mult.params), [`MagneticMultipoleP`](#s:mag.mult.params).
- Bend parameters: [`BendP`](#s:bend.params).
- [**Output parameter groups**](#s:output.groups): [`ParticleP`](#s:particle.params), [`ReferenceP`](#s:ref.params), [`TwissP`](#s:twiss.params).

%---------------------------------------------------------------------------------------------------
(s:converter)=
### Converter Element

A Converter element represents a target (plate) onto which 
particles are slammed in order to generate
particles of a different type. For example, a tungsten plate which is bombarded with electrons to generate positrons.

Under Construction...

Element parameter groups associated with this element kind are:
- [**Floor-Tracking-Meta parameter groups**](#s:ftm.groups): [`FloorP`](#s:floor.params), [`MetaP`](#s:meta.params), 
  [`ShiftedFloorP`](#s:shifted.floor.params), [`TrackingP`](#s:tracking.params).
- [**Body parameter groups**](#s:body.groups): [`ApertureP`](#s:aperture.params), [`BodyShiftP`](#s:bodyshift.params).
- [**Multipole parameter groups**](#s:multipole.groups): [`ElectricMultipoleP`](#s:elec.mult.params), [`MagneticMultipoleP`](#s:mag.mult.params).
- Converter parameters: [`ConverterP`](#s:converter.params).
- [**Output parameter groups**](#s:output.groups): [`ParticleP`](#s:particle.params), [`ReferenceP`](#s:ref.params), [`TwissP`](#s:twiss.params).


%---------------------------------------------------------------------------------------------------
(s:crabcavity)=
### CrabCavity Element

A CrabCavity element is a zero length RF cavity that gives a longitudinal dependent
transverse kick. 

Element parameter groups associated with this element kind are:
- [**Floor-Tracking-Meta parameter groups**](#s:ftm.groups): [`FloorP`](#s:floor.params), [`MetaP`](#s:meta.params), 
  [`ShiftedFloorP`](#s:shifted.floor.params), [`TrackingP`](#s:tracking.params).
- [**Body parameter groups**](#s:body.groups): [`ApertureP`](#s:aperture.params), [`BodyShiftP`](#s:bodyshift.params).
- [**Multipole parameter groups**](#s:multipole.groups): [`ElectricMultipoleP`](#s:elec.mult.params), [`MagneticMultipoleP`](#s:mag.mult.params).
- RF parameters: [`RFP`](#s:rf.params).
- [**Output parameter groups**](#s:output.groups): [`ParticleP`](#s:particle.params), [`ReferenceP`](#s:ref.params), [`TwissP`](#s:twiss.params).

Example:
```{code} yaml
cc1:
  kind: CrabCavity
  RFP:
    frequency: 394.0e6 
    phase: 0.0
    voltage: 1.0e6
```

%---------------------------------------------------------------------------------------------------
(s:drift)=
### Drift Element

A `Drift` element is a space free and clear of any fields.

Element parameter groups associated with this element kind are:
- [**Floor-Tracking-Meta parameter groups**](#s:ftm.groups): [`FloorP`](#s:floor.params), [`MetaP`](#s:meta.params), 
  [`ShiftedFloorP`](#s:shifted.floor.params), [`TrackingP`](#s:tracking.params).
- [**Body parameter groups**](#s:body.groups): [`ApertureP`](#s:aperture.params), [`BodyShiftP`](#s:bodyshift.params).
- [**Output parameter groups**](#s:output.groups): [`ParticleP`](#s:particle.params), [`ReferenceP`](#s:ref.params), [`TwissP`](#s:twiss.params).

Example:
```{code} yaml
d01:
  kind: Drift
  length: 2.07
  MetaP:
    description: "Blueprint: 4596-32A"
```

%---------------------------------------------------------------------------------------------------
(s:egun)=
### EGun Element
An EGun element represents an electron gun and encompasses a region starting from the cathode where
the electrons are generated.

Under Construction...

Element parameter groups associated with this element kind are:
- [**Floor-Tracking-Meta parameter groups**](#s:ftm.groups): [`FloorP`](#s:floor.params), [`MetaP`](#s:meta.params), 
  [`ShiftedFloorP`](#s:shifted.floor.params), [`TrackingP`](#s:tracking.params).
- [**Body parameter groups**](#s:body.groups): [`ApertureP`](#s:aperture.params), [`BodyShiftP`](#s:bodyshift.params).
- [**Multipole parameter groups**](#s:multipole.groups): [`ElectricMultipoleP`](#s:elec.mult.params), [`MagneticMultipoleP`](#s:mag.mult.params).
- [**Output parameter groups**](#s:output.groups): [`ParticleP`](#s:particle.params), [`ReferenceP`](#s:ref.params), [`TwissP`](#s:twiss.params).


%---------------------------------------------------------------------------------------------------
(s:feedback)=
### Feedback Circuit Element

A `Feedback` element is an element used to simulate a feedback circuit.
It gathers information about particle trajectories from the inputs
and uses this
to either adjust beam trajectories in the outputs and/or adjust parameters in the outputs.
A feedback element could be used, for example, to simulate RF feedback systems or beam position
feedback, or cooling of a proton beam by a beam of electrons.

Under Construction...

Note: This element does not have a `length` nor an `s_position`.


%---------------------------------------------------------------------------------------------------
(s:fiducial)=
### Fiducial Element

A Fiducial element is used to fix the position and orientation of the reference orbit within the global
coordinate system at the location of the fiducial element. A fiducial element,
unlike a [`FloorShift`](#s:floorshift) element, will affect the global
floor coordinates of elements both upstream and downstream of the fiducial element.
See also the [`Patch`](#s:patch) element.

The length of this element is zero so if `length` is specified, it must be zero.
Like a `Marker`, the transfer map through this element is unity.

Element parameter groups associated with this element kind are:
- [**Floor-Tracking-Meta parameter groups**](#s:ftm.groups): [`FloorP`](#s:floor.params), [`MetaP`](#s:meta.params), 
  [`ShiftedFloorP`](#s:shifted.floor.params), [`TrackingP`](#s:tracking.params).
- [**Body parameter groups**](#s:body.groups): [`ApertureP`](#s:aperture.params), [`BodyShiftP`](#s:bodyshift.params).
- Coordinate set parameters: [`CoordinateSetP`](#s:coordinate.set.params). Sets coordinates used with `BodyShiftP`.
- [**Output parameter groups**](#s:output.groups): [`ParticleP`](#s:particle.params), [`ReferenceP`](#s:ref.params), [`TwissP`](#s:twiss.params).

For this element, `FloorP` and `ShiftedFloorP` parameter values will be the same.

%---------------------------------------------------------------------------------------------------
(s:floorshift)=
### FloorShift Element

A `FloorShift` element shifts the reference curve in the global coordinate system without
affecting particle tracking. That is, in terms of tracking, a `FloorShift` element is equivalent
to a `Marker` element where a particle's coordinates are unchanged going through the element.

A `FloorShift` element is useful, for example, in conjunction with a `Taylor` element to simulate
some section of a machine. The `Taylor` element gives the transport map through the machine section
and the `FloorShift` is used to correctly position the downstream lattice elements in the global
coordinate system.

Note: A `FloorShift` element, unlike a [`Fiducial`](#s:fiducial) element,
will affect the placement of downstream elements in the global
coordinate system but will have no effect on upstream elements.
See also the [`Patch`](#s:patch) element.

Element parameter groups associated with this element kind are:
- [**Floor-Tracking-Meta parameter groups**](#s:ftm.groups): [`FloorP`](#s:floor.params), [`MetaP`](#s:meta.params), 
  [`ShiftedFloorP`](#s:shifted.floor.params), [`TrackingP`](#s:tracking.params).
- [**Body parameter groups**](#s:body.groups): [`ApertureP`](#s:aperture.params), [`BodyShiftP`](#s:bodyshift.params).
- Coordinate set parameters: [`CoordinateSetP`](#s:coordinate.set.params). Sets coordinates used with `BodyShiftP`.
- [**Output parameter groups**](#s:output.groups): [`ParticleP`](#s:particle.params), [`ReferenceP`](#s:ref.params), [`TwissP`](#s:twiss.params).

For this element, `FloorP` and `ShiftedFloorP` parameter values will be the same.


%---------------------------------------------------------------------------------------------------
(s:foil)=
### Foil Element

A `Foil` element represents a planar sheet of material which can strip electrons from a particle. In
conjunction, there will be scattering of the particle trajectory as well as an associated energy loss.
Material that can strip electrons from a particle
will also cause energy loss and diffusion.

Under Construction...

Element parameter groups associated with this element kind are:
- [**Floor-Tracking-Meta parameter groups**](#s:ftm.groups): [`FloorP`](#s:floor.params), [`MetaP`](#s:meta.params), 
  [`ShiftedFloorP`](#s:shifted.floor.params), [`TrackingP`](#s:tracking.params).
- [**Body parameter groups**](#s:body.groups): [`ApertureP`](#s:aperture.params), [`BodyShiftP`](#s:bodyshift.params).
- Foil parameters: [`FoilP`](#s:foil.params).
- [**Output parameter groups**](#s:output.groups): [`ParticleP`](#s:particle.params), [`ReferenceP`](#s:ref.params), [`TwissP`](#s:twiss.params).


%---------------------------------------------------------------------------------------------------
(s:fork)=
### Fork Element

A Fork element marks the start of an alternative branch for the beam or for X-rays or
other particles generated by the beam to follow.
This element is used to connect lattice branches together.

A `Fork` element has zero length and must always have a [`ForkP`](#s:fork.params) parameter group.
Besides the `ForkP` documentation, see the [](#s:forking) section for more details.

Element parameter groups associated with this element kind are:
- [**Floor-Tracking-Meta parameter groups**](#s:ftm.groups): [`FloorP`](#s:floor.params), [`MetaP`](#s:meta.params), 
  [`ShiftedFloorP`](#s:shifted.floor.params), [`TrackingP`](#s:tracking.params).
- [**Body parameter groups**](#s:body.groups): [`ApertureP`](#s:aperture.params), [`BodyShiftP`](#s:bodyshift.params).
- Fork-from parameters: [`ForkFromP`](#s:fork.from.params). List of `Fork` elements forking to this element.
- Fork parameters: [`ForkP`](#s:fork.params). Required.
- [**Output parameter groups**](#s:output.groups): [`ParticleP`](#s:particle.params), [`ReferenceP`](#s:ref.params), [`TwissP`](#s:twiss.params).


%---------------------------------------------------------------------------------------------------
(s:girder)=
### Girder Element

A `Girder` element is a support structure that orients the elements that are attached to it in space. 
This element can be used to simulate any rigid support structure.
 
Element parameter groups associated with this element kind are:
- Coordinate set parameters: [`CoordinateSetP`](#s:coordinate.set.params). Sets coordinates used with `BodyShiftP`.
- Body shift parameters: [`BodyShiftP`](#s:bodyshift.params). Orientation of element.
- Floor parameters: [`FloorP`](#s:floor.params). Floor position and orientation without any `BodyShiftP` or supporting `Girder` alignment shifts.
- Girder parameters: [`GirderP`](#s:girder.params). List of supported elements.
- Meta parameters: [`MetaP`](#s:meta.params).
- Shifted floor parameters: [`ShiftedFloorP`](#s:shifted.floor.params). Floor position and orientation with `BodyShiftP` and/or supporting `Girder` alignment shifts included.

`Girder` elements live outside of the expanded lattice tree. In a PALS file, the girder elements
are specified in a `girders` node underneath the `PALS` node. Example:
```{code} yaml
PALS:
  girders:
    support1:
      kind: Girder
      GirderP:
        elements: Q1:Q5,sy7
    ...
```
In this example, a girder called `support1` supports lattice elements `Q1` and `Q5` and all
elements in between plus an element called `sy7`.

A `Girder` can support other `Girder` elements, which can in turn support other `Girder` elements, etc.
A circular chain of support is forbidden. A `Girder` can only support elements that have a
`BodyShiftP` parameter group. It is an error to name an element without a `BodyShiftP` group
directly. If a range such as `Q1:Q5`, or a name with wildcards, matches elements that do not
have a `BodyShiftP` group, this is not an error and those elements are dropped from the
girder's `supported` list.

How a `Girder` moves supported elements is as follows: 
The "nominal" orientation of a `Girder` is determined by the settings of the `CoordinateSetP`
parameter group. The settings of the `BodyShiftP` group then determine the change in position
and orientation of the `Girder` in the coordinate system set by the `CoordinateSetP`
parameters. This change in position and orientation can then be applied to all the supported elements
as documented in [](#s:girder.mis).

Note: `Girder` elements do not have a `length` nor an `s_position`.

After lattice expansion, a PALS compliant parser will construct for each `Girder` a `supported` 
output parameter listing the lattice elements and
`Girder`s it directly supports. Each lattice element is listed using
`{branch-name}>>{element-name}` with a value equal to the index of the element in the branch,
as in [`ForkFromP`](#s:fork.from.params). The lattice elements come first, in lattice order,
followed by the supported `Girder`s by name. Example:
```{code} yaml
support1:
  kind: Girder
  GirderP:
    elements: Q1:Q5,sy7,support2
  supported:
    - ring>>Q1: 12
    - ring>>D3: 13
    - ring>>Q5: 14
    - ring>>sy7: 31
    - support2
```

%---------------------------------------------------------------------------------------------------
(s:instrument)=
### Instrument Element

An Instrument element is a measurement element for diagnostics.

Under Construction...

Element parameter groups associated with this element kind are:
- [**Floor-Tracking-Meta parameter groups**](#s:ftm.groups): [`FloorP`](#s:floor.params), [`MetaP`](#s:meta.params), 
  [`ShiftedFloorP`](#s:shifted.floor.params), [`TrackingP`](#s:tracking.params).
- [**Body parameter groups**](#s:body.groups): [`ApertureP`](#s:aperture.params), [`BodyShiftP`](#s:bodyshift.params).
- [**Multipole parameter groups**](#s:multipole.groups): [`ElectricMultipoleP`](#s:elec.mult.params), [`MagneticMultipoleP`](#s:mag.mult.params).
- [**Output parameter groups**](#s:output.groups): [`ParticleP`](#s:particle.params), [`ReferenceP`](#s:ref.params), [`TwissP`](#s:twiss.params).


%---------------------------------------------------------------------------------------------------
(s:kicker)=
### Kicker Element

A Kicker element is an element that can deflect a beam transversely in both planes. 
It uses a zero-order (electric or magnetic) multipole field, determined by parameters in MagneticMultipoleP or ElectricMultipoleP such as Kn0, to deflect the beam in
horizontal and vertical directions.

Under Construction...

Element parameter groups associated with this element kind are:
- [**Floor-Tracking-Meta parameter groups**](#s:ftm.groups): [`FloorP`](#s:floor.params), [`MetaP`](#s:meta.params), 
  [`ShiftedFloorP`](#s:shifted.floor.params), [`TrackingP`](#s:tracking.params).
- [**Body parameter groups**](#s:body.groups): [`ApertureP`](#s:aperture.params), [`BodyShiftP`](#s:bodyshift.params).
- [**Multipole parameter groups**](#s:multipole.groups): [`ElectricMultipoleP`](#s:elec.mult.params), [`MagneticMultipoleP`](#s:mag.mult.params).
- [**Output parameter groups**](#s:output.groups): [`ParticleP`](#s:particle.params), [`ReferenceP`](#s:ref.params), [`TwissP`](#s:twiss.params).


%---------------------------------------------------------------------------------------------------
(s:marker)=
### Marker Element

A Marker element is a zero length element to mark a particular position.
The main purpose of this element is to name a position in the beamline.
`Marker` elements have a unit transport map. That is, a particle's phase space coordinates
are not altered with passage through the element.

Element parameter groups associated with this element kind are:
- [**Floor-Tracking-Meta parameter groups**](#s:ftm.groups): [`FloorP`](#s:floor.params), [`MetaP`](#s:meta.params), 
  [`ShiftedFloorP`](#s:shifted.floor.params), [`TrackingP`](#s:tracking.params).
- [`ForkFromP`](#s:fork.from.params): List of `Fork` elements forking to this element.
- [**Body parameter groups**](#s:body.groups): [`ApertureP`](#s:aperture.params), [`BodyShiftP`](#s:bodyshift.params).
- [**Output parameter groups**](#s:output.groups): [`ParticleP`](#s:particle.params), [`ReferenceP`](#s:ref.params), [`TwissP`](#s:twiss.params).

The `length` of this element must be zero.

`Marker` elements can be used, for example, to designate beam position monitor locations. In such
a case, the `BodyShiftP` parameter group can be used to misalign the BPM.


%---------------------------------------------------------------------------------------------------                      
(s:mask)=
### Mask Element

A Mask element defines an aperture where the mask area can essentially have an arbitrary shape.
It is a collimation element to remove unwanted particles.

Under Construction...

Element parameter groups associated with this element kind are:
- [**Floor-Tracking-Meta parameter groups**](#s:ftm.groups): [`FloorP`](#s:floor.params), [`MetaP`](#s:meta.params), 
  [`ShiftedFloorP`](#s:shifted.floor.params), [`TrackingP`](#s:tracking.params).
- [**Body parameter groups**](#s:body.groups): [`ApertureP`](#s:aperture.params), [`BodyShiftP`](#s:bodyshift.params).
- [**Multipole parameter groups**](#s:multipole.groups): [`ElectricMultipoleP`](#s:elec.mult.params), [`MagneticMultipoleP`](#s:mag.mult.params).
- [**Output parameter groups**](#s:output.groups): [`ParticleP`](#s:particle.params), [`ReferenceP`](#s:ref.params), [`TwissP`](#s:twiss.params).


%---------------------------------------------------------------------------------------------------
(s:match)=
### Match Element

A Match element is used to match the orbit, Twiss, and dispersion parameters
 between two locations.

Under Construction...

Element parameter groups associated with this element kind are:
- [**Floor-Tracking-Meta parameter groups**](#s:ftm.groups): [`FloorP`](#s:floor.params), [`MetaP`](#s:meta.params), 
  [`ShiftedFloorP`](#s:shifted.floor.params), [`TrackingP`](#s:tracking.params).
- [**Body parameter groups**](#s:body.groups): [`ApertureP`](#s:aperture.params), [`BodyShiftP`](#s:bodyshift.params).
- [**Output parameter groups**](#s:output.groups): [`ParticleP`](#s:particle.params), [`ReferenceP`](#s:ref.params), [`TwissP`](#s:twiss.params).

The length of this element is considered to be zero so if `length` is specified, it must be zero.


%---------------------------------------------------------------------------------------------------
(s:multipole)=
### Multipole Element

A general multipole element.  The fields are assumed to be uniform along the longitudinal direction,
and may contain (magnetic or electric) multipole contributions of any order.

Element parameter groups associated with this element kind are:
- [**Floor-Tracking-Meta parameter groups**](#s:ftm.groups): [`FloorP`](#s:floor.params), [`MetaP`](#s:meta.params), 
  [`ShiftedFloorP`](#s:shifted.floor.params), [`TrackingP`](#s:tracking.params).
- [**Body parameter groups**](#s:body.groups): [`ApertureP`](#s:aperture.params), [`BodyShiftP`](#s:bodyshift.params).
- [**Multipole parameter groups**](#s:multipole.groups): [`ElectricMultipoleP`](#s:elec.mult.params), [`MagneticMultipoleP`](#s:mag.mult.params).
- [**Output parameter groups**](#s:output.groups): [`ParticleP`](#s:particle.params), [`ReferenceP`](#s:ref.params), [`TwissP`](#s:twiss.params).


%---------------------------------------------------------------------------------------------------
(s:octupole)=
### Octupole Element

An `Octupole` is an element whose major field has a cubic field dependence with transverse offset.
Both electric and magnetic fields can be defined and additional multipole contributions are allowed.
In terms of functionality, an `Octupole` is equivalent to a [`Multipole`](#s:multipole) element.

Element parameter groups associated with this element kind are:
- [**Floor-Tracking-Meta parameter groups**](#s:ftm.groups): [`FloorP`](#s:floor.params), [`MetaP`](#s:meta.params), 
  [`ShiftedFloorP`](#s:shifted.floor.params), [`TrackingP`](#s:tracking.params).
- [**Body parameter groups**](#s:body.groups): [`ApertureP`](#s:aperture.params), [`BodyShiftP`](#s:bodyshift.params).
- [**Multipole parameter groups**](#s:multipole.groups): [`ElectricMultipoleP`](#s:elec.mult.params), [`MagneticMultipoleP`](#s:mag.mult.params).
- [**Output parameter groups**](#s:output.groups): [`ParticleP`](#s:particle.params), [`ReferenceP`](#s:ref.params), [`TwissP`](#s:twiss.params).

Example:
```{code} yaml
oct01w:
  kind: Octupole
  length: 0.4
  MagneticMultipoleP:
    Kn3: 1.0
```

%---------------------------------------------------------------------------------------------------
(s:patch)=
### Patch Element

A Patch element is an element used to shift the reference orbit and time. 
A common application of this element is to orient two lines with respect 
to each other. For example,
to orient an injection line with the ring it is injecting into.

Under Construction...

Element parameter groups associated with this element kind are:
- [**Floor-Tracking-Meta parameter groups**](#s:ftm.groups): [`FloorP`](#s:floor.params), [`MetaP`](#s:meta.params), 
  [`ShiftedFloorP`](#s:shifted.floor.params), [`TrackingP`](#s:tracking.params).
- Aperture parameters: [`ApertureP`](#s:aperture.params).
- Patch parameters: [`PatchP`](#s:patch.params). Exit coordinates with respect to entrance coordinates.
- [**Output parameter groups**](#s:output.groups): [`ParticleP`](#s:particle.params), [`ReferenceP`](#s:ref.params), [`TwissP`](#s:twiss.params).

Note: For `Patch` elements there are no  `BodyShiftP` and/or `Girder` shifts so `ShiftedFloorP` will
have the same parameter values as `FloorP`.

%---------------------------------------------------------------------------------------------------
(s:placeholder)=
### Placeholder Element

Placeholder element used for bookkeeping when constructing the expanded lattice.
This element has zero length and does nothing.
This element can be used as a [`base_item`](#s:placement) element for [superpositions](#s:superposition). 
Additionally, this element can be used, for example, to denote an invalid element in the internal
structures defined by a program.

`Placeholder` elements present in a PALS file will, as a part of lattice expansion, be removed.
That is, `Placeholder` elements will never be present in the final expanded lattice and
tracking through a `Placeholder` will never be needed. 
The exception is that a PALS compliant parser will place a `Placeholder` element at the end of all 
branches to hold the final floor position and reference parameters (energy, species, etc.).
This element will be called `branch_end`.

Except for `branch_end`, the `Placeholder` element does not have any associated parameter groups.
The `branch_end` element has [`FloorP`](#s:floor.params) and [`ReferenceP`](#s:ref.params)
groups to hold the final floor position and reference parameters.
For other purposes, for example, to mark reference points, [Marker](#s:marker) elements may be used.


%---------------------------------------------------------------------------------------------------
(s:quadrupole)=
### Quadrupole Element

A `Quadrupole` is an element whose major field has a linear field dependence with transverse offset.
Both electric and magnetic fields can be defined and the field is not restricted to be linear.
In terms of functionality, a `Quadrupole` is equivalent to a [`Multipole`](#s:multipole) element.

Element parameter groups associated with this element kind are:
- [**Floor-Tracking-Meta parameter groups**](#s:ftm.groups): [`FloorP`](#s:floor.params), [`MetaP`](#s:meta.params), 
  [`ShiftedFloorP`](#s:shifted.floor.params), [`TrackingP`](#s:tracking.params).
- [**Body parameter groups**](#s:body.groups): [`ApertureP`](#s:aperture.params), [`BodyShiftP`](#s:bodyshift.params).
- [**Multipole parameter groups**](#s:multipole.groups): [`ElectricMultipoleP`](#s:elec.mult.params), [`MagneticMultipoleP`](#s:mag.mult.params).
- [**Output parameter groups**](#s:output.groups): [`ParticleP`](#s:particle.params), [`ReferenceP`](#s:ref.params), [`TwissP`](#s:twiss.params).

Example:
```{code} yaml
q01w:
  kind: Quadrupole
  length: 0.6
  MagneticMultipoleP:
    Kn1: 0.37
```


%---------------------------------------------------------------------------------------------------
(s:reference.change)=
### ReferenceChange Element

A `ReferenceChange` element is used to adjust reference parameters at any location in a branch.
These adjusted reference parameters will then be used to calculate the reference parameters for
the downstream elements of the `ReferenceChange` element.

Element parameter groups associated with this element kind are:
- [**Floor-Tracking-Meta parameter groups**](#s:ftm.groups): [`FloorP`](#s:floor.params), [`MetaP`](#s:meta.params), 
  [`ShiftedFloorP`](#s:shifted.floor.params), [`TrackingP`](#s:tracking.params).
- Reference change parameters: [`ReferenceChangeP`](#s:ref.change.params). Reference parameters adjustments.
- [**Output parameter groups**](#s:output.groups): [`ParticleP`](#s:particle.params), [`ReferenceP`](#s:ref.params), [`TwissP`](#s:twiss.params).


%---------------------------------------------------------------------------------------------------
(s:rfcavity)=
### RFCavity Element

An `RFCavity` element represents an RF cavity that accelerates or decelerates, and focuses or defocuses, a charged particle beam longitudinally and transversely using RF fields.

Under Construction...

Element parameter groups associated with this element kind are:
- [**Floor-Tracking-Meta parameter groups**](#s:ftm.groups): [`FloorP`](#s:floor.params), [`MetaP`](#s:meta.params), 
  [`ShiftedFloorP`](#s:shifted.floor.params), [`TrackingP`](#s:tracking.params).
- [**Body parameter groups**](#s:body.groups): [`ApertureP`](#s:aperture.params), [`BodyShiftP`](#s:bodyshift.params).
- [**Multipole parameter groups**](#s:multipole.groups): [`ElectricMultipoleP`](#s:elec.mult.params), [`MagneticMultipoleP`](#s:mag.mult.params).
- RF parameters: [`RFP`](#s:rf.params).
- Solenoid parameters: [`SolenoidP`](#s:solenoid.params).
- [**Output parameter groups**](#s:output.groups): [`ParticleP`](#s:particle.params), [`ReferenceP`](#s:ref.params), [`TwissP`](#s:twiss.params).

Note: Multipole and `SolenoidP` parameters represent DC fields. A common example is a DC solenoid
field which helps focusing.


%---------------------------------------------------------------------------------------------------
(s:screen)=
### Screen Element

A Screen element is a transverse profile monitor that records a two-dimensional image of
the {math}`x`-{math}`y` distribution of a particle beam. Examples are scintillating (YAG) and
optical transition radiation (OTR) screens.

Element parameter groups associated with this element kind are:
- [**Floor-Tracking-Meta parameter groups**](#s:ftm.groups): [`FloorP`](#s:floor.params), [`MetaP`](#s:meta.params), 
  [`ShiftedFloorP`](#s:shifted.floor.params), [`TrackingP`](#s:tracking.params).
- [**Body parameter groups**](#s:body.groups): [`ApertureP`](#s:aperture.params), [`BodyShiftP`](#s:bodyshift.params).
- Screen parameters: [`ScreenP`](#s:screen.params). Image size, pixel size, and image mirroring.
- [**Output parameter groups**](#s:output.groups): [`ParticleP`](#s:particle.params), [`ReferenceP`](#s:ref.params), [`TwissP`](#s:twiss.params).

The length of this element is considered to be zero so if `length` is specified, it must be zero.

%---------------------------------------------------------------------------------------------------
(s:sextupole)=
### Sextupole Element

A `Sextupole` is an element whose major field has a quadratic field dependence with transverse offset.
Both electric and magnetic fields can be defined and additional multipole contributions are allowed.
In terms of functionality, a `Sextupole` is equivalent to a [`Multipole`](#s:multipole) element.

Element parameter groups associated with this element kind are:
- [**Floor-Tracking-Meta parameter groups**](#s:ftm.groups): [`FloorP`](#s:floor.params), [`MetaP`](#s:meta.params), 
  [`ShiftedFloorP`](#s:shifted.floor.params), [`TrackingP`](#s:tracking.params).
- [**Body parameter groups**](#s:body.groups): [`ApertureP`](#s:aperture.params), [`BodyShiftP`](#s:bodyshift.params).
- [**Multipole parameter groups**](#s:multipole.groups): [`ElectricMultipoleP`](#s:elec.mult.params), [`MagneticMultipoleP`](#s:mag.mult.params).
- [**Output parameter groups**](#s:output.groups): [`ParticleP`](#s:particle.params), [`ReferenceP`](#s:ref.params), [`TwissP`](#s:twiss.params).

Example:
```{code} yaml
s01w:
  kind: Sextupole
  length: 0.5
  MagneticMultipoleP:
    Kn2: 0.28
```


%---------------------------------------------------------------------------------------------------
(s:solenoid)=
### Solenoid Element

A `Solenoid` is an element whose magnetic field is dominated by a field whose direction is aligned with the magnetic axis.
Additional magnetic (or electric) multipole contributions are allowed.

Element parameter groups associated with this element kind are:
- [**Floor-Tracking-Meta parameter groups**](#s:ftm.groups): [`FloorP`](#s:floor.params), [`MetaP`](#s:meta.params), 
  [`ShiftedFloorP`](#s:shifted.floor.params), [`TrackingP`](#s:tracking.params).
- [**Body parameter groups**](#s:body.groups): [`ApertureP`](#s:aperture.params), [`BodyShiftP`](#s:bodyshift.params).
- [**Multipole parameter groups**](#s:multipole.groups): [`ElectricMultipoleP`](#s:elec.mult.params), [`MagneticMultipoleP`](#s:mag.mult.params).
- Solenoid parameters: [`SolenoidP`](#s:solenoid.params).
- [**Output parameter groups**](#s:output.groups): [`ParticleP`](#s:particle.params), [`ReferenceP`](#s:ref.params), [`TwissP`](#s:twiss.params).

Example:
```{code} yaml
sol01w:
  kind: Solenoid  
  length: 3.74
  SolenoidP:   
    Ksol: -0.15
```

%---------------------------------------------------------------------------------------------------
(s:taylor)=
### Taylor Element

A Taylor element is a Taylor map that maps the input orbital phase space and possibly spin coordinates
of a particle at the entrance end of the element to the output orbital phase space and spin coordinates at the exit
end of the element. 

Under Construction...

Element parameter groups associated with this element kind are:
- [**Floor-Tracking-Meta parameter groups**](#s:ftm.groups): [`FloorP`](#s:floor.params), [`MetaP`](#s:meta.params), 
  [`ShiftedFloorP`](#s:shifted.floor.params), [`TrackingP`](#s:tracking.params).
- [**Body parameter groups**](#s:body.groups): [`ApertureP`](#s:aperture.params), [`BodyShiftP`](#s:bodyshift.params).
- Taylor map parameters: [`TaylorP`](#s:taylor.params). Orbital and spin Taylor map.
- [**Output parameter groups**](#s:output.groups): [`ParticleP`](#s:particle.params), [`ReferenceP`](#s:ref.params), [`TwissP`](#s:twiss.params).

The length of this element is considered to be zero so if `length` is specified, it must be zero.


%---------------------------------------------------------------------------------------------------
(s:unionele)=
### UnionEle Element

The `UnionEle` element holds a set of overlapping elements.

Element parameter groups associated with this element kind are:
- [**Floor-Tracking-Meta parameter groups**](#s:ftm.groups): [`FloorP`](#s:floor.params), [`MetaP`](#s:meta.params), 
  [`ShiftedFloorP`](#s:shifted.floor.params), [`TrackingP`](#s:tracking.params).
- [**Body parameter groups**](#s:body.groups): [`ApertureP`](#s:aperture.params), [`BodyShiftP`](#s:bodyshift.params).
- [**Output parameter groups**](#s:output.groups): [`ParticleP`](#s:particle.params), [`ReferenceP`](#s:ref.params), [`TwissP`](#s:twiss.params).

Additionally, the `UnionEle` element has an `elements` subnode. This is a list of contained elements.
The order of the list is not important but may give a hint as to how elements are aligned longitudinally.

For each element contained in the `UnionEle`, the nominal position of the contained element is
such that the center of the contained element is at the center of the `UnionEle` with the
body coordinates of the contained element aligned with the body coordinates of the `UnionEle`.
Any contained element can be shifted from the nominal position by setting the contained element's
`BodyShiftP` parameters. The entire collection of elements can be oriented using the `UnionEle`'s
`BodyShiftP` parameters.

Example:
```{code} yaml
Sa:
  kind: Solenoid  
  length: 1.3
    ...

Ra:
  kind: RFCavity
  BodyShiftP:       # Orient the RFCavity
    y_rot: 0.012
    ...

MMM:
  kind: UnionEle
  length: 2.1
  BodyShiftP:           # The UnionEle itself can be oriented.
    ...
  elements:
    - Sa:
        BodyShiftP:       # Orient the Solenoid
          x_offset: 0.03
    - Ra
```

Note: `UnionEle` shares the feature of describing elements that overlap physically, 
together with the [`placement`](#s:placement) construct within a `BeamLine` and the
[`superposition`](#s:superposition) construct.


%---------------------------------------------------------------------------------------------------
(s:wiggler)=
### Wiggler Element
A Wiggler element consists of a periodic array of alternating bending magnets. From a particle tracking perspective, 
it is equivalent to an undulator. Hereafter, the term "wiggler" will be used to denote either a wiggler or an undulator.

Under Construction...

Element parameter groups associated with this element kind are:
- [**Floor-Tracking-Meta parameter groups**](#s:ftm.groups): [`FloorP`](#s:floor.params), [`MetaP`](#s:meta.params), [`ShiftedFloorP`](#s:shifted.floor.params), [`TrackingP`](#s:tracking.params).
- [**Body parameter groups**](#s:body.groups): [`ApertureP`](#s:aperture.params), [`BodyShiftP`](#s:bodyshift.params).
- [**Multipole parameter groups**](#s:multipole.groups): [`ElectricMultipoleP`](#s:elec.mult.params), [`MagneticMultipoleP`](#s:mag.mult.params).
- [**Output parameter groups**](#s:output.groups): [`ParticleP`](#s:particle.params), [`ReferenceP`](#s:ref.params), [`TwissP`](#s:twiss.params).

%---------------------------------------------------------------------------------------------------
(s:wire)=
### Wire Element

A Wire element is a wire scanner: a transverse profile monitor that moves a thin wire across a
particle beam to measure a one-dimensional projection of the transverse distribution.

Element parameter groups associated with this element kind are:
- [**Floor-Tracking-Meta parameter groups**](#s:ftm.groups): [`FloorP`](#s:floor.params), [`MetaP`](#s:meta.params), 
  [`ShiftedFloorP`](#s:shifted.floor.params), [`TrackingP`](#s:tracking.params).
- [**Body parameter groups**](#s:body.groups): [`ApertureP`](#s:aperture.params), [`BodyShiftP`](#s:bodyshift.params).
- Wire parameters: [`WireP`](#s:wire.params). Wire angle, scan range, scan positions, and wire diameter.
- [**Output parameter groups**](#s:output.groups): [`ParticleP`](#s:particle.params), [`ReferenceP`](#s:ref.params), [`TwissP`](#s:twiss.params).

The length of this element is considered to be zero so if `length` is specified, it must be zero.
