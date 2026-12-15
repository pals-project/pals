(c:params)=
# Parameter Values and Controllers

%---------------------------------------------------------------------------------------------------
(s:units)=
## Units

PALS uses the following units:
```{list-table} Units used by the Standard
:width: 60%
:header-rows: 1

* - Quantity
  - Units
* - charge
  - fundamental charge
* - length
  - meters
* - time
  - seconds
* - energy
  - eV
* - momentum
  - eV/c
* - mass
  - eV/c^2
* - voltage
  - Volts
* - angles and phases
  - radians
* - magnetic field
  - Tesla
* - frequency
  - Hz
* - electric field
  - Volts/m
```

Exceptions where the units are radians/2pi and not radians are:
```{code} yaml
tune
spin_tune
chromaticity
```

%---------------------------------------------------------------------------------------------------
(s:constants)=
## Constants and Variables

Constants defined by PALS:
```{code} yaml
pi                        # [-] Pi
twopi                     # [-] 2*pi
c_light                   # [m/s] Speed of light
h_planck                  # [eV*s] Planck's constant
hbar                      # [eV*s] Reduced Planck's constant
k_boltzmann               # [eV/K] Boltzmann's constant
r_electron                # [m] Classical electron radius
r_proton                  # [m] Classical proton radius
e_charge                  # [Coul] Elementary charge.
mu_0                      # [eV*s^2/m] Vacuum permeability
epsilon_0                 # [1/(eV*m)] Permittivity of free space
classical_radius_factor   # [m*eV] Classical Radius Factor: e^2/(4 pi epsilon_0)
fine_structure            # [-] Fine structure constant
n_avogadro                # [1/mol] Avogadro's constant
degrees                   # [rad] Conversion factor from degrees to radians: pi/180
amu                       # [eV/c^2] Atomic mass unit
```
The `classical_radius_factor` is a useful number when converting a formula that involves the classical
electron or proton radius to a formula for something other than an electron or proton.

The units of `mu_0` and `epsilon_0` are PALS units where charge is in units of the elementary
charge. For example, the `[1/(eV*m)]` of `epsilon_0` is short for `[e^2/(eV*m)]`.

The `e_charge` constant converts from PALS charge units (unitary elementary charge) to Coulombs.
Since energy is in eV, `e_charge` is also the number of Joules in one eV.
The `degrees` constant converts an angle in degrees to radians. For example, `angle: 15*degrees`.
The `amu` constant can be used to specify masses of ions. For example, `208*amu`.

Other constants and variables may be defined using `Constant` or `Variable` as the `kind`.
The parameters associated with a constant or variable are:
```{code} yaml
  absolute_error: 0       # Absolute error.       
  relative_error: 0       # Relative error.
  value:                  # Constant or variable value.
```
If both `absolute_error` and `relative_error` are specified, 
the true error is `absolute_error + relative_error * |value|`.

