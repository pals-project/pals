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

A parameter group may have an `ErrorP` subgroup which holds errors for the parameters in the group.
Errors are used to simulate the difference between a machine as designed and a machine as built.
`ErrorP` can hold two kinds of errors:
- **Errors** with definite values. These are added to the parameter's value to give the value
  used in simulations.
- **RMS errors** which give the RMS of random errors. These do not change any parameter's value. They describe
  the distribution from which a simulation program draws random errors. See [](#s:rms.errors).

Each kind of error can be absolute or relative. Example:
```{code} yaml
- q1:
    kind: Quadrupole
    length: 0.5
    MagneticMultipoleP:
      Kn1: 0.375            # Nominal value.
      ErrorP:
        Kn1: 2.1e-4         # Absolute error.
        Kn1_rel: 1.0e-3     # Relative error.
        Kn1_rms: 1.0e-4     # RMS of the random absolute error.
        Kn1_rel_rms: 5.0e-4 # RMS of the random relative error.
        sig_cut: 3          # Random errors are cut off at 3 sigma.
```
The name of an error is the parameter name with a suffix:
```{list-table}
:header-rows: 1

* - Name
  - Meaning
* - `<param>`
  - Absolute error. Same units as the parameter.
* - `<param>_rel`
  - Relative error. Unitless.
* - `<param>_rms`
  - RMS of the random absolute error. Same units as the parameter.
* - `<param>_rel_rms`
  - RMS of the random relative error. Unitless.
```
The optional `sig_cut` sets where the distribution of random errors is cut off.

The value of the parameter in the group is called the **nominal** value. The **actual** value, which is
the value to be used in simulations, is
```{code} yaml
actual value = nominal value * (1 + relative error) + absolute error
```
In the above example:
```{code} yaml
Kn1 (actual) = 0.375 * (1 + 1.0e-3) + 2.1e-4
```
A simulation program that draws random errors adds them to the relative and absolute errors.
For magnetic multipoles, any [tapering](#s:mag.mult.params) is added to the nominal value before the relative
error is applied. The actual value is not itself a lattice parameter.

Any parameter can have an error except:
- Parameters that affect the reference orbit, the reference energy, or the length of an element.
- Parameters that are not real-valued, since an error is added to the nominal value.
  Parameters that are logical, enumerated, integer-valued, or a string cannot have errors.
- Output parameters and [tapering](#s:mag.mult.params) parameters.

Thus errors never affect the [`FloorP`](#s:floor.params) or [`ReferenceP`](#s:ref.params)
parameters, nor the `s_position`, of any element.
This is why `BodyShiftP` errors are not allowed for `Fiducial` and `FloorShift` elements.
For a bend, an error in the bending field is specified using the `Kn0` or `Bn0` error of
`MagneticMultipoleP` since the `BendP` parameters that set the bend strength, such as `g_ref`,
affect the reference orbit and cannot have errors.

Rules for using errors:
- The default value of an error is zero.
- A relative error has no effect if the nominal value is zero.
- A relative error follows the nominal value. If the nominal value is later changed, by a `set` or
  a controller, the error changes in proportion. An absolute error does not change, even if the
  expression it was set with uses the nominal value.
- The name of a parameter without `ErrorP` always refers to the nominal value. For example, with the above
  element, `q1>MagneticMultipoleP.Kn1` is 0.375, `q1>MagneticMultipoleP.ErrorP.Kn1` is 2.1e-4, and
  `q1>MagneticMultipoleP.ErrorP.Kn1_rel` is 1.0e-3.
- Setting an error is not a setting of the associated parameter. For example, if an error for `Kn0` is set
  in a `Bend` element and `Kn0` itself is not set, the nominal value of `Kn0` is still determined by
  the [`Kn0_from_g_ref`](#s:bend.params) parameter.
- Interdependent parameters have interdependent errors. The actual values are related by the same
  equations that relate the nominal values. For example, the errors for `Kn1`, `Kn1L`, `Bn1`,
  and `Bn1L` are related by the same equations that relate the parameters themselves. For each such group
  of parameters, only one absolute error and one relative error should be set and the others are calculated
  from them. Since `Kn1`, `Kn1L`, `Bn1`, and `Bn1L` are proportional to one another, their relative errors
  are equal. The error that is set does not have to correspond to the nominal parameter that is set.
  For example, `Kn1L` can be set along with an absolute error for `Bn1` and a relative error for `Kn1`.
  Parameters that cannot have errors are treated as having zero error in these equations.
  For example, since `angle_ref` cannot have an error, the actual values of `e1` and `e1_rect`
  in a bend differ by the same amount as the nominal values.
- The rule that [setting](#s:set) one member of a group of interdependent parameters nullifies
  previous settings of the other members applies separately to nominal values and to errors.
  Setting a nominal value does not change any error, and setting an error does not change any nominal value.
- When a parameter group is [inherited](#s:inherit.params), the `ErrorP` subgroup is inherited as well.
- `ErrorP` can only be used as a subgroup. It cannot be defined outside of a parameter group.

The elements of a [multipass](#c:multipass) physical element set represent the same physical element and
therefore share errors. Setting an error in one element of the set sets it in all of them.
For field strengths, what is shared is the error in the physical field, such as the error for `Bn1`.
Absolute errors for normalized strengths, such as `Kn1`, are computed from the shared field error and the
reference momentum of each element, so they will differ from pass to pass when the reference energy differs.
Relative errors for field and normalized strengths are equal, so they are the same for all passes.
If a `set` matches more than one element of a physical element set, the last error set is the one used.

Errors can be varied using [`set`](#s:set) commands and [controllers](#s:controller) in the same way as
other parameters. Example:
```{code} yaml
PALS:
  facility:
    ...

  post_expansion:
    - set:
        parameter: Quadrupole::Qa.*>MagneticMultipoleP.ErrorP.Kn1_rel
        value: 1e-3 * random_gauss()
    - set:
        parameter: Quadrupole::Qa.*>BodyShiftP.ErrorP.x_offset
        value: 1e-4 * random_gauss()
```
Here all quadrupoles whose name begins with `Qa` are given a random relative `Kn1` error, with an RMS of 0.1%, and a random horizontal misalignment with an RMS of 100 microns. Since the `set` commands
are in the [`post_expansion`](#s:facility) node, each quadrupole in the expanded lattice gets its own errors.
This puts one set of random errors in the lattice. To instead describe the distribution of errors and
leave the drawing of random errors to a simulation program, use RMS values as described below.

%---------------------------------------------------------------------------------------------------
(s:rms.errors)=
### RMS Errors

Besides errors with definite values, `ErrorP` can hold RMS errors which are the RMS values of random errors.
The RMS of a random absolute error has the suffix `_rms` and the RMS of a random relative error has
the suffix `_rel_rms`. The optional `sig_cut` parameter of `ErrorP` sets where the distribution of random
errors is cut off. Example:
```{code} yaml
- q1:
    kind: Quadrupole
    length: 0.5
    MagneticMultipoleP:
      Kn1: 0.375
      ErrorP:
        Kn1_rel_rms: 5.0e-4   # RMS of the random relative error.
    BodyShiftP:
      ErrorP:
        x_offset: 1.3e-4      # [m] Absolute error.
        x_offset_rms: 1.0e-4  # [m] RMS of the random absolute error.
        sig_cut: 3            # Random errors are cut off at 3 sigma.
```

RMS values do not change the actual value of any parameter. They describe a distribution of errors for
programs that simulate machines with random errors, such as in error and tolerance studies. Such a program
draws random errors from a Gaussian distribution with zero mean and a sigma equal to the RMS value.
The drawn errors are added to the errors in `ErrorP`:
```{code} yaml
actual value = nominal value * (1 + relative error + random relative error)
                 + absolute error + random absolute error
```
For magnetic multipoles, any tapering is added to the nominal value before the relative errors are applied.
How random errors are drawn, including how many sets of random errors are drawn and what the random
seed is, is up to the program. Errors in `ErrorP` that are set using [random functions](#s:functions),
as in the example in the previous section, are not random errors in this sense. They are drawn once,
when the lattice is constructed, and are part of the errors to which random errors are added.

Rules for RMS values:
- Any parameter that can have an error can have RMS values. The default value of an RMS value is zero.
- An `_rms` value has the same units as the associated parameter. A `_rel_rms` value is unitless.
  RMS values cannot be negative.
- `sig_cut` applies to all random errors drawn for the parameters of the group. If `sig_cut` is set, the
  distribution of random errors is a Gaussian cut off at `sig_cut` sigmas as with the
  [`random_gauss(sig_cut)`](#s:functions) function. The RMS values are the sigma of the Gaussian before the
  cut. The default of `sig_cut` is `null` which means the distribution is not cut off.
- For each group of interdependent parameters, only one `_rms` value and one `_rel_rms` value should be set.
  The random error is drawn for the parameter whose RMS value is set and the actual values of the other
  parameters are calculated from the relations between the parameters.
- Each element of the expanded lattice gets its own random errors. The exception is the elements of a
  multipass physical element set which share RMS values and random errors. For field strengths, as with
  errors, what is shared is the random error in the physical field.
- Random misalignments that are common to elements on the same support structure are simulated using the
  `BodyShiftP` RMS values of a [`Girder`](#s:girder). A random shift of the girder is applied to all the
  elements it supports in addition to the elements' own random misalignments.

RMS values are generally set for a class of elements rather than individually. This is done using
[`set`](#s:set) commands and [name matching](#c:names). Example:
```{code} yaml
- sets:
    - Quadrupole::.*>BodyShiftP.ErrorP.x_offset_rms: 100e-6
    - Quadrupole::.*>BodyShiftP.ErrorP.y_offset_rms: 50e-6
    - Quadrupole::.*>BodyShiftP.ErrorP.sig_cut: 3
    - Quadrupole::.*>MagneticMultipoleP.ErrorP.Kn1_rel_rms: 1e-3
```
Here all quadrupoles are given RMS misalignments of 100 microns horizontally and 50 microns vertically,
cut off at 3 sigma, and an RMS relative `Kn1` error of 0.1%.
