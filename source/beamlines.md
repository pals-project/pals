(c:beamlines)=
# BeamLines

%---------------------------------------------------------------------------------------------------
(s:beamline.components)=
## BeamLine components

A lattice [`branch`](#s:branches.intro) is constructed from a `BeamLine`. A BeamLine is essentially 
an ordered array of elements. 
Each element of a `BeamLine` is either a lattice element or another `BeamLine`. 
- The top level `BeamLine` from which a branch is constructed is called a root `BeamLine`. 
- A `BeamLine` that is contained within another `BeamLine` is called a `subline`
  of the containing `BeamLine`.
- Since [branch expansion](#s:branch.expand) happens after the [`facility`](#s:facility) list has been read,
  the order of `BeamLine` definitions within a `facility` list is not important.
  In particular, the definition of a subline can come after its use as a subline in a different `BeamLine`.

The components of a BeamLine are:
```{code} yaml
name:       # [string] Name of the BeamLine.
multipass:  # [logical] Multipass line or not. Default is false.
length:     # [m] Length of the BeamLine.
line:       # [list] List of elements.
zero_point: # [string] Name of a line item used as a reference point when
            #  the BeamLine is used as a subline.
periodic:   # [logical] Are orbit and Twiss parameters periodic? Default is false.
```

The `name` component is a string that can be used to reference the `BeamLine`.

The optional `multipass` component is a logical describing whether the `BeamLine` is part of 
a [multipass construct](#c:multipass). The default is false.

The optional `length` component gives the length of the `BeamLine`. 
If `length` is not given, the BeamLine ends at the downstream end of the final
element in the `line` and with this the length of the BeamLine can be calculated.

The optional `zero_point` component is used to position sublines.
The value of `zero_point` is the name of a line element that marks the reference point. 
To make things unambiguous, the reference line element must have zero length.

Setting optional `periodic` logical to `true` indicates that the `BeamLine` is something like a 
storage ring where the particle beam recirculates through the `BeamLine` multiple times.
Setting `periodic` to `false` is used to indicate that the `BeamLine` is something like a 
Linac or any other line that is "single pass". 

Notice that a setting `periodic` to `true` does **not** mean that the downstream end of
the last element of the `BeamLine` has the same [floor](#s:floor) coordinates as the floor
coordinates at the beginning. Setting `periodic` to `true` simply signals to a program that
it may be appropriate to calculate periodic orbits and Twiss parameters
as opposed to calculating orbits and Twiss
parameters based upon orbit and Twiss parameters set by the User for the beginning of the `BeamLine`.  
Indeed, it is sometimes convenient to treat `BeamLines` as periodic even though there is no 
closure in the floor coordinate sense.
For example, when a storage ring has a number of repeating "periods", it may be
convenient, for speed reasons, to calculate the periodic functions using only one period.

The default value of `false` for a given `BeamLine` is not affected by any 
setting of `periodic` in any subline of the `BeamLine`. When constructing lattice `branches`,
the setting of `periodic` in a [root](#s:lattice.construct) `BeamLine` can be overridden
by setting the `periodic` component of the `branch`. See [](#s:lattice.construct) for
details.

The `line` component of a BeamLine holds an ordered list of `items`. 
Each item represents one (or more if there is a `repeat` count) lattice element or
BeamLine. 

A line item can have components
```{code} yaml
repeat:         # [integer] Repetition count. Default is 1.
direction:      # [switch] +1 or -1. Longitudinal orientation. Default is +1.
placement:      # [struct] Shifts element or subline longitudinally.
inherit:        # [string] of lattice element or subline defined outside the line
kind:           # [enum] Type of element.
```
A line item which is an element can also have components that define the properties of the element. 
For example, a `MagneticMultipoleP` component to define multipoles.

Example:
```{code} yaml
- thingB:              # This defines thingB
    kind: Sextupole
    length: 0.73
    ...

- inj_line:
    kind: BeamLine
    multipass: true
    length: 37.8
    zero_point: thingC
    line:
      - thingB:               # This instance of thingB is not the definition of thingB.
          length: 0.45        # This instance of thingB can have differing parameter values.
      - thingZ:               # This defines thingZ and uses it in the beamline
          inherit: thingB     # thingZ inherits parameters from thingB
      - Q1a:                  # Define an element in place called Q1a
          kind: Quadrupole
          length: 1.03
          direction: -1
          ...
      - a_subline:            # Item a_subline is repeated three times
          repeat: 3
          ...
```
There are four items in the `line`. The second item is an element `thingZ` which inherits the 
properties of `thingB`. To avoid confusion, if the `inherit` value is just an 
[unqualified](#s:qualified.names) element name, the parameters are inherited from
the definition of the element. 
Thus in the above example, since the inherit string is the unqualified element name `thingB`,
`thingZ` will inherit from the definition of `thingB` a length of 0.73 meters. 
Since this line item defines `thingZ`, it inherits immediately when `inj_line` is defined.
By contrast, a line item like the first `thingB`, which uses but does not define an element,
gets the parameters of the element when the branch is [expanded](#s:branch.expand)
(see [](#s:names)).
To inherit from the `thingB` which is 
the first element in the line, a qualified name would have to be used. For this `inj_line>>thingB`
would work if `thingB` only appeared once in the line. In any case, `inj_line>>thingB#1` 
(first `thingB` in the line) or `inj_line>>1` (first item in the line) will always work even when
there are multiple `thingB` elements in the line.

%---------------------------------------------------------------------------------------------------
(s:line.construction)=
## Constructing a BeamLine `line` 

A line item that is a lattice element can be specified by name if a lattice element
of that name has been defined. Example:
```{code} yaml
- q1w:
    kind: Quadrupole
    ...

- my_line:
    kind: BeamLine
    line:
      - q1w               # Line item is element q1w.
      - q1w_01:           # q1w_01 inherits parameters from q1w
          inherit: q1w
          BodyShiftP:       #   and the parameters for q1w_01 can be modified...
          ...
      ...
```

A line item which is a lattice element can also be specified by defining the lattice element
"in place" in the line. Example:
```{code} yaml
- a_line:
    kind: BeamLine
    line:
      - octA:              # This is a new element not previously defined.
          kind: Octupole
          MagneticMultipoleP:
            Kn3L: 0.34
          ...
    ...
```

A line item may be a subline:
```{code} yaml
- linac_line:
    kind: BeamLine
    line:
      ...

- main_line:
    kind: BeamLine
    line:
      - linac_line:          # linac_line is used as a subline
          direction: -1      #  line item components like direction, etc. can be used.
```

Restriction: Infinite recursion of sublines is not allowed. 
For example, if BeamLine `B` is a subline of `A`, then BeamLine `A` may not be a subline of `B`.
Also sublines must be defined externally and not in place.

%---------------------------------------------------------------------------------------------------
(s:repetition)=
## Repetition

For any line item, a `repeat` count component can be used to represent multiple copies
of the item. Example:
```{code} yaml
- short_line:
    kind: BeamLine
    line: [A, B, C]

- full_line:
    kind: BeamLine
    line:
      - short_line:
          repeat: 3
```
In this case, `short_line` is repeated three times when the BeamLine is expanded to form a lattice
branch. The expanded `full_line` will look like:
```{code} yaml
A, B, C, A, B, C, A, B, C
```

Repetition counts can be negative. In this case, the elements are taken to occur in reverse order.
Thus, in the above example, if the `repeat` count was `-3`, the expanded `full_line` will
look like:
```{code} yaml
C, B, A, C, B, A, C, B, A
```
Notice that reverse order does not mean true [direction reversal](#s:direction). 
For elements that have longitudinal symmetry, this does not matter. 
However, for example, for a `Bend` element that is in a line with reversed order,
the edge angle `e1` will still represent the edge of the upstream side and `e2` will represent the edge 
at the downstream side.

When a line item with a `repeat` count has parameter values of its own,
these values apply to every copy. Example:
```{code} yaml
- my_line:
    kind: BeamLine
    line:
      - q1:
          kind: Quadrupole
          repeat: 3
          length: 0.8
```
When `my_line` is expanded, there are three elements named `q1`, each with a length of 0.8.

%---------------------------------------------------------------------------------------------------
(s:direction)=
## Direction reversal

The optional `direction` component of an item can be used for true [direction reversal](#s:ref.construct).
Possible values are `+1` and `-1`. The default is `+1` which represents an unreversed element
or BeamLine. BeamLine reversal involves both reversed order of the line and direction reversal of
the individual line items. Example:
```{code} yaml
- lineA:
    kind: BeamLine
    line:
      - lineB:
          direction: -1
      ...

- lineB:
    kind: BeamLine
    line:
      - ele1
      - ele2:
          direction: -1
```
The expanded `lineA` has elements:
```{code} yaml
ele2, -ele1
```
where the negative sign here indicates that `ele1` is reversed in direction. 
Notice that `ele2` is not reversed since the reversal of a reversed element results
in an element that is unreversed.

%---------------------------------------------------------------------------------------------------
(s:placement)=
## Line item placement

```{figure} figures/superimpose.svg
:width: 80%
:name: f:superposition

Positioning of a line item (which may be a lattice element or BeamLine) with respect to 
a "base" line item when there is an explicit placement component present. Assuming
unreversed elements, a positive offset positions the item being positioned downstream
of the `base_item`. The figure is drawn with the `from_point` and `to_point` having their
default values of `EXIT_END` and `ENTRANCE_END` respectively and assuming that the line
items are not reversed in orientation.
```

By default,
a line item is placed such that the entrance end of the item is aligned with the exit end
of the preceding item as explained in the [Branch Coordinates Construction](#s:ref.construct) section.
To adjust the longitudinal placement of an item, 
the `placement` component of an item can be used.
When there is a `placement` component, figure {numref}`f:superposition` shows how the line item 
is positioned with respect to a `"base"` line item. 
Placement is done during [branch expansion](#s:branch.expand), and the resulting position of each
element is recorded in its [`PlacementP`](#s:placement.params) parameter group.

The components of `placement` are:
```{code} yaml
offset:      # Optional Real [m]. Longitudinal offset of the line item. Default is zero.
to_point:    # Optional switch. Line item offset end point. Default is ENTRANCE_END.
base_item:   # Optional string. Line item containing the `from_point`.  
from_point:  # Optional switch. Base line item offset beginning point. Default is EXIT_END.
```
If the `base_item` is not specified, the default is the previous element or the beginning 
of the `line` if there is no previous element.

The `from_point` is the reference point on the base line item and `to_point` is the
reference point on the element being positioned. The distance between these points is set by 
the value of `offset`.
The values of `from_point` and `to_point` can be one of the following:
```{code} yaml
ENTRANCE_END       # Entrance end of the item. Default for the `to_point` component.
CENTER             # Center of the item.
EXIT_END           # Exit end of the item. Default for the `from_point` component.
ZERO_POINT         # Used with sublines that define a `zero_point`.
```

Example:
```{code} yaml
- position_line:
    kind: BeamLine
    line:
      - thingA
      - extract_subline:
          placement:
            offset: 37.5
            base_item: thingA
            from_point: EXIT_END
            to_point: ZERO_POINT


- extract_subline:
    kind: BeamLine
    line:
        ...
```
In this example, the `to_point` is the `zero_point` of `extract_subline` and
the `from_point` is the exit end of `thingA`. The `extract_subline` is positioned so that its
`zero_point` is `37.5` meters from the exit end of `thingA`.

The value of `offset` may be negative as well as positive. With negative offsets, 
the [lattice expansion](#s:expansion.intro) calculation may become recursive but, in any case, placement
must be computable. That is, situations where there is infinite recursion are forbidden.

In a section of a line where the lattice elements are not reversed, a positive `offset` moves
the element being placed downstream. If there is reversal, a positive `offset` moves
the element being placed upstream. That is, placement will not affect the relative distances
of items if a line is reversed. For example, if a `BeamLine` named `ABC_line` expands to:
```{code} yaml
thingA, thingB, thingC
```
then the following 
```{code} yaml
- z_line:
    kind: BeamLine
    line:
     - ABC_line:
         repeat: -1
```
would expand to
```{code} yaml
thingC, thingB, thingA
```
with the same relative distances between elements. Similarly, this:
```{code} yaml
- my_line:
    kind: BeamLine
    line:
      - ABC_line:
          direction: -1
```
would expand to
```{code} yaml
-thingC, -thingB, -thingA
```
again with the same relative distances between elements.

Lattice elements are allowed to overlap but it should be kept in mind that 
some programs will not be able to handle overlapping fields. 
To remove an ambiguity, if two zero length elements are next to each other in a `line`, the order of the
elements determines the order in which they should be tracked through. For example,
if a line contains the two zero length elements:
```{code} yaml
- d_line:
    kind: BeamLine
    line:
      - markerA
      - markerB
```
then the order of tracking will be `markerA` followed by `markerB`.

%---------------------------------------------------------------------------------------------------
(s:superposition)=
## Superposition

The superposition construct is used to add elements to a branch. Superposition is done at the end of
[branch expansion](#s:branch.expand) for `superimpose` nodes in the `facility` list, and during
[post expansion](#s:facility) for `superimpose` nodes in the `post_expansion` list.
A superimposed element is inserted into the branch at the position given
by the element ordering rules of [branch expansion](#s:branch.expand), and its
[`PlacementP`](#s:placement.params) parameter group is set from the `placement` of the
`superimpose` node, with `base_item` set to the matched base element and with `offset` including
any shift from wrapping (see the discussion of `wrap` below).
Superposition does not change the placement of the elements already in the branch, except for `branch_end`.
If the base element of an element already in the branch was the preceding element by default, and the
superimposed element is inserted before it, its `PlacementP.base_item` is set explicitly to
the element it was based on.
Thus superposition does not change the {math}`s`-positions of the elements already in the branch,
except for `branch_end`. Superposition also does not change the length of the branch
unless the superimposed element extends past the downstream end of the branch (see the
discussion of `wrap` below).

Since `PlacementP` groups are not changed when the length of an element is changed after
superposition, a superimposed element keeps its position relative to its reference point on its
base element (see [](#s:placement.params)).

A superposition is defined using a `superimpose` node. The components of this node are:
```{code} yaml
facility:
  - superimpose:
      place:            # [string] Element to superimpose
      placement:        # [struct] Specify where to place the element
      wrap: false       # [logical] Wrap superposition point?
      place_after: true # [logical] Place after placement.base_item?
```
The superimpose node can only appear under a `facility` or a `post_expansion` node.
Example:
```{code} yaml
facility:
  - this_line:
      kind: BeamLine
      line:
        - ...
        - markerA
        - ...

  - superimpose:
      place: q10w
      placement:
        base_item: markerA
        ...
```
In this example, the superposition places an element named `q10w` with respect to the
element `markerA`. This superposition will apply to any `markerA` elements that exist in
any branch. To restrict where the superposition is applied, use the appropriate 
[qualified name](#s:qualified.names). For example:
```{code} yaml
facility:
  - this_line:
      kind: BeamLine
      line:
        - ...
        - markerA
        - ...

  - my_lat:
      kind: Lattice
      branches:
        - first_branch: 
            inherit: this_line

  - superimpose:
      place: q10w
      placement:
        base_item: first_branch>>markerA
        ...
```
With this example, superposition would be restricted to `markerA` elements that exist in
the `first_branch` branch. Note that if the superposition is in the `facility` list,
the qualified name may refer to a particular `BeamLine` (instead of a `Branch`).

Since superposition is done after the branches are expanded, the `placement.base_item` is
[matched](#s:name.matching) against the elements of the expanded branches, even for a `superimpose`
node in the `facility` list. Thus, in the examples above, `markerA` matches the `markerA` line
items in the expanded branches and not the definition of `markerA`.

The `wrap` component of `superimpose` is used to position elements whose placement is past
the downstream end of the branch being superimposed on. 
If set to `false`, the default, the placement of an element past the downstream end of the branch
results in the branch length being extended to accommodate the superimposed element. If `wrap` is
set to `true`, the superposition point is shifted by minus the branch length to keep the
superimposed element within the extent of the branch. For example, if the branch length is 100 meters,
a superposition whose `placement.base_item` is a `Marker` at 97 meters and whose `placement.offset` is
7 meters places the element at 4 meters equal to 97 + 7 - 100. Wrapping can be useful when dealing with
storage rings. There are two restrictions when wrapping: First, it is an error if the superimposed
element extends past either end of the branch. In the above example, if the center of the
superimposed element is to be at the placement point, the length of the element cannot be greater
than 8 meters (equal to 2 * 4 meters) otherwise it will extend past the beginning of the branch.
The second restriction is that the shifting of the placement point is limited to minus the branch length. 
For example, in the above example, a `placement.offset` of 107 meters is not allowed since a
superposition point of 104 meters (equal to 97 + 107 - 100) is outside the bounds of the branch.
In all cases, it is an error if an element to be superimposed extends past the upstream end of the branch.

If the `placement.base_item` and the element to be superimposed have the same upstream and
downstream positions, the order in which the two elements are in the `Branch` list is determined
by the setting of `place_after`. If `true`, the superimposed element is placed just after the
`placement.base_item` element. If `false`, the superimposed element is placed just before the
`placement.base_item` element. If the superimposed element has the same upstream and downstream
positions as another element that is not the `placement.base_item` element, it is arbitrary
which will come first in the `Branch` list.
Note: the [`branch_end`](#s:branch.expand) element will always be adjusted after a superposition to be at
the end of the `Branch` so it is not possible to end up with any elements after the `branch_end` element.
Similarly, the `BeginningEle` element is always the first element of the `Branch`, so a superimposed
element is never placed before it, even if `placement.base_item` is the `BeginningEle` element
and `place_after` is `false`.

If, and only if, the `placement.base_item` element of a superposition is a [multipass](#c:multipass) 
element, the resulting superimposed elements are marked as multipass. The set of superimposed
elements whose `placement.base_item` elements form a physical element set is itself a physical
element set (see [](#c:multipass)).

Superposition can be used to position elements to physically overlap other elements.
A common use case is to superimpose a `Marker` element in the middle of another element.

Note: superposition shares the feature of describing elements that overlap physically, 
together with the [`UnionEle`](#s:unionele) type element and the use of the
[`placement`](#s:placement) construct in a BeamLine.


