%---------------------------------------------------------------------------------------------------
(s:particle.params)=
## ParticleP: Particle Coordinates Parameters

The `ParticleP` parameter group contains parameters for describing single particle coordinates
or a beam particle distribution that is Gaussian distributed.
For a [BeginningEle](#s:beginningele) element, `ParticleP` is an input parameter group that sets the
particle coordinates at the start of a branch.
For all other element kinds that have a [ReferenceP](#s:ref.params) group, `ParticleP` is an
[output parameter](#s:io.params) group.

Note that PALS itself does not define how any `ParticleP` component is calculated: that is outside
the scope of PALS.
A program is free to track particles and write the resulting coordinates out for each element of an
expanded lattice so that other programs may read them back in.

The components of this group are:
```{code} yaml
ParticleP:                    # <> denotes average over distribution
  x:             0            # <x>  x  phase space component
  px:            0            # <px> px phase space component
  y:             0            # <y>  y  phase space component
  py:            0            # <py> py phase space component
  z:             0            # <z>  z  phase space component
  pz:            0            # <pz> pz phase space component
  spin_x:        0            # <Sx> Spin x-component
  spin_y:        0            # <Sy> Spin y-component
  spin_z:        0            # <Sz> Spin z-component
  sigma_xx:      null         # <Δx^2>
  sigma_xpx:     null         # <Δx*Δpx> 
  sigma_xy:      null         # <Δx*Δy> 
  sigma_xpy:     null         # <Δx*Δpy> 
  sigma_xz:      null         # <Δx*Δz> 
  sigma_xpz:     null         # <Δx*Δpz> 
  sigma_pxpx:    null         # <Δpx^2>
  sigma_pxy:     null         # <Δpx*Δy> 
  sigma_pxpy:    null         # <Δpx*Δpy> 
  sigma_pxz:     null         # <Δpx*Δz> 
  sigma_pxpz:    null         # <Δpx*Δpz> 
  sigma_yy:      null         # <Δy^2>
  sigma_ypy:     null         # <Δy*Δpy>
  sigma_yz:      null         # <Δy*Δz>
  sigma_ypz:     null         # <Δy*Δpz>
  sigma_pypy:    null         # <Δpy^2>
  sigma_pyz:     null         # <Δpy*Δz>
  sigma_pypz:    null         # <Δpy*Δpz>
  sigma_zz:      null         # <Δz^2>
  sigma_zpz:     null         # <Δz*Δpz>
  sigma_pzpz:    null         # <Δpz^2>
```
where {math}`\Delta x = x - \langle x \rangle` is the deviation from the average, and similarly for {math}`\Delta p_x`, {math}`\Delta y`, etc.
When describing a single particle, the `sigma` parameters are not relevant. 
