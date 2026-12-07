(s:ele.params)=
# Lattice Element Parameters

The following discusses lattice element parameters in general.
For details on the different parameter groups see [here](#c:ele.param.groups).

%---------------------------------------------------------------------------------------------------
(s:param.groups)=
## Parameter Groups

Lattice element parameters are organized into **parameter groups**. 
All groups are organized as dictionaries (structures) and lists.
At the top level, there are the groups with names like 
`MagneticMultipoleP`, `ElectricMultipoleP`, `MetaP`, `BodyShiftP`, etc. 
By convention, group names use upper camel case and it is highly recommended that this convention
be followed but it is not mandatory. Also, by convention, parameter groups end with a `P`.
This is to distinguish between element kinds and parameter groups which might
have similar names. For example, `Fork` is the name of an element kind and `ForkP`
is the name of a parameter group which a `Fork` element will have.

For any given element, a given parameter group can only appear once. For example,
the following is not allowed:
```{code} yaml
- q10w:
    kind: Quadrupole
    ApertureP: ...
    ApertureP: ...    # Second instance not allowed!
```
For details on the different parameter groups see [here](#c:ele.param.groups).

%---------------------------------------------------------------------------------------------------
(s:non.params)=
## Element Parameters Not in any Element Group

There are element parameters that are common and do not naturally fit into
any of the parameter groups. These parameters are not grouped. 
These element parameters are:
```{code} yaml
  is_on: true           # [logical] Turns on or off the fields in an element. 
                        #   When off, the element looks like a drift.
  kind: ""              # [enum] Kind of element (Quadrupole, etc.).
  length: 0             # [m] Length of element. For bends this is the arc length.
  name: ""              # [string] The name of element.
  s_offset: 0           # [m] Upstream s-position of element minus downstream s-position of preceding element.
  s_position: 0         # [m] The longitudinal position of the upstream edge of 
                        #   the element in the branch curvilinear coordinate system. 
```
The `s_position` is generally an [output parameter](#s:io.params) except for the beginning element of a branch where
it is an input parameter. Elements that have no `s_position`, such as `Girder` and `Feedback`
elements, also will have no `s_offset`.

The `s_offset` is an output parameter set by the parser during [branch expansion](#s:branch.expand)
and when elements are [superimposed](#s:superposition) during post expansion.
Its value is the {math}`s`-position of the upstream end of the element relative to the {math}`s`-position
of the downstream end of the preceding element in the branch list. This is a difference in {math}`s`
between adjacent elements in the list and does not necessarily indicate a physical gap or overlap.
For example, if a `Marker` is superimposed at the center of a `Quadrupole`, the element following the
`Marker` will have a positive `s_offset` even though it abuts the `Quadrupole`.
The parser need only set `s_offset` when the
value is nonzero. The `s_offset` is used when
[placement](#s:placement) or [superposition](#s:superposition) moves elements away from
end-to-end alignment.

Example:
```{code} yaml
cleo:             # [string] user-defined name
  kind: Solenoid  # [enum] element kind
  length: 3.74
  SolenoidP:
    Ksol: -0.15
```

%---------------------------------------------------------------------------------------------------
(s:inherit.params)=
## Naming and Inheriting Parameters

Parameters from one element may be inherited by another element wholesale as documented
[here](#s:ele.syntax). On a per parameter group basis, parameter groups may be inherited
as follows.

Any group can be given a **name** and the values can be used in another group of the same type
using **inherit**.
For example:
```{code} yaml
- ap1:
    kind: ApertureP
    x_min: -0.03
    x_max:  0.04
```
The above defines an aperture with the name **ap1**. 
```{code} yaml
- ap2:
    kind: ApertureP
    inherit: ap1
    y_min: -0.02
    y_max:  0.05
```
And the above defines a new aperture group which inherits from **ap1**.

Now we can use the aperture parameter group as follows:
```{code} yaml
- q0:
    kind: Quadrupole
    ApertureP:
      inherit: ap2
```

Naming a parameter group is only needed if the parameter group is defined outside of an element.
```{code} yaml
- q1:
    kind: Quadrupole
    ApertureP: 
      x_width: 0.03
      y_width: 0.02
```
And an element can inherit a parameter group from another element:
```{code} yaml
- q2:
    kind: Quadrupole
    ApertureP:
      inherit: q1>ApertureP
```

For an element to inherit all parameter groups from another element, just inherit the element itself:
```{code} yaml
- q3:
    kind: Quadrupole
    inherit: q2
```
