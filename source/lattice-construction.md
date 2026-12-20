(c:lattice-construct)=
# Lattice Construction

A "lattice" is the root structure in PALS holding the information about a
"machine". A machine may be as simple as a line of elements (like the elements of a Linac) or
as complicated as an entire accelerator complex with multiple storage rings, Linacs, transfer
lines, etc.

%---------------------------------------------------------------------------------------------------
(s:lattice.construct)=
## Constructing a Lattice

A lattice contains a set of "branches". 
A branch holds an ordered array of lattice elements
that gives the sequence of elements to be tracked through. 
A branch can represent something like a storage ring, transfer line or Linac.

A lattice is instantiated using `Lattice` as a `kind` with a `branches` list of branches.
Example:
```{code} yaml
- my_lattice:
    kind: Lattice
    branches:
      - line1    # line1 is the root beamline for the branch.
      - line2:
          inherit: that_ring    # Inherit from that_ring BeamLine
          periodic: true
```
Each branch is instantiated from a [`BeamLine`](#s:beamline.components) that is called the `root BeamLine`.
In this example, two `Branches` named `line1` and `line2` will be created when the lattice
is [expanded](#s:expansion.intro). The root beamline of `line1` is the `BeamLine` named `line1`
and the root beamline of `line2` is the `BeamLine` named `that_ring`.
Branches created due to `Fork` elements also have root `BeamLines`. `Branches` specified
in the `Lattice` structure are called `root branches` of the `lattice`. Non-root branches
are those branches created due to `Fork` elements.

A branch has the optional components
```{code} yaml
inherit:  # [string] Optional. Name of the root BeamLine for the branch. Default is the name of the Branch.
periodic: # [logical] Optional. Are orbit and Twiss parameters periodic? 
          #   Default is the setting of the root BeamLine.
```
The setting of `periodic` for a `Branch` overrides the setting of `periodic`
set in the root `BeamLine`. See [](#s:beamline.components) for documentation of `periodic`.

%---------------------------------------------------------------------------------------------------
(s:branch.expand)=
## Branch Expansion

`Branch expansion` is the process, starting from the root `BeamLine`
of a branch, of constructing the ordered list of lattice elements contained in that branch.
That is, the definitions
of any sublines are substituted into the branch and if the sublines have sublines, this process
is repeated until there are no sublines left.

Branch expansion includes [line item placement](#s:placement). The last step of branch
expansion is [superposition](#s:superposition) specified by any `superimpose` constructs
in the `facility` list. Where placement or superposition positions an element other than with its
entrance end at the exit end of the preceding element, the parser records the position of the element
in its [`PlacementP`](#s:placement.params) parameter group.

The {math}`s`-positions of the elements are calculated when needed for superposition or any
other calculation.

The first element of a branch must be a `BeginningEle` element, with the one exception given
below, and the expanded branch contains at most this one `BeginningEle`. When expanding to form a
branch, a `BeginningEle` that ends up as the first element of the branch is kept, whether it comes from the root `BeamLine` or from a
subline. Every other `BeginningEle` is dropped.
The one exception that a `BeginningEle` 
element must be at the start of a branch is if there is a `Fork` element forking to the beginning of the
branch and `ForkP.propagate_reference` of the fork element is `true`. In this case, a `BeginningEle`
element is not needed to set the beginning reference parameters of the branch but the first element
must be an element that can be pointed to by a `Fork` element (see [](#s:forking)).

A PALS compliant parser will place a `Placeholder` element at the
end to hold the final floor position and reference parameters (energy, species, etc.).
This element will be named `branch_end`. This element exists before any superpositions so that
a superposition can reference this element. If a superimposed element has its downstream end
extending past the extent of the branch, the `branch_end` element is repositioned to the new end
of the branch. That is, the `branch_end` element is always at the end of the branch list of 
elements, and its `PlacementP` is set so that its base element is the element whose exit end
has the largest {math}`s`-position, with `from_point` set to `EXIT_END` and an `offset` of zero.

During branch expansion, a PALS compliant parser also marks the elements of multipass lines with
their `multipass_index` (see [](#c:multipass)).

In any region of a `Branch` where the elements are not directionally reversed,
a PALS-compliant parser will order the elements in the branch list such that
the longitudinal positions at their upstream ends are in increasing {math}`s`-position.
Since element lengths vary from element to element, the downstream {math}`s`-positions may
not be ordered. 

If two elements have the same upstream {math}`s`-position but differing lengths,
the element with the smaller length will be first in the `Branch` list so that the downstream
{math}`s`-positions of these two elements are in increasing {math}`s`. If the two elements
have the same length, the order in the `Branch` list will, if there is no superposition involved,
preserve the order from the elements as listed in the `BeamLine` from which the `Branch` is constructed. 
The order if there is superposition involved is detailed in the [](#s:superposition) section.

For a region where the elements are directionally
reversed, the downstream ends of the elements will be ordered in increasing {math}`s`-position.
If two elements in such a region have the same downstream {math}`s`-position but differing lengths,
the element with the larger length will be first in the `Branch` list so that the upstream
{math}`s`-positions of these two elements are in increasing {math}`s`. If the two elements
have the same length, the ordering is as for a region that is not reversed.
This mandate on element ordering ensures that the order of elements in a directionally reversed
`BeamLine` is always the reverse of the order of elements in the non-reversed `BeamLine`.

%---------------------------------------------------------------------------------------------------
(s:lattice.expand)=
## Lattice Expansion

"Lattice expansion" is the process of creating 
a "finished" lattice structure with all branches expanded and all computable parameters computed.
Note that it may well be that not all computations can be done. For example, if the beginning reference
energy is not set, the reference energy throughout the lattice cannot be computed and any
calculations depending upon the reference energy cannot be done. A PALS compliant parser will flag
such problems.

The lattice expansion procedure is:

* Start with the root PALS file and construct an information tree that contains all the data from
any [`include`](#s:includefiles) and [`load`](#s:load) files.
This is the base tree for the lattice expansion.

* Go through the `facility` list in order and evaluate 
  [immediate expressions](#s:expressions) and execute any `set` commands.
  [Deferred expressions](#s:expressions) (including controller expressions) are not evaluated
  as part of this walk. Instead, they are evaluated lazily: a deferred expression is evaluated
  only when its value is needed, for example by an immediate expression that names a variable or
  element parameter defined with a deferred expression. Such an evaluation sees the lattice as
  it stands at that point in the walk (see [](#s:expressions)).
  Controllers are evaluated together with deferred expressions. When a parameter controlled
  by `ABSOLUTE` controllers is used, the controllers defined up to that point that control it
  are evaluated and the parameter is set from them (see [controlled parameters](#s:controlled.use)).
  Any `superimpose` nodes are not applied here but are applied at the end of
  [branch expansion](#s:branch.expand).

  Set commands can only act on the parameters that have been defined up to that point in the 
  `facility` list. For example:
  ```{code} yaml
  PALS:
    facility:
      - Q1:                       # Defined before the set
          kind: Quadrupole

      - set:
          parameter: Q.*>MagneticMultipoleP.Kn0
          value: PARAMETER + 0.02

      - Q2:                       # Defined after the set
          kind: Quadrupole
  ```
  In this case since `Q2` is defined after the set, its `MagneticMultipoleP.Kn0` value is not affected
  by the set.

  Note: Some parameter values may not be calculable when an expression is evaluated. 
  If the expression value uses such a parameter, this is an error. For example:
  ```{code} yaml
  PALS:
    facility:
      - Q1:                       # Defined before the set
          kind: Quadrupole
          MagneticMultipoleP:
            Ks1: 0.34

      - set:
          parameter: Q2>MagneticMultipoleP.Bs1
          value: Q1>MagneticMultipoleP.Bs1        # Error! Bs1 not well defined!
  ```
  Here the value of `Ks1` of element `Q1` is set in the element definition
  and eventually the value of `Bs1` will be calculated based on the value of `Ks1`. 
  But this calculation depends upon the reference momentum which is not
  yet known. Therefore `Bs1` is unknown when the `set` command is processed and this is an error. 
  Notice that if `Ks1` had not been set, `Bs1` would default to zero and there would be no error.

* The root `BeamLines` of the root lattice branches are [expanded](#s:branch.expand).
Line items that use, but do not define, an element get the parameters from the element definition at this point. 

* If `Fork` elements are present that fork to new beamlines, new branches are created for these
new beamlines and branch expansion is performed on these new lines. 
The new branches may themselves have `Fork` elements that fork to new beamlines
and this process is repeated until there are no new branches to be created.

* For each branch, element-by-element, starting at the beginning, the reference parameters (energy, 
species, time, etc.) are calculated along with dependent parameters (e.g., multipole `Ks1` if `Bs1`
has been set), and floor positions.
Any deferred expression whose value is needed for these calculations or for branch expansion
is evaluated at the point it is needed. Likewise, the `ABSOLUTE` controllers of any controlled
parameter that is needed are evaluated at that point.

* Using the `post_expansion` list, node-by-node from the list beginning, 
evaluate any immediate expressions, execute any `set` commands, and superimpose elements.

* Remove all `Placeholder` elements from the branches except the `branch_end` elements.
This is done after the `post_expansion` list is processed so that a `Placeholder` can be used
as the `placement.base_item` of a superposition in either list. When a `Placeholder` is removed,
any element whose base element is the `Placeholder` is given the base element and `from_point`
of the [`PlacementP`](#s:placement.params) of the `Placeholder`, and its `offset` is increased
by the `offset` of the `Placeholder`. If the `Placeholder` has the default base element, that is
the element preceding it, that element is written explicitly as the new `base_item`, since the
default would otherwise refer to the element preceding the element being rebased. Since a
`Placeholder` has zero length, the {math}`s`-positions of the remaining elements do not change.

* Match each `Girder` to the elements it supports. The `GirderP.elements` of a `Girder` is
[matched](#s:name.matching) against the elements of the expanded lattice and the other `Girder`
elements under the `girders` node. This is done after the `post_expansion` list is processed
so that elements superimposed during post expansion can be supported by a `Girder`.

* Evaluate all deferred expressions. These need not be evaluated in the order they appear
in the `facility` and `post_expansion` lists. A deferred expression is evaluated after any
deferred expressions it depends upon. This includes the expressions of any `ABSOLUTE` controller
that controls a parameter it uses, or that controls a parameter [interdependent](#s:set) with one
it uses. For example, if a controller controls `Ks2L` of an element, an expression that uses `Ks2`
of that element is evaluated after the controller's expressions, since `Ks2` is calculated from
`Ks2L`. Since [circular dependencies](#s:circular) are forbidden, and deferred
expressions may not use random number functions (see [](#s:random.seed)), any such order gives
the same results.
Evaluating the expressions of an `ABSOLUTE` [controller](#s:controller) sets each parameter
it controls to the value of the corresponding expression (summed over all `ABSOLUTE` controllers
that control that parameter). Parameters interdependent with a controlled parameter are
recalculated at the same time. The expressions of a `RELATIVE` controller are evaluated, which gives
the baseline that later changes of the controller's variables are measured from, but they do
not change the parameters they control.

* Recalculate floor and reference parameters as needed. If this changes the value of any
reference parameter, dependent parameter, floor position, or s-position that a deferred expression
depends upon, re-evaluate that expression and every deferred expression that depends on it, then
recalculate again. Repeat until no value changes. A PALS compliant parser will flag a circular
dependency.

Notes:
- All branches must have unique names. However, different branches may use the same root `BeamLine`.
- As detailed in [](#s:forking), some `Fork` elements may connect to an existing branch.
  These `Fork` elements will not trigger new branch creation. 
- PALS does not mandate how branches should be stored in memory after expansion.
  For example, branches could be stored using an array or a tree. 
  In any case, the root branches must be marked as such.
- Nothing in the `facility` list may reference constructs in the `post_expansion` list.
- A deferred expression may name constructs defined later in the list it is in.
  Thus controller `expression`s and [variables](#s:constants) that are defined with deferred
  expressions may name constructs defined after them. A controller's variable initial values
  are immediate expressions, so apart from the controller's own variables, they may only name
  constructs defined before the controller (see [](#s:controller)). However, it is an error
  if a deferred expression is evaluated during the walk, because some value depends upon it,
  and a construct that it names is not yet defined.
  Additionally, an immediate expression that names a construct must still come after the definition
  of that construct (see [](#s:expressions)).

%---------------------------------------------------------------------------------------------------
(s:forking)=
## Forking

A [`Fork`](#s:fork) element marks a point in a lattice branch where another branch branches off from. 
A common example is using a `Fork` element to connect from a storage ring to 
an extraction line or an X-ray beam line. Similarly, a `Fork` can be used to connect 
from the end of an injection line to some place in a ring.
Beam travel is always from the `Fork` element to another point in the machine.

Using `Fork` elements, complex machine layouts may be constructed.
An example is shown in figure {numref}`f:fork`. See the [ForkP](#s:fork.params) documentation
for more details.

```{figure} figures/fork.svg
:width: 80%
:name: f:fork

Example of how `Fork` and `Patch` elements can be used to describe even complicated machine geometries.
In the upper right hand corner is shown the Cornell/Brookhaven CBETA machine.
This machine includes an Energy Recovery Linac (ERL) with
8-pass (4 passes with increasing energy and 4 passes with decreasing energy) along with
an injection line, a diagnostic line, and a beam stop line.
The ERL part of the machine includes the Linac, a Fixed Focusing Alternating 
Gradient (FFAG) arc, and splitter sections.

Shown in the main body of the figure is a blowup of the region where the injection line connects 
to the Linac along with the diagnostic line and the end of the FFAG arc.
The injection line and the ERL were modeled as a single lattice branch which contained all 8 passes.
`Fork` elements were used to connect the injection line to the diagnostic line and ERL to the 
beam stop line.
The geometry of the splitter sections, used to correct the timings of the beams with 
differing energies, is done using `Patch` elements.
```

The `branch` containing a forking element is called the
"source" branch. The `branch` that the forking element points to is called the
"destination" branch. It is possible for these two branches to be one and the same.
The element in the destination branch that the `Fork` connects to is called the "destination" element.

`Fork` elements are uni-directional. That is, particles can travel from a `Fork` element
to the destination element but travel cannot happen in
the reverse direction. To get a bi-directional link, use two `Fork` elements with
the destination element of both Forks being the other `Fork`.

To avoid ambiguities, a `Fork` element has zero length and unit transfer map and
the kinds of destination element are restricted to be one of:
- `Marker`
- `BeginningEle`
- `Fork`

Notice that these kinds of elements have zero length and unit transfer maps.
When the lattice is constructed and the destination element is in a branch not
already incorporated into the lattice, the floor coordinates of the destination element
are set equal to the floor coordinates of the `Fork` element. If the destination is
in a branch that already exists in the lattice, it is up to the lattice designer to make sure
that the floor coordinates of the `Fork` element and destination element match.

Example `Fork` element:
```{code} yaml
- to_dump:
    kind: Fork
    ForkP:
      to_line: dump_beamline
      destination_element: dump_beginning
      new_branch: proton_dump
      propagate_reference: true
```
In this example, a `Fork` element connects to a new branch that will be instantiated using
a `BeamLine` called `dump_beamline`. In the expanded lattice, the destination branch will be called
`proton_dump`. The reference properties at the `dump_beginning` element that is forked to,
assuming this is the `BeginningEle` element at the beginning of the branch, will be
the reference properties at the `Fork` element.

%---------------------------------------------------------------------------------------------------
(s:use)=
## use Statement

Multiple `Lattice`s can be defined in a PALS file. By default, the one that gets instantiated 
is the last lattice. This default can be overridden by a `use` statement. Example:
```{code} yaml
- lat1:
    kind: Lattice
    branches:
      ...

- lat2:
    kind: Lattice
    branches:
      ...

- use: lat1
```
If there are multiple `use` statements, the last one sets the default.
In any case, the parser may let the user choose the lattice to instantiate,
and the user's choice overrides the default.