Constants and variables must be defined directly under the `facility` or `post_expansion` nodes. 
Example:
```{code} yaml
PALS:
  facility:
    - my_const:
        kind: Constant
        value: 1.45 * c_light
        relative_error: 0.02
    - my_var:
        kind: Variable
        value: 37
    ...
```
A [deferred expression](#s:expressions) may not be used to define a constant but
may be used for a variable.

For a set of constants or variables that only have values, an alternative compact form
is to use a `constants` or `variables` list. Each item of
the list is a key/value pair where the key is the constant or variable name and the value is
the constant or variable value. For example: 
```{code} yaml
  - constants:
      - const_a: value_a        # Define const_a
      - const_b: value_b        # Define const_b
      - const_c: pi * const_a   # Can use expressions.
      ...
  - variables:
      - var_a: var_val_a        # Define var_a
      ...
```

The value of a constant or variable may also be a string, such as a particle species name.
A string value must be quoted. Otherwise it is read as an expression.
Example:
```{code} yaml
  - constants:
      - my_particle: "Au+79"           # String.
      - my_mass: mass_of(my_particle)  # Expression.
```
How quoting is done in YAML is covered in [](#s:yaml.format).

The difference between a constant and a variable is one of intent of the PALS file creator.
That is, a constant is not supposed to be
varied after a program reads a PALS file, while a variable can vary. For example, a constant could
be the length of a magnet which will not change, while a variable could be a magnet strength which
does vary.
When a PALS file is read in, neither constants nor variables may be redefined to have a different value. 
That is, the following is not valid:
```{code} yaml
- variables:
    - my_var: 37.5

...

- variables:
    - my_var: 0.13     # VALUE CHANGE NOT VALID!
```
It is sometimes convenient when there are included PALS files, to define the same constant or variable
in multiple files. Multiple definitions of the same constant or variable are allowed with the 
restriction that the definitions agree. Two definitions agree only if their expressions are
identical, character for character. Giving the same value is not enough. For example, `a: 2` does
not agree with `a: 1 + 1` or with `a: 2.0`, and `b: expr(c)` does not agree with `b: expr(d)`,
even if `c` and `d` have the same value. An immediate definition and a deferred definition never
agree, since only one of them is wrapped with `expr(...)`. Deciding whether two definitions agree
therefore never requires evaluating them. A later definition that agrees with an earlier one
is not evaluated and does not change the value: the constant or variable keeps its first value.
So two definitions of `v` as `random()` agree, since the expressions are identical; `v` keeps
the number drawn by the first, and the second definition draws no number.

Circular definitions are not allowed (see [circular dependencies](#s:circular)). For example, if
constant `a` is defined in terms of constant `b`, and constant `b` is defined in terms of constant `c`, then the expression for `c` cannot
involve `a` nor `b`.

%---------------------------------------------------------------------------------------------------
(s:functions)=
## Functions

Functions that can be used in [](#s:expressions):
```{code} yaml
sqrt(x)                  # Square Root
log(x)                   # Natural logarithm
exp(x)                   # Exponential
sin(x), cos(x)           # Sine and cosine
tan(x), cot(x)           # Tangent and cotangent
sinc(x)                  # Sin(x)/x Function
asin(x), acos(x)         # Arc sine and Arc cosine
atan(x)                  # Arc tangent
atan2(y, x)              # Arc tangent of y/x
sinh(x), cosh(x)         # Hyperbolic sine and cosine
tanh(x), coth(x)         # Hyperbolic tangent and cotangent
asinh(x), acosh(x)       # Hyperbolic arc sine and arc cosine
atanh(x), acoth(x)       # Hyperbolic arc tangent and cotangent
abs(x)                   # Absolute Value
factorial(n)             # Factorial
random()                 # Uniform random number between 0 and 1
random_gauss()           # Gaussian distributed random number with unit sigma and zero mean
random_gauss(sig_cut)    # Same as random_gauss() but with the tails cut off at sig_cut sigmas.
int(x)                   # Nearest integer with magnitude less than or equal to |x| (truncation toward zero)
nint(x)                  # Nearest integer to x
sign(x)                  # 1 if x positive, -1 if negative, 0 if zero
floor(x)                 # Nearest integer less than or equal to x
ceiling(x)               # Nearest integer greater than or equal to x
modulo(a, p)             # a - floor(a/p) * p. Will be in range [0, p).
mass_of(A)               # Mass of particle A
charge_of(A)             # Charge, in units of the elementary charge, of particle A 
anomalous_moment_of(A)   # Anomalous magnetic moment of particle A
```
`expr(...)` is not a function. It marks a deferred expression (see [](#s:expressions)).

The random number functions `random()`, `random_gauss()`, and `random_gauss(sig_cut)` draw from
a random number sequence whose starting point can be set with a
[`random_seed` statement](#s:random.seed).

%---------------------------------------------------------------------------------------------------
(s:random.seed)=
## Random Number Seed

The seed of the random number sequence used by the random number functions (see [](#s:functions))
can be set with a `random_seed` statement. The value is an integer. Example:
```{code} yaml
PALS:
  facility:
    - random_seed: 1234
    ...

  post_expansion:
    - random_seed: 5678
    - set:
        parameter: q1>MagneticMultipoleP.Kn1L
        value: PARAMETER * (1 + 1e-4*random_gauss())
```
A `random_seed` statement may appear under the [`facility`](#s:facility) node, the
`post_expansion` node, or both, and may appear more than once. Each `random_seed` statement
resets the random number sequence, so random numbers drawn after the statement depend only
on the seed it gives.

If no `random_seed` statement is given, or a seed of zero is given, the seed is chosen "at random"
by the parser, for example from the system clock. In this case, the results will generally
differ from run to run.

With a given seed, a given PALS compliant parser will produce the same results each time it is run.
Different parsers need not produce the same random numbers for the same seed, so results
will generally vary from parser to parser.

Random number functions may only be used in [immediate expressions](#s:expressions).
It is an error to use one in a deferred expression, including a controller `expression` and a
deferred `set` value. A deferred expression may use a variable whose immediate value was drawn
with a random number function, since that variable keeps the number drawn. Example:
```{code} yaml
- variables:
    - err: 1e-4 * random_gauss()        # OK. Immediate. Drawn once.
    - k1: expr(0.3 * (1 + err))         # OK. Uses the number err drew.
    - k2: expr(0.3 * random_gauss())    # Error! Random number function in a deferred expression.
```

Each evaluation of a random number function, `random()`, `random_gauss()`, or
`random_gauss(sig_cut)`, draws a new number. For example, a [`set`](#s:set) whose `parameter`
matches many parameters draws a separate number for each parameter: a `set` of
`q.*>MagneticMultipoleP.Kn1L` with a value of `PARAMETER * (1 + 1e-4*random_gauss())` gives each
matched element its own random error.

%---------------------------------------------------------------------------------------------------
(s:expressions)=
## Mathematical Expressions

Mathematical expressions can be used in place of any real value.
The expressions can involve the functions listed in the [Functions](#s:functions) section,
and the PALS defined constants and the user defined constants and variables documented in the
[Constants and Variables](#s:constants) section.
[Lattice element parameter](#s:parameter.matching) values can also be incorporated.

The operators, from lowest to highest precedence, are:
```{code} text
+  -        # Binary addition and subtraction. Left associative.
*  /        # Binary multiplication and division. Left associative.
+  -        # Unary plus and minus. Prefix.
^           # Exponentiation. Right associative. The right operand may be a unary expression.
f(...)      # Function call.
```
Parentheses `( )` can be used for grouping. A function call binds as tightly as a parenthesized
group, so `sin(x)^2` is `(sin(x))^2`. Exponentiation is right associative so
`2^3^2` is `2^(3^2)` = 512. Unary minus binds less tightly than exponentiation so `-2^2` is
`-(2^2)` = -4, and the exponent may itself carry a sign: `2^-1` = 0.5.
A unary operator may directly follow a binary operator, so `a * -b` is `a * (-b)`.
Since the right operand of `^` is a unary expression, `2^-1^2` is `2^(-(1^2))` = 0.5.
Numbers may be written in integer, decimal, or exponential form (`3`, `0.45`, `3.75e7`).
Example:
```{code} yaml
- a_var: 3.75e7 / c_light^2
```

Expressions can be divided into two categories called "deferred" and "immediate". 
Immediate expressions are expressions that are evaluated once during [lattice expansion](#s:lattice.expand).
Deferred expressions can be evaluated multiple times as conditions change after a lattice has
been read in. Deferred expressions are denoted by wrapping the expression using
`expr(...)`. The wrapper only marks an expression as deferred, which affects *when* the
expression is evaluated, not *how*: at any given evaluation, `expr(a + b)` gives the same value as `a + b`. 
The `expr` wrapper, if used, must enclose the entire expression. 
For example, `2 * expr(a + b)` is invalid. Example:
```{code} yaml
MagneticMultipoleP:
  Kn1: expr(3.74 * a_var)    # Evaluates the same as: Kn1: 3.74 * a_var
```
Expressions that are not wrapped using `expr(...)` are immediate expressions with the exception
that the `expression` components of a [controller](#s:controller) are automatically deferred expressions.
Random number functions may not be used in a deferred expression (see [](#s:random.seed)).

An immediate expression is evaluated only once even if it uses a variable whose value later changes. 
Example:
```{code} yaml
- variables:
    - var_a: 0.3                    # May be varied after the lattice is read in.
    - var_b: 2 * var_a              # Immediate. Keeps the value var_a has when var_b is evaluated.
    - var_c: expr(2 * var_a)        # Deferred. Follows any later change of var_a.
```
Similarly, while a constant may not be defined with a deferred expression, the expression
defining a constant may use a variable that is defined with a deferred expression.
The constant's value is then fixed by the value that variable has when the constant is evaluated.

The names in an immediate expression are matched when the expression is evaluated during the
in-order walk of the `facility` list (see [](#s:lattice.expand)). A constant, variable, or element
parameter that an immediate expression names must be defined earlier in the walk, where items of a
`constants` or `variables` list are taken in list order. A forward reference is an error, even if
the construct named is itself defined with a deferred expression. Example:
```{code} yaml
- variables:
    - var_a: 2 * var_b              # Error! var_b is defined later.
    - var_b: 0.3
```
The same holds within the `post_expansion` list.

Deferred expressions are evaluated lazily during [lattice expansion](#s:lattice.expand).
That is, a deferred expression is evaluated when its value is needed, for example by an immediate
expression, and all deferred expressions are evaluated at the end of lattice expansion.
A deferred expression may therefore name a construct that is defined later than it is.
It is only an error if the deferred expression is evaluated before that construct has been defined.
A parameter controlled by an `ABSOLUTE` [controller](#s:controller) is treated the same way: its
controllers are evaluated when its value is needed (see [controlled parameters](#s:controlled.use)).
Example:
```{code} yaml
- variables:
    - var_a: expr(2 * var_b)        # OK. var_b is defined by the time var_a is needed.
    - var_b: 0.3
    - var_c: 3 * var_a              # Immediate. Evaluates var_a which evaluates var_b. var_c = 1.8
    - var_d: expr(var_e)            # OK as long as nothing needs var_d before var_e is defined.
    - var_f: var_d                  # Error! Evaluating var_d needs var_e which is not yet defined.
    - var_e: 0.7
```

The names in a deferred expression are matched each time the expression is evaluated, and an
evaluation during the walk of the `facility` or `post_expansion` list sees the lattice as it
stands at that point in the walk. So a later `set` of a parameter used by a deferred expression does not
change the value of an immediate expression that was already evaluated using that deferred expression.
Similarly, an element name matches the element definition before branch expansion and the elements of the
expanded lattice after (see [](#s:element.matching)). A deferred expression that
names an element may therefore have a different value when evaluated during the
`facility` walk than when evaluated at the end of lattice expansion.
After branch expansion, if an element name in an expression matches multiple elements, all
the matched elements must have the same value for the referenced parameter. Otherwise it is
an error.

(s:circular)=
Circular dependencies are not allowed. This covers every way one value can depend on another,
not only expressions that name each other. For example, `q1` cannot have
`Kn1: expr(q2>MagneticMultipoleP.Kn1)` while `q2` has `Kn1: expr(q1>MagneticMultipoleP.Kn1)`.
A value also depends on everything used to calculate it, so a dependency may run through the
calculations of [lattice expansion](#s:lattice.expand). A dependent parameter depends on the
parameters it is calculated from. A reference parameter, floor position, or s-position depends on
the parameters of the elements before it in the branch, and a value at the exit of an element also
depends on the parameters of that element. For example, the reference energy at the exit of an
`RFCavity` depends on the cavity's `voltage`, so an expression for that `voltage` may not use the
reference energy at the exit of the cavity or anywhere after it.

In the value of an element parameter, `SELF` names the element holding that value, so
`SELF>length` is that element's length. Example:
```{code} yaml
- q1:
    kind: Quadrupole
    length: 0.5
    MagneticMultipoleP:
      Kn1L: expr(0.3 * SELF>length)
```
In a deferred expression, `SELF` is matched each time the expression is evaluated, like any other
name. After [branch expansion](#s:branch.expand), each element of the expanded lattice that holds
the expression is its own `SELF`. `SELF` may not be used where there is no element, such as in the
value of a constant, a variable, or a [controller](#s:controller). In a [`set`](#s:set) value,
`SELF` is the element whose parameter is being set.

%---------------------------------------------------------------------------------------------------
(s:io.params)=
## User Settable (Input) and Dependent (Output) Parameters

All parameters (both element parameters and non-element parameters) are optional unless 
explicitly stated otherwise.
Optional real or integer parameters have a default value of zero unless otherwise stated.
Optional string parameters have a default value of blank unless otherwise stated.

Some parameters are set in the PALS file. These parameters are called "User settable" or "input". 
Some parameters will be computed by the Translator during lattice expansion. 
These parameters are called "dependent" or "output" parameters. There is a third class of parameters that can be an input
parameter if it is set in the PALS file or will be an output parameter if not set.

For example, the `FloorP` parameters can be set for the `BeginningEle` element which is the
first element of any branch line. For most other elements, the `FloorP` parameters can
be calculated starting at the `BeginningEle` and working forward computing the floor parameters
element-by-element.

%---------------------------------------------------------------------------------------------------
(s:set)=
## Setting Parameters

The `set` command is used for setting parameters. The components of `set` are:
```{code} yaml
parameter:              # [string] Parameter(s) to vary.
value:                  # [expression] Value to set.
absolute_error: 0       # Absolute error.       
relative_error: 0       # [-] Relative error.
```
If both `absolute_error` and `relative_error` are specified, 
the true error is `absolute_error + relative_error * |value|`.
In the `value` expression, `PARAMETER` can be used for the current value of the parameter being changed
and `SELF` can be used for the lattice element whose parameter is being changed.
Example:
```{code} yaml
- B1a:
    kind: Bend
    BendP:
      e1: 0.1 / c_light
      g_ref: 0.02

- set:
    parameter: B1.*>BendP.e1
    value: 2*PARAMETER + atan(SELF>BendP.g_ref)
```
In this example, the `BendP.e1` parameter of all elements whose name begins with `B1` is modified.
This includes element `B1a`. Notice that when a set of parameters is being changed, as in this example,
the value of `PARAMETER` used can be different for different parameters in the set. 

Before the branches are [expanded](#s:branch.expand), a lattice element used, but not defined,
in a `BeamLine` has parameter values that are the [default](#s:io.params) or are explicitly
set where the element is used in the `BeamLine`.
The parameter values of such a lattice element are independent of the parameter values set in the
definition of the element. Such an element will inherit the parameter values in the definition
when the branch is expanded.
If such an element is the target of a `set` done before branch expansion, `PARAMETER` is the
value of the parameter of the element. Example:
```{code} yaml
facility:
  - q1:                      # Defines q1
      kind: Quadrupole
      MagneticMultipoleP:
        Kn1L: 0.375

  - bline:
      kind: BeamLine
      line:
        - q1                # Use (but not define) q1. Kn1L is not set.
        - q1:               # Uses q1 and sets Kn1L.
            MagneticMultipoleP:
              Kn1L: 0.7

  - set:
      parameter: bline>>q1>MagneticMultipoleP.Kn1L
      value: PARAMETER + 0.01
```
Here the `set` matches both `q1` line items. For the first `q1`, `PARAMETER` is the default
value of `Kn1L`, which is zero, so the set gives this `q1` a `Kn1L` of 0.01.
For the second `q1`, `PARAMETER` is 0.7 and the set gives a `Kn1L` of 0.71.
In both cases, the value of `Kn1L` set on the `q1` in the line overrides the value of 0.375 from the
definition of `q1` when the branch is expanded.
To modify the parameter values that elements get from an element definition, put the
`set` under the [`post_expansion`](#s:facility) node.
Note: It is an error if `PARAMETER` is used when the parameter value being set is `null` (which
is the default for some parameters).

For any group of interdependent parameters, the setting of one member of the group nullifies previous
settings of all other members of the group. For example,
```{code} yaml
- s1:
    kind: Sextupole
    length: 0.27
    MagneticMultipoleP:
      Ks2: 0.34

- set:
    parameter: s1>MagneticMultipoleP.Ks2L
    value: ...
```
Here the `Ks2` value of `s1` has been set in the definition of `s1`. When the
`set` of `Ks2L` is done, this nullifies the setting of `Ks2` so that there
is no inconsistency. Note that for the sextupole skew multipole, 
there are four interdependent parameters: `Ks2`, `Ks2L`, `Bs2`, `Bs2L`.


Note: Pattern matching is not supported in the `value` expression.

It is an error for a `set` to target a parameter that is controlled by an `ABSOLUTE`
[controller](#s:controller), or a parameter that is interdependent with a controlled parameter.
For example, if `Ks2L` is controlled, a `set` of `Ks2`, `Bs2`, or `Bs2L` is an error.
A `set` of a parameter controlled by `RELATIVE` controllers is allowed as long as the set value
is not a deferred expression, since a parameter may not both have a deferred expression and be
controlled. Since controllers may be defined in any order, a PALS compliant parser checks for
these errors after both the `facility` and `post_expansion` lists are processed.

A `set` may also target a single [controller](#s:controller) variable, named exactly by its
`{controller-name}>{variable-name}` name, without wildcards. Such a `set` replaces the variable's
initial value, and `PARAMETER` is the initial value being replaced. Since initial values are
immediate expressions, the `set` value may not be a deferred expression, and since a controller
variable belongs to no element, the `set` value may not use `SELF`. It is an error to set a
controller variable that is controlled by an `ABSOLUTE` controller.

For sets that only have a value, an alternative compact form has the syntax:
```{code} yaml
- sets:
    - param1: value1
    - param2: value2
    ...
```

Deferred expressions may be used as `set` values. Such a value may not use `PARAMETER`, since the
parameter would then be defined in terms of itself, which would create an endless evaluation loop.
Example:
```{code} yaml
- set:
    parameter: B1>BendP.e1
    value: expr(2*PARAMETER)    # Error! Endless loop.
```
A deferred `set` value may use `SELF`. The value is stored on each parameter the `set` matches,
so `SELF` is the element holding it, matched each time the value is evaluated
(see [](#s:expressions)). Example:
```{code} yaml
- set:
    parameter: Q.*>MagneticMultipoleP.Kn1L
    value: expr(0.3 * SELF>length)    # Each matched element uses its own length.
```

A `set` replaces the existing value of a parameter with the `set` value.
This is true whether the existing value is an immediate or a deferred expression, and
whether the `set` value is an immediate or a deferred expression, subject to the restrictions
on controlled parameters above.

%---------------------------------------------------------------------------------------------------
(s:controller)=
## Controllers

A `Controller` is a construct that essentially bundles expressions used to set lattice
parameter values into one "package". 
While expressions can be used in place of controllers, 
controllers add a level of organization and modularity that make them useful constructs. 
Controllers typically represent a physical object like a power supply controlling magnet elements
in a machine. Example:
```{code} yaml
facility:
  - ps27:                             # Controller name
      kind: Controller
      control_type: ABSOLUTE           # Or RELATIVE.
      MetaP:
        description: Model Mitsubishi 800KL
      variables:
        - cur1: 0.023
        - cur2: 1e8 / c_light
        - ...
      controls:
        - parameter: Qa.*>MagneticMultipoleP.Ks2L  # Parameter control specification.
          expression: 0.075*sin(cur1) + 0.3*cur2
        - parameter: ...                           # Another specification
          expression: ...   
        ...
```
In this example, a controller called `ps27` has two variables, named
`cur1` and `cur2`, used to control parameters. The `variables` component is a list in the same
form as the compact [`variables` list](#s:constants): each item is a single-key map whose key is a
variable name and whose value is its initial value. 
If the value is omitted (e.g. `- cur3:`), the initial value defaults to zero.
The parameters controlled are set by the `controls` component. Each entry has a 
`parameter` component giving the [name match string](#s:parameter.matching) to 
match parameters to and an `expression` component that gives the arithmetic expression
used in setting the parameters matched to. 
In the above example, the first `controls` entry will match to the `Ks2L` 
component of all elements whose name begins with `Qa`, and the associated expression
is `0.075*sin(cur1) + 0.3*cur2`. In place of an `expression`, an
entry may use a table of points with interpolation. This is described in [](#s:controller.knots).

All variable names in the `variables` list must be unique.
Initial values for controller variables may be expressions. These are
[immediate expressions](#s:expressions), evaluated when the controller is reached in the
in-order walk of the `facility` or `post_expansion` list that it is in (see [](#s:lattice.expand)).
Like any immediate expression, an initial value may only name constants, variables, and
parameters defined earlier in the walk. The controller's own variables are the exception: an
initial value may use the controller's other variables, whatever order they are listed in,
as long as there is no circular dependency.
So the order in which controllers are defined matters for initial values, even though it does not
matter for controller evaluation.
Wrapping an initial value with `expr(...)` is an error.

Note: All controller `expression`s are implicitly considered to be ["deferred evaluation"](#s:expressions)
as it does not make sense for these expressions to be considered immediate.
Wrapping the expression with `expr(...)` is redundant and will be ignored.
For example, the expression `0.075*sin(cur1) + 0.3*cur2` in the example above is a deferred expression.

Besides control information, a controller can contain a [`MetaP`](#s:meta.params) parameter group
which aids in documentation and searching.

Controllers can control the variables of other controllers. The syntax for a controller 
variable is:
```{code} text
{controller-name}>{variable-name}
```
So, for example, with the above example, outside of the `ps27` controller the `cur1` variable
has the name `ps27>cur1`. This name is used to control the variable from another controller, as the
`parameter` of a `controls` entry, or to [`set`](#s:set) it. A controller variable may not be used
in any expression outside of its own controller. Within its own controller, a variable is used by
its plain name (`cur1`) in the `controls` expressions and in the initial values of the controller's
other variables.

While controllers can control the variables of other controllers,
[circular dependencies](#s:circular) are not allowed. The controllers therefore form a hierarchy. A controller
that does not control the variables of any other controller is at the bottom, and a controller is
above every controller whose variables it controls. Controllers are evaluated from the top down:
a controller is evaluated only after every controller that controls its variables has been
evaluated. This order does not depend on the order in which controllers are defined in the
PALS file.

There are two types of controllers that are differentiated by the setting of the controller's
`control_type` parameter. The possible settings of `control_type`:
```{code} yaml
ABSOLUTE          # Default. Absolute control.
RELATIVE          # Relative control.
```

`RELATIVE` type controllers are meant for simulating something like a control system orbit bump knob
where a change in the knob value results in changes to a set of steerings that are used to
locally change the orbit in a section of a machine. Example:
```{code} yaml
facility:
  - chrom_a:
      kind: Controller
      control_type: RELATIVE
      variables:
        - command: 0.4
      controls:
        - parameter: S1>MagneticMultipoleP.Kn2L
          expression: 5.62 * command + 0.02 * command^2
        - parameter: S2>MagneticMultipoleP.Kn2L
          expression: -4.72 * command + 0.13 * command^2
        ...

  - S1:
      kind: Sextupole
      MagneticMultipoleP:
        Kn2L: 0.33
```
Here `chrom_a` is a knob for controlling the chromaticity in a ring. `chrom_a` has a
variable `command` and varies a set of sextupoles. When the PALS file is read in, the
sextupole `Kn2L` strengths are set by the values in the elements themselves. In the above
example, the initial setting of `Kn2L` for element `S1` will be 0.33. After the lattice has
been read in by a simulation program, variation of the `command` setting of `chrom_a` will
result in variation of the controlled `Kn2L` parameter values. In the example, if the `command`
value is changed from `v1` (which is 0.4 at the beginning) to some other value `v2` the change
in `Kn2L` of `S1` will be:
```{code} yaml
change in MagneticMultipoleP.Kn2L = (5.62*v2 + 0.02*v2^2) - (5.62*v1 + 0.02*v1^2)
```

`ABSOLUTE` type controllers are meant for simulating something like power supplies controlling 
magnet strengths where the setting of the power supplies completely determine the magnet strengths.
Example:
```{code} yaml
facility:
  - ps1: 
      kind: Controller
      control_type: ABSOLUTE
      variables:
        - cur: 0.023
      controls:
        - parameter: a_kicker>MagneticMultipoleP.Kn0
          expression: 0.075*sin(cur)
        ...

  - ps2:
      kind: Controller
      control_type: ABSOLUTE
      variables:
        - cur: 0.044
      controls:
        - parameter: a_kicker>MagneticMultipoleP.Kn0
          expression: 0.123*cur
        ...
```
Here two controllers control the `Kn0` parameter of the `a_kicker` element.
In a case where there are multiple `ABSOLUTE` controllers controlling the same parameter,
the value of the parameter is the sum of the values set by the individual controllers.
In the present example, the resulting value of `Kn0` for `a_kicker` would be (this is a formula,
not a PALS expression):
```{code} text
a_kicker>MagneticMultipoleP.Kn0 = 0.075*sin(ps1>cur) + 0.123*ps2>cur
```

A given lattice parameter may be controlled by multiple `ABSOLUTE` controllers or multiple `RELATIVE` 
controllers but may not (because it does not make sense) be controlled by both `ABSOLUTE` and
`RELATIVE` controllers.

A given lattice parameter may not be assigned a deferred evaluation expression and be controlled 
by a controller.

(s:controlled.use)=
Controllers are evaluated together with [deferred expressions](#s:expressions) during
[lattice expansion](#s:lattice.expand). Whenever a parameter controlled by `ABSOLUTE` controllers,
or a parameter interdependent with one, is used by an expression, by branch expansion, or by the
reference parameter calculations, the expressions of those controllers are evaluated at that point.
The controlled parameter is set to their sum, and the parameters interdependent with it are
recalculated. A controlled parameter therefore behaves like a parameter defined by a deferred
expression. In particular, an [immediate expression](#s:expressions) may use a controlled
parameter. It keeps the value that the controllers give when it is evaluated, even if a variable
of one of those controllers is later changed by a [`set`](#s:set). The same holds for a controller
variable that is controlled by an `ABSOLUTE` controller, where it is used within its own
controller, the only place a controller variable may be used in an expression.

A use of a controlled parameter sees only the controllers defined up to that point in lattice
expansion, where a controller in the `post_expansion` list is defined when the walk of that list
reaches it. The evaluation of deferred expressions and the reference parameter calculations are
redone at the end of lattice expansion, so a use by them before a controller is defined is not an
error. Any other use is an error if it comes before the definition of an `ABSOLUTE` controller
that controls the parameter or a parameter interdependent with it. Such uses are uses by immediate
expressions, including the initial values of controller variables, directly or through a deferred
expression that is evaluated because the immediate expression needs it, and uses by branch
expansion. For example, a value needed for branch expansion may not use a parameter that is
controlled by an `ABSOLUTE` controller in the `post_expansion` list.
Since controllers may be defined in any order, a PALS compliant parser checks for this error
after both the `facility` and `post_expansion` lists are processed.

Parameters controlled by `RELATIVE` controllers may be used by any expression, since
`RELATIVE` controllers do not change parameter values during lattice expansion.

%---------------------------------------------------------------------------------------------------
(s:controller.knots)=
### Control Using Knots

Instead of using an expression, a `controls` entry may define the dependence of the controlled
parameters on a controller variable using a set of points, called **knots**, with interpolation in
between. This is useful, for example, for a measured magnet excitation curve or for a ramp as a
function of time. A controller may have both entries that use knots and entries that use an
expression. Example:
```{code} yaml
facility:
  - ramp1:
      kind: Controller
      control_type: ABSOLUTE               # Or RELATIVE.
      variables:
        - time: 0.5
        - cur: 12.0
      interpolation: AKIMA                 # Default interpolation. Or LINEAR.
      x_knot: [0.0, 1.0, 2.0, 4.0]         # Default variable values at the knots.
      controls:
        - parameter: Qa.*>MagneticMultipoleP.Kn1L    # Uses the x_knot of the controller.
          variable: time
          interpolation: LINEAR                      # Used in place of AKIMA.
          y_knot: [0.10, 0.15, 0.30, 0.32]
        - parameter: Qb1>MagneticMultipoleP.Kn1L     # Uses its own x_knot.
          variable: cur
          x_knot: [0.0, 8.0, 15.0, 30.0, 40.0]
          y_knot: [0.0, -0.10, -0.19, -0.35, -0.40]
        - parameter: Qc1>MagneticMultipoleP.Kn1L     # Uses an expression.
          expression: 0.07*time + 0.002*cur
```
The components used with knots are:
```{code} yaml
interpolation: AKIMA    # [enum] Default interpolation for the controls entries.
x_knot:                 # [list] Default x_knot for the controls entries.
controls:
  - parameter:          # [string] Parameter(s) to control.
    variable:           # [string] Variable the knots are a function of. Optional if only one.
    interpolation:      # [enum] AKIMA or LINEAR. Default is the controller interpolation.
    x_knot:             # [list] Variable values at the knots. Default is the controller x_knot.
    y_knot:             # [list] Values at the knots. Used in place of expression.
```
The `x_knot` list outside of the `controls` node
is used by all `controls` entries that have a `y_knot` list but do
not have an `x_knot` list of their own. The {math}`i`-th knot of an entry is {math}`(x_i, y_i)` where
{math}`x_i` and {math}`y_i` are the {math}`i`-th values in the `x_knot` list used by the entry and in
the `y_knot` list of the entry. In the above example, the knots for the `Qa.*` entry are (0.0, 0.10),
(1.0, 0.15), (2.0, 0.30), and (4.0, 0.32).

Similarly, the `interpolation` setting outside of the `controls` node is used by all entries 
that use knots but do not have an `interpolation` setting of their own.

The `variable` component gives the name of the controller variable that the knots of the entry are a
function of. This is the name of the variable as it appears in the `variables` list, such as
`cur` (and not `ramp1>cur`). An entry that uses knots is a function of this one variable only. Different
entries may use different variables. If the controller has only one variable, `variable` may be
omitted.

The rules for using knots are:
- Every `controls` entry must have either an `expression` or a `y_knot` list but not both.
- An entry with a `y_knot` list must have an `x_knot` list, either its own or `x_knot` defined outside
  of the `controls` node.
- If the controller has more than one variable, an entry with a `y_knot` list must have a `variable`
  component. The variable named must be in the `variables` list of the controller.
- An entry with an `expression` may not have a `variable`, `interpolation`, or `x_knot` component.
- An entry that uses knots must have at least two, and its `y_knot` list must have the same number of
  values as the `x_knot` list that it uses. Entries that use different `x_knot` lists may have different
  numbers of knots.
- The values in an `x_knot` list must be strictly increasing. They do not have to be equally spaced.
- The `x_knot` and `y_knot` values may be expressions. Like the initial values of controller
  variables, these are [immediate expressions](#s:expressions), and wrapping one with `expr(...)`
  is an error. Unlike initial values, they may not use the variables of the controller.

In all other respects, an entry that uses knots is like an entry that uses an expression, with the
interpolated function {math}`y(x)`, where {math}`x` is the value of the variable used by the entry,
taking the place of the `expression`. For example, with a `RELATIVE` controller, if the variable is
changed from {math}`v_1` to {math}`v_2`, the change in a parameter controlled using knots is
{math}`y(v_2) - y(v_1)`.

The possible settings of `interpolation` are:
```{code} yaml
AKIMA             # Default. Akima cubic spline.
LINEAR            # Straight line between neighboring knots.
```
%
- **LINEAR**

  In the interval between knots {math}`i` and {math}`i+1`:
  ```{math}
  :label: knotlinear
  y(x) = y_i + m_i \, (x - x_i), \qquad m_i = \frac{y_{i+1} - y_i}{x_{i+1} - x_i}
  ```
%
- **AKIMA**

  The Akima spline {footcite:p}`Akima:Spline` is a piecewise cubic that passes through all of the
  knots and has a continuous first derivative. It is local, in that moving a knot only affects
  the curve near that knot, and it is less prone to overshoot than a cubic spline with a continuous
  second derivative. With {math}`N` knots, where {math}`N` is four or more, the slope {math}`t_i`
  of the curve at knot {math}`i` is
  ```{math}
  :label: knotslope
  t_i = \frac{|m_{i+1} - m_i| \, m_{i-1} + |m_{i-1} - m_{i-2}| \, m_i}
             {|m_{i+1} - m_i| + |m_{i-1} - m_{i-2}|}
  ```
  where {math}`m_i` is given in Eq. [](#knotlinear). If the denominator is zero,
  {math}`t_i = (m_{i-1} + m_i)/2`. The {math}`m_i` that are needed beyond the ends of the knots are
  ```{math}
  :label: knotends
  \begin{aligned}
    m_0 &= 2 \, m_1 - m_2, & m_{-1} &= 2 \, m_0 - m_1, \\
    m_N &= 2 \, m_{N-1} - m_{N-2}, \quad & m_{N+1} &= 2 \, m_N - m_{N-1}
  \end{aligned}
  ```
  In the interval between knots {math}`i` and {math}`i+1`, with {math}`h = x_{i+1} - x_i` and
  {math}`u = x - x_i`:
  ```{math}
  :label: knotakima
  y(x) = y_i + t_i \, u + \frac{3 \, m_i - 2 \, t_i - t_{i+1}}{h} \, u^2 +
         \frac{t_i + t_{i+1} - 2 \, m_i}{h^2} \, u^3
  ```
  With three knots, {math}`y(x)` is the parabola that passes through the knots. With two knots,
  {math}`y(x)` is the straight line that passes through the knots.

When the variable used by an entry is outside of the range of the `x_knot` values of the entry,
{math}`y(x)` is extrapolated using the function for the interval at that end. With `LINEAR`, there
is no limit to the extrapolation. With `AKIMA`, where extrapolation quickly becomes unreliable, it is
an error for the variable to be outside of the range by more than the length of the interval at that
end. In the example above, `cur` must be in the range from -8.0 to 50.0 due to the `Qb1` entry, and
there is no limit on `time` since the `Qa.*` entry uses `LINEAR` interpolation.

%---------------------------------------------------------------------------------------------------
(s:adjust)=
## Adjustments

The calculated value of a given quantity can vary from simulation program to simulation program
due to differing physics models. An example is the tune of a machine. For some calculations, this
variation may be problematical. To alleviate this, the `adjustments` construct can be used as
a hint to a program as to how to correct a lattice before any simulations are done.
An `adjustments` block is put as a sub-node of the `PALS` node. The syntax of this is:
```{code} yaml
PALS:
  adjustments:
    - optimize:
        ...
    - optimize:
        ...
```
The `adjustments` block has a number of `optimize` subblocks. Each `optimize` subblock represents
an optimization where a set of parameters are varied in order to get a set of target parameters
to be specific values.

Each `optimize` block has the syntax:
```{code} yaml
  - optimize:
      - vary: 
          parameter: <parameters-to-vary>   # [name] Parameter(s) to vary
          weight: <weight>                  # [-] Optional variable weight. Default is 0.
      - vary: 
          ...
      - target:
          parameter: <target-parameter>     # Data Parameter(s) to optimize
          branch: <branch-name>             # [name] Optional branch of the target parameter.
          value: <value>                    # Optimum value
          weight: <weight>                  # [-] Optional datum weight. Default is 1.
      - target:
          ...
```   
The `vary` nodes specify the parameters to be varied and the `target` nodes specify the data target
parameters and data target values to optimize. The merit function {math}`M` to minimize is:
```{math}
M = \sum_i w_i \left[ \delta D_i \right]^2 + \sum_j w_j \left[ \delta V_j \right]^2
```
where {math}`\delta D_i` is the difference between datum value and the target value, {math}`\delta V_j`
is the difference between the variable's value and its initial value before any optimization, and
the {math}`w_i` and {math}`w_j` are the data and variable weights respectively which default to one
and zero respectively.

Some [lattice parameters](#c:lattice.params), such as tunes and chromaticities, belong to a
branch of the lattice rather than to the lattice as a whole, and a lattice can have more than one
such branch, for example two rings. The optional `branch` component of a `target` names the
branch that the target parameter belongs to. It is needed only when the target parameter
could belong to more than one branch.

Example:
```{code} yaml
PALS:
  adjustments:
    - optimize:
        - vary:
            parameter: Qa,Qb>MagneticMultipoleP.Kn1
        - target:
            parameter: fractional_tune_a
            value: 0.37
        - target:
            parameter: fractional_tune_b
            value: 0.53
```
