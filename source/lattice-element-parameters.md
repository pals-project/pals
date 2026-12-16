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
The exception is the [`ErrorP`](#s:error.params) subgroup which can appear once in each group that
allows it.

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
  s_position: 0         # [m] The longitudinal position of the upstream edge of 
                        #   the element in the branch curvilinear coordinate system. 
```
The `s_position` is generally an [output parameter](#s:io.params) except for the beginning element of a branch where
it is an input parameter.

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

%---------------------------------------------------------------------------------------------------
(s:error.params)=
## ErrorP: Parameter Errors

Some parameter groups may have an `ErrorP` subgroup which holds the errors of parameters in the group.
Errors are used to simulate the difference between a machine as designed and a machine as built.
Example:
```{code} yaml
- q1:
    kind: Quadrupole
    length: 0.5
    MagneticMultipoleP:
      Kn1: 0.375          # Nominal value.
      ErrorP:
        Kn1: 2.1e-4       # Error.
```
The value of the parameter in the group is called the **nominal** value. The **actual** value, which is
the value to be used in simulations, is the sum of the nominal value and the error. In the above example:
```{code} yaml
Kn1 (actual) = 0.375 + 2.1e-4
```
For magnetic multipoles, any [tapering](#s:mag.mult.params) is also added. The actual value is not itself a
lattice parameter.

The groups that can have an `ErrorP` subgroup, and the parameters that can have an error, are:
```{list-table} Parameters that can have errors
:header-rows: 1

* - Group
  - Parameters
* - [`BendP`](#s:bend.params)
  - `e1`, `e2`, `e1_rect`, `e2_rect`, `edge1_int`, `edge2_int`, `h1`, and `h2`.
* - [`BodyShiftP`](#s:bodyshift.params)
  - All parameters. Not allowed for `Fiducial` and `FloorShift` elements.
* - [`ElectricMultipoleP`](#s:elec.mult.params)
  - All parameters.
* - [`MagneticMultipoleP`](#s:mag.mult.params)
  - All parameters except tapering parameters.
* - [`RFP`](#s:rf.params)
  - `frequency`, `gradient`, `harmonic_number`, `L_active`, `multipass_phase`, `phase`, and `voltage`.
* - [`SolenoidP`](#s:solenoid.params)
  - All parameters.
```
Parameters that affect the reference orbit, the reference energy, or the length of an element cannot
have errors. Thus errors never affect the [`FloorP`](#s:floor.params) or [`ReferenceP`](#s:ref.params)
parameters, nor the `s_position`, of any element.
This is why `BodyShiftP` errors are not allowed for `Fiducial` and `FloorShift` elements.
For a bend, an error in the bending field is specified using the `Kn0` or `Bn0` error of
`MagneticMultipoleP` since the `BendP` parameters that set the bend strength, such as `g_ref`,
affect the reference orbit and cannot have errors.

Rules for using errors:
- The default value of an error is zero.
- Only real-valued parameters can have errors, since an error is added to the nominal value.
  Parameters that are logical, enumerated, integer-valued, or a string cannot have errors.
- An error has the same units as the associated parameter. That is, errors are absolute and not relative.
- The name of a parameter without `ErrorP` always refers to the nominal value. For example, with the above
  element, `q1>MagneticMultipoleP.Kn1` is 0.375 and `q1>MagneticMultipoleP.ErrorP.Kn1` is 2.1e-4.
- Setting an error is not a setting of the associated parameter. For example, if an error for `Kn0` is set
  in a `Bend` element and `Kn0` itself is not set, the nominal value of `Kn0` is still determined by
  the [`Kn0_from_g_ref`](#s:bend.params) parameter.
- Interdependent parameters have interdependent errors. For example, the errors for `Kn1`, `Kn1L`, `Bn1`,
  and `Bn1L` are related by the same equations that relate the parameters themselves. Only one of these
  errors should be set and the others are calculated from it. The error that is set does not have to
  correspond to the nominal parameter that is set. For example, `Kn1L` can be set along with an error
  for `Bn1`. Parameters that cannot have errors are treated as having zero error in these equations.
  For example, since `angle_ref` cannot have an error, the error of `e1` in a bend is equal to the error
  of `e1_rect`.
- The rule that [setting](#s:set) one member of a group of interdependent parameters nullifies
  previous settings of the other members applies separately to nominal values and to errors.
  Setting a nominal value does not change any error, and setting an error does not change any nominal value.
- When a parameter group is [inherited](#s:inherit.params), the `ErrorP` subgroup is inherited as well.
- `ErrorP` can only be used as a subgroup. It cannot be defined outside of a parameter group.

The elements of a [multipass](#c:multipass) physical element set represent the same physical element and
therefore share errors. Setting an error in one element of the set sets it in all of them.
For field strengths, what is shared is the error in the physical field, such as the error for `Bn1`.
Errors for normalized strengths, such as `Kn1`, are computed from the shared field error and the reference
momentum of each element, so they will differ from pass to pass when the reference energy differs.
If a `set` matches more than one element of a physical element set, the last error set is the one used.

Errors can be varied using [`set`](#s:set) commands and [controllers](#s:controller) in the same way as
other parameters. Example:
```{code} yaml
PALS:
  facility:
    ...

  post_expansion:
    - set:
        parameter: Quadrupole::Qa.*>MagneticMultipoleP.ErrorP.Kn1
        value: 1e-3 * random_gauss() * SELF>MagneticMultipoleP.Kn1
    - set:
        parameter: Quadrupole::Qa.*>BodyShiftP.ErrorP.x_offset
        value: 1e-4 * random_gauss()
```
Here all quadrupoles whose name begins with `Qa` are given a random `Kn1` error, with an RMS of 0.1% of the
nominal value, and a random horizontal misalignment with an RMS of 100 microns. Since the `set` commands
are in the [`post_expansion`](#s:facility) node, each quadrupole in the expanded lattice gets its own errors.
