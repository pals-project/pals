(c:multipass)=
# Multipass

By default, elements in a lattice are considered to be physically distinct from each other
even if they have the same name.
For example:
```{code} yaml
- this_line:
    kind: BeamLine
    line:
      - EleA
      - EleA
```
In this example, the two `EleA` elements are considered to be physically distinct. 

However, there are cases where sets of elements in a lattice represent the same physical element.
Consider the Energy Recovery Linac (ERL) example shown in {numref}`f:erl`.
```{figure} figures/erl.svg
:width: 70%
:name: f:erl

Example Energy Recovery Linac (ERL): Particle beams are injected
into the linac line from the injection line. After acceleration from the linac, the beams
are transferred through the arc back to the linac where they are decelerated to recover
their energy and then transferred to the dump line.
```

In this example, a particle beam will:
```
1. travel through the injection line, 
2. accelerate while traveling through the linac line,
3. travel through the arc line back to the linac line,
4. decelerate (energy recover) through the linac line,
5. get dumped into the dump line.
```
Beams on their journey travel through the linac twice and thus elements in the linac will show
up in the [expanded lattice](#s:expansion.intro) twice. 
To mark pairs of elements in the lattice as the same physical element, 
PALS has the [`multipass`](#s:beamline.components) flag which can be applied to beam lines. 
The ERL may then be constructed like:
```{code} yaml
- inj_line:
    kind: BeamLine
    line: 
       ...

- dump_line:
    kind: BeamLine
    line:
      ...

- arc_line:
    kind: BeamLine
    line:
      ...

- linac_line:
    kind: BeamLine
    multipass: true
    line:
      - cavityA
      - cavityA

- erl_line:
    kind: BeamLine
    line:
      - inj_line
      - linac_line
      - arc_line
      - linac_line
      - dump_line

- erl:
    kind: Lattice
    branches:
      - erl_line
```
Here, for purposes of illustration, the `linac_line` has two elements both named `cavityA`.
Each of these elements is considered distinct from each other. However,
when the `erl` lattice is expanded, `cavityA` will appear four times:
```{code}
inj_line..., cavityA, cavityA, arc_line..., cavityA, cavityA, dump_line...
             (1)      (2)                   (1)      (2)
Index        [1]      [1]                   [2]      [2]
```
Each physical `cavityA` element appears twice in the expanded line. Explicitly, the two `cavityA`
elements that are marked with a `(1)` underneath them represent the first of the `cavityA`
elements in `linac_line` and the two that are marked with a `(2)` underneath them represent second
`cavityA` element in `linac_line`. The indices in square brackets `[]` are the "multipass index" and
indicate the number of times the particle traveling through the line will have gone through the
physical element in question.
In a more complicated situation where the `linac_line` is traversed {math}`N` times,
the two physical `cavityA` elements will each appear {math}`N` times in the expanded line.
Sets of lattice elements that represent the same physical element are called "physical element" sets.

The procedure for how to group lattice elements into physical element sets is as follows. 
For any given element in the lattice, this element has some line it
came from. Call this line {math}`L_0`. The {math}`L_0` line in turn may have been contained 
in some other line {math}`L_1`, etc. 
The chain of lines {math}`L_0`, {math}`L_1`, ..., {math}`L_n` ends at some point and the last (top) line
{math}`L_n` will be one of the root lines used for a lattice branch. 
For any given element in the lattice, starting with {math}`L_0` and proceeding upwards through the
chain, let {math}`L_m` be the *first* line in the chain that is marked as `multipass`. If no such
line exists for a given element, that element has no associated physical elements. 
For elements that have an associated {math}`L_m` multipass line, 
all elements that have a common {math}`L_m` line and have the same
element index[^foot-ix] when {math}`L_m` is expanded are taken to represent the same physical element.
In the example above, the chain for both `cavityA` physical elements is 
```{code} yaml
linac_line, erl_line
```
and `linac_line` is the {math}`L_m` line (*first* line in the chain that is marked as `multipass`) for both.

A reference may be set for a multipass `BeamLine` with the `multipass_ref`
[component](#s:beamline.components) of the line. The reference consists of a reference species
and a reference momentum. The momentum is given with either `multipass_ref.pc` or
`multipass_ref.E_tot`, and it is an error to set both. The species is needed since the
conversion between normalized strengths and fields depends upon the species charge, and the
conversion from `E_tot` to `pc` depends upon the species mass.
This reference is used to convert normalized strengths, such as
`MagneticMultipoleP.Kn1`, given in the definitions of the line's elements into the physical
fields, such as `MagneticMultipoleP.Bn1`, that are shared by the elements of each physical element set.
This reference has no other effect on the lattice. The reference set is for the upstream end
of the line. Within the line it is propagated from element to element in the same way as during
branch expansion, so it can change at elements such as an `RFCavity` or a `ReferenceChange`.
The reference used for the conversions of a physical element set is called the
**multipass reference** of the set. It is chosen for the set as a whole and not element by element.
For each element of the set, the first line in the element's chain {math}`L_0`, {math}`L_1`, ...
that is marked `multipass` and has `multipass_ref` set gives a reference at the element. If any
element of the set gets a reference in this way, that reference is the multipass reference of the
whole set, including the elements whose chains have no line with `multipass_ref` set. If no element
of the set gets a reference in this way, the multipass reference is the reference species and
momentum computed during branch expansion for the element of the set with a `multipass_index`
(see below) of 1. This element is called the **fiducial** element of the set.
If `multipass_ref` is set but does not set the species, or sets neither `pc` nor `E_tot`,
the part not set defaults to the reference species or `pc` computed during branch expansion at
the upstream end of the first instance of the line in the branch's element list. If the line
appears in more than one branch, it is an error if these defaults differ from branch to branch.
For example:
```{code} yaml
- qA:
    kind: Quadrupole
    length: 0.3
    MagneticMultipoleP:
      Kn1: 0.8

- recirc_line:
    kind: BeamLine
    multipass: true
    multipass_ref:
      E_tot: 1.7e9    # Reference for converting qA's Kn1 to Bn1.
    line:
      - qA
```
Here the shared `Bn1` of `qA` is computed from `Kn1` using a reference total energy of 1.7 GeV.
Since `multipass_ref.species` is not set, the reference species is the one computed during
branch expansion at the upstream end of the first instance of `recirc_line`.

A physical element set has a single conversion factor between normalized strengths and fields.
That is, the multipass reference must be the same for all the elements of the set, including
elements in different branches. Any situation where this reference is ambiguous is an error. For example,
if the line that sets the reference contains two copies of the {math}`L_m` line with an `RFCavity`
in between that changes the reference energy, the two copies of an element of the {math}`L_m` line
get different references and this is an error. Similarly, it is an error if different lines in the
chains of the elements of a set give different references, or if, when there is no such line, the
elements of a set that spans several branches and have a `multipass_index` of 1 have different
reference species or momenta.

The elements of a physical element set share their physical fields. These include the
magnetic and electric multipole fields, such as `MagneticMultipoleP.Bn1`. Setting a field in one
element of the set sets it in all of them. For example,
if a quadrupole is in a multipass line, a [`set`](#s:set) of `Bn1` in the quadrupole's second pass
element also changes `Bn1` in its first pass element. Normalized strengths, such as `MagneticMultipoleP.Kn1`, are not shared.
They are computed from the shared field and the reference species and momentum of each element,
so they will differ from pass to pass when the reference energy differs.
A bend is the reverse case. Its reference geometry, given by `BendP.g_ref`, `BendP.angle_ref`, and
`BendP.radius_ref`, is the physical geometry of the element and is shared by the elements of the
set. `BendP.Bn0_ref` is not shared. It is computed from the shared `g_ref` and the reference species
and momentum of each element, so it will differ from pass to pass when the reference energy
differs. A `Bn0_ref` given in the definition is converted to `g_ref` using the multipass reference.
If the bend's [`Kn0_from_g_ref`](#s:bend.params) is `true` and neither `Kn0` nor `Bn0` is set,
the default `Kn0` is computed from `g_ref` using the multipass reference, the same reference used
to convert normalized strengths to fields. That `Kn0` is converted to the shared `Bn0`, and the
`Kn0` of each element is then computed from `Bn0` like any other normalized strength.
A normalized strength set in any element of a physical element set, whether by a [`set`](#s:set)
or by a [controller](#s:controller), is converted to the shared field using the multipass
reference. For example, a `set` of `qA>Kn1` sets the shared `Bn1` to the field that gives that
`Kn1` at the multipass reference, which, without `multipass_ref`, is the reference of the fiducial
element. The `Kn1` of each element of the set is then computed from `Bn1` and that element's own
reference. Each element in the expanded lattice has its own reference species and momentum,
independent of any reference set for a multipass `BeamLine`, and that reference is the one used
for all other conversions for that element.

During branch expansion, a PALS compliant parser marks each element of a physical element set
with a `multipass_index` component. The elements of a set are grouped by branch, and within each
branch they are indexed 1, 2, 3, ... in the order of the branch's element list (the order in which
a particle goes through them when tracking). For example, in the colliding beam machine described
below, each physical element set has two elements, one in each ring's branch, and both get index 1.

The elements of a physical element set do not have to all be in the same lattice branch.
For example, in a colliding beam machine with two intersecting rings, the machine can be
represented with two branches, one for each ring. The interaction region where
both beams are passing through common elements can be a beam line that
is marked multipass. In this case, physical element sets will all have two elements, one from each branch.
Since the two elements of each set are in different branches, both have a `multipass_index` of 1.

It is important to note that the [floor](#s:floor) coordinates of the elements in a physical 
element set are not constrained by the `multipass` construction to be the same. 
It is up to the lattice designer to make
sure that the floor positions of the elements in the set make sense (that is, are all the same).

[^foot-ix]: For a given line the
element index with respect to that line is 1 for the first element in the expanded line, the second
element has index 2, etc.

