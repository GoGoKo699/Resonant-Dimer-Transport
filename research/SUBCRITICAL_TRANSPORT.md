# The velocity edge below the rest-binding threshold

An attraction slightly weaker than the rest-binding threshold cannot bind a
pair at zero total momentum. A moving dimer still exists beyond a nonzero
momentum. Its fastest velocities are approached as its binding gap and
contact overlap vanish. The same onsite source and both-position detector
used at resonance resolve how quickly the absolute coincidence probability
vanishes near this velocity edge.

## 1. Statement and scales

Use the [microscopic model](SPECTRAL_PROOF.md#1-a-fully-specified-microscopic-model)
with $`\tfrac12\lt z\lt 1`$ and $`U\lt U_c`$. Set

```math
\varepsilon=J(U^{-1}-U_c^{-1})>0,\qquad
\rho=\varepsilon^{1/(1-z)},\qquad
T_P=\epsilon_z(P).
```

The parameters $`z`$ and $`J`$ are fixed while $`\varepsilon\downarrow0`$.
Let $`F=F_z`$ be the subtracted continuum resolvent defined in the
[detuning proof](DETUNING_CROSSOVER.md#3-continuum-profile-and-its-endpoint-behavior),
including its exact edge value $`F(1)\gt 0`$. Its unique zero below the
continuum is $`c_z\in(0,1)`$.

**Momentum and velocity edge.** For all sufficiently small
$`\varepsilon\gt 0`$, there is a threshold $`P_c\in(0,\pi)`$. The unique
below-continuum contact pole exists exactly for $`P_c\lt |P|\le\pi`$.
At $`|P|=P_c`$ the contact resolvent reaches its threshold and has no
normalizable pole. Write

```math
k_c=F(1)^{-1/(1-z)},\qquad K_-=zF(1).
```

Then $`P_c/\rho\to k_c`$. The edge of the support of the **limiting,
unconditional velocity distribution** is

```math
\boxed{v_{\max}(U)=T'_{P_c}\sim\frac{J}{\varepsilon}K_-.}
```

The equality uses the supremum of absolute velocities on the open bound
band. The contact weight vanishes as $`|P|\downarrow P_c`$.

**Unconditional event.** Let $`Q_U(v)`$ be the infinite-lattice, long-time
probability of a coincidence with $`|X|\gt vt`$, as in the
[onsite transport proof](TRANSPORT_PROOF.md#1-model-source-and-detector).
For $`k\gt k_c`$ define $`s(k)\in(c_z,1)`$, velocity $`V_-`$, and
normalization $`D_-`$ by

```math
\begin{aligned}
F(s(k))&=k^{z-1},\\
V_-(k)&=k^{z-1}\left[z s(k)-(1-z)\frac{F(s(k))}{F'(s(k))}\right],\\
D_-(k)&=k^{1-2z}F'(s(k)).
\end{aligned}
```

For each fixed scaled velocity $`v\gt 0`$,

```math
\begin{aligned}
\rho^{-(4z-1)}Q_U(Jv/\varepsilon)
&\longrightarrow \left(\frac J{U_c}\right)^4 \mathcal H_-(v),\\
\mathcal H_-(v)&=\frac1\pi\int_{k_c}^\infty
\mathbf 1_{\{V_-(k)>v\}}D_-(k)^{-2}\,dk .
\end{aligned}
```

The function $`\mathcal H_-`$ is positive for $`0\lt v\lt K_-`$ and zero for
$`v\ge K_-`$. Near the edge, put $`g=z/(1-z)\gt 1`$. For $`\xi\downarrow0`$,

```math
\boxed{\mathcal H_-(K_-(1-\xi))\sim C_z\,\xi^{(2g-1)/\min\{1,g-1\}},\qquad C_z>0.}
```

At $`z=3/4`$, the exponent is five. At a fixed fractional velocity
below the edge, the coincidence probability per prepared pair is of
order $`\varepsilon^8`$ at this exponent. The limits take long time at fixed
$`U`$, then $`\varepsilon\downarrow0`$, then $`\xi\downarrow0`$.

## 2. Threshold and its derivative

For $`P\gt 0`$ and gap $`\Delta\ge0`$, put
$`S(P,\Delta)=I_P(T_P-\Delta)`$. The
[exact-edge estimate](THRESHOLD_ENDPOINT.md) gives

```math
J[S(P,0)-I_0(0)]=P^{1-z}[F(1)+o(1)].
```

To locate the maximum even arbitrarily close to the merger, also control
the derivative at fixed gap. Write $`h=\Delta/(JP^z)`$. For $`h`$ in a fixed
compact interval extending to zero,

```math
JP^z\partial_P S(P,\Delta)
=(1-z)F(1-h)+z h F'(1-h)+o(1).
```

At zero gap the product $`hF'(1-h)`$ is defined as zero. To justify the
derivative, use uncentered relative momentum with cusps at $`p=0,P`$. On
the momentum circle, use a smooth cutoff $`\chi(p/P)`$ near zero, its image
under $`p\mapsto P-p`$ near $`P`$, and the remaining part. The two cusp
integrals are equal after recentering, so the differentiated denominator
in each fixes its cusp. The bounds below hold as $`P\to0`$, uniformly in
the nonnegative gap.

Near $`p=0`$ the lower bound
$`\epsilon_z(p)+\epsilon_z(P-p)-T_P\ge cJ|p|^z`$ follows by
[exact-edge subadditivity estimates](THRESHOLD_ENDPOINT.md#proof-of-the-endpoint-limit).
The numerator in the derivative is
$`|\epsilon_z'(P-p)-\epsilon_z'(P)|\le CJP^{z-2}|p|`$ on the same
neighborhood. Thus the derivative integrand at its cusp is bounded by
$`CJ^{-1}P^{z-2}|p|^{1-2z}`$, which is integrable at zero. Differentiating
the cutoff contributes on a region where $`|p|\asymp P`$ and gives total
size $`O(J^{-1}P^{-z})`$. On the exterior $`|p|\ge MP`$, with fixed
large $`M`$, the denominator is bounded below by $`cJ|p|^z`$ and its
derivative has magnitude at most $`CJP^{z-1}`$. The integrated exterior
size normalized by $`JP^z`$ is $`O(M^{1-2z})`$. These bounds also apply
to the corresponding continuum integrals. On the remaining compact
set in $`p/P`$, scaled chord dispersions and their regular derivatives
converge. Dominated convergence along any sequence of gaps with
$`h`$ convergent in the chosen compact interval identifies the limit.
The homogeneous continuum expression is the derivative at fixed
$`\Delta`$ of $`P^{1-z}F(1-\Delta/(JP^z))/J`$. Its limiting formula at
$`h=0`$ agrees with the same dominated cusp calculation.

At $`\Delta=0`$ the derivative is asymptotically
$`(1-z)F(1)/(JP^z)\gt 0`$. This gives a unique small positive solution
$`P_c`$ of $`S(P_c,0)=U^{-1}`$ and $`P_c/\rho\to k_c`$. The
threshold strictly exceeds $`I_0(0)`$ at every nonzero $`P`$ by strict
subadditivity and is continuous there, with a uniform positive
difference on a compact set away from zero. Thus for small enough
$`\varepsilon`$ it exceeds $`U^{-1}`$ throughout that set. The
monotonicity of $`I_P(E)`$ in $`E\lt T_P`$ and its zero limit as
$`E\to-\infty`$ establish the claimed pole domain. The threshold
wave function is proportional to $`(A_P-T_P)^{-1}`$. Its square is
nonintegrable at either cusp for $`2z\gt 1`$, so it contributes no
normalized bound atom.

## 3. Cusp asymptotics and the maximum velocity

Let $`\beta=(1-z)/z=1/g`$. For small $`h\gt 0`$, subtract the resolvent
at the continuum edge before scaling each cusp. With
$`A_z=2/[z\sin(\pi\beta)]`$, the resulting relations are

```math
F(1)-F(1-h)\sim A_z h^\beta,\qquad
F'(1-h)\sim A_z\beta h^{\beta-1}.
```

Each cusp has leading denominator $`|x|^z`$ with an $`O(|x|)`$
correction. Scale $`x=h^{1/z}y`$ in the subtraction and in the
derivative. The scaled integrands are dominated respectively by
constants times $`|y|^{-z}(1+|y|^z)^{-1}`$ and
$`(1+|y|^z)^{-2}`$. Each has integrable tails since $`2z\gt 1`$.
Away from the cusps the subtraction is $`O(h)`$ and the derivative
is $`O(1)`$. Each positive side of a cusp contributes the integral

```math
\int_0^\infty\frac{dy}{y^z(1+y^z)}
=\frac{\pi}{z\sin(\pi\beta)} .
```

The integral with denominator $`(1+y^z)^2`$ is $`\beta`$ times
this value. Together with both sides of both cusps and the
$`1/(2\pi)`$ normalization this gives the displayed constants.

The same argument, now centering at each **lattice** cusp and
scaling its distance by $`P h^{1/z}`$, gives

```math
I'_P(T_P-\Delta)\sim J^{-2}P^{1-2z}A_z\beta h^{\beta-1}
```

as $`P\downarrow0`$ and $`h\downarrow0`$ jointly. The scaled linear
correction from the other particle's dispersion is
$`O(h^{1/z-1}|y|)`$ at fixed $`y`$ and the same cusp lower bound
provides an integrable majorant. At a fixed sufficiently small
$`P\gt 0`$ the analogous law holds as $`\Delta\downarrow0`$ because
the leading microscopic cusp coefficient is $`J`$.

On the bound band, $`S(P,\Delta(P))=U^{-1}`$ with
$`\Delta(P)=T_P-E_d(P)\gt 0`$. Differentiation yields
$`\Delta'(P)=S_P/I'_P`$. Near the merger $`S_P\gt 0`$ and

```math
0<\Delta'(P)\le CJP^{z-1}h^{1-\beta}.
```

Thus the lattice velocity approaches $`T'_{P_c}`$ from below and
is positive in a sufficiently small scaled neighborhood of $`P_c`$.
Since $`T'_P`$ decreases strictly for small $`P\gt 0`$, no point in
this neighborhood has greater absolute velocity.

For every compact interval of $`k=P/\rho\gt k_c`$ separated from
the merger, the [differentiated below-edge resolvent limit](DETUNING_CROSSOVER.md#4-uniform-lattice-scaling-including-the-derivative)
applies with the sign of the inverse-coupling offset reversed.
Its domain stays a fixed distance below the scaled edge. It gives
$`e_\rho=E_d(\rho k)/(J\rho^z)\to k^zs(k)`$ in $`C^1`$ and
$`(U/J)^2 Z(\rho k)/\rho^{2z-1}\to D_-(k)^{-1}`$. The limiting
velocity satisfies

```math
0 \lt V_-(k) \lt z k^{z-1} \lt z k_c^{z-1}=K_-.
```

For the lower bound use convexity and $`F(c_z)=0`$ to obtain
$`F(s)/F'(s)\le s-c_z`$. The bracket in $`V_-`$ then exceeds
$`(2z-1)s+(1-z)c_z\gt 0`$. The upper bound follows from $`s\lt 1`$
and $`F(s)\gt 0`$. At the merger $`F'(s)\to\infty`$, so
$`V_-(k)\to K_-`$ as $`k\downarrow k_c`$.
The continuum velocity also decreases strictly in $`k`$. As a
function of $`s`$ it is $`zsF-(1-z)F^2/F'`$, whose derivative
is $`zsF'+(3z-2)F+(1-z)F^2F''/(F')^2`$. This is positive for
$`z\ge2/3`$. For $`z\lt 2/3`$, substituting $`F\lt sF'`$ in the
negative term gives the positive lower bound $`(4z-2)sF'`$.
Since $`s(k)`$ decreases strictly, this yields one superlevel interval
for every $`0\lt v\lt K_-`$.

For $`P/\rho\ge M`$ with $`P`$ still small, the inverse-coupling
offset normalized by $`P^{1-z}`$ is at most $`M^{z-1}`$.
Monotonicity in $`E`$ then brackets the scaled lattice energy
near $`c_z`$, where the same regular differentiated resolvent limit
bounds $`|E'_d(P)|\le C JP^{z-1}`$. This gives the bound
$`C M^{z-1}`$ after velocity rescaling. For $`P`$ bounded away
from zero, the pole has a uniform gap, and the derivative is
bounded independently of detuning. These two outer ranges
cannot contain a maximizer for small enough detuning and large
fixed $`M`$. Between those ranges and the merger neighborhood,
the strict continuum inequality gives a uniform gap below $`K_-`$.
This proves that the exact lattice velocity supremum is
$`T'_{P_c}`$. The pole residue is positive at each interior fiber,
so the limiting coincidence measure has this support edge.

## 4. Coincidence probability and its edge power

At fixed weaker attraction, the rank-one formula in the
[transport proof](TRANSPORT_PROOF.md#2-a-contact-measurement-separates-the-bound-branch-from-the-continuum)
still gives an absolutely continuous component throughout the
continuum, with the sole below-band atom on the bound domain.
At a merger fiber the divergent edge density is integrable,
with power $`(\omega-T_P)^{-\beta}`$ from the same cusp law,
and there is no atom. The finitely many exceptional energies
in each fiber leave no room for singular continuous mass.
Extend $`Z(P)`$ by zero outside the bound domain. The continuum
amplitude tends to zero by the Riemann–Lebesgue lemma and is bounded
by one in each fiber. Dominated Parseval and the same argument
for the characteristic function then give the $`Z(P)^2`$-weighted
pushforward under $`E_d'(P)`$ for the actual position measurement.
The pole-free momentum region is included in the experiment.
At each fixed weak detuning $`E_d`$ is analytic on $`(P_c,\pi)`$.
To see this, write the below-edge lattice integral in the
uncentered coordinate and map each arc $`[0,P]`$ and
$`[P,2\pi]`$ to the unit interval. On an interior momentum
neighborhood the dispersion factors at the pinned cusp endpoints
are analytic functions of $`P`$ times fixed powers of the
distance to the endpoint. The nonzero pole gap bounds the
denominator uniformly there and $`I'_P(E)\gt 0`$ permits analytic
implicit differentiation. The velocity is nonconstant, since it
is strictly below its right-hand limit at the merger. Thus the
limiting measure has no atom at a positive velocity threshold
and the sharp event has the stated long-time limit.

For positive velocity thresholds the large-momentum estimates
confine the event to a compact interval of $`k`$. At its lower
endpoint the cusp estimate bounds the scaled residue and it
vanishes on approach to the merger. At other points the
continuum profile limits apply. Strictly decreasing continuum
velocity makes every fixed positive superlevel boundary a
zero-measure set. Changing variables
$`P=\rho k`$ in the pushforward gives the limit in Section 1,
including the factor $`1/\pi`$ from the two momentum signs.
The two distinct source and detector overlaps account for
the square of the residue.

For a shrinking velocity window, let $`x=k-k_c\gt 0`$ and

```math
B=\left[\frac{(1-z)F(1)}{A_z k_c}\right]^g,\qquad
R=\frac{k_c^{2z-1}}{A_z\beta}B^{1-\beta}.
```

Using the cusp asymptotics in $`F(s(k))=k^{z-1}`$ gives
$`1-s(k)\sim Bx^g`$. The differentiated identity gives
$`-s'(k)\sim gBx^{g-1}`$, and $`D_-(k)^{-1}\sim Rx^{g-1}`$.
The velocity deficit consists of the change in threshold
velocity and the positive derivative of the gap:

```math
K_--V_-(k)
=z[k_c^{z-1}-k^{z-1}]+z k^{z-1}(1-s(k))-k^z s'(k).
```

Its leading linear coefficient is $`L=z(1-z)k_c^{z-2}`$
and its leading gap derivative coefficient is $`G=k_c^z gB`$.
Set $`m=\min\{1,g-1\}`$ and $`A_{\rm v}=G`$ when $`g\lt 2`$,
$`A_{\rm v}=L+G`$ when $`g=2`$, and $`A_{\rm v}=L`$ when
$`g\gt 2`$. Then $`K_--V_-(k)\sim A_{\rm v}x^m`$ and the
superlevel interval can be squeezed between endpoint windows
with lengths asymptotic to $`(K_-\xi/A_{\rm v})^{1/m}`$.
The strict profile bound away from the merger excludes other
intervals arbitrarily close to the edge. Integrating
$`R^2x^{2g-2}/\pi`$ gives

```math
C_z=\frac{R^2}{\pi(2g-1)}
\left(\frac{K_-}{A_{\rm v}}\right)^{(2g-1)/m}.
```

The exponent changes behavior at $`z=2/3`$ because the gap
derivative dominates for $`z\lt 2/3`$ and threshold curvature
dominates for $`z\gt 2/3`$.

## 5. Attribution and checks

The [arbitrary-momentum contact scattering framework of Sun, Feng and Zhang](https://doi.org/10.1038/s42005-026-02580-0)
supplies the continuum pole equation. The existing
[exact lattice-edge analysis](THRESHOLD_ENDPOINT.md) supplies
the leading momentum-threshold coefficient. The new calculation
connects the bound-state merger to the exact lattice velocity
supremum and to the absolute contact-detection weight there.
[Huo and Zhang](https://arxiv.org/abs/2610.16126) compare the
low-energy zero-total-momentum scattering law for extended
interactions with contact theory. [Yao, Sun and Feng](https://arxiv.org/abs/2611.36025)
derive dynamical scaling for suitably rescaled low-energy initial
packets at resonance and study density profiles. Here the lattice
source stays one onsite pair and the observable is the detuned
two-position coincidence measure.

At $`z=3/4`$ numerical integration gives $`k_c\simeq0.04717`$
and $`K_-\simeq1.60937`$. The
[stronger-side profile](DETUNING_CROSSOVER.md#7-interpretation-computation-and-attribution)
has its previously located maximum near $`0.10517`$.
Those numbers are quadrature diagnostics. The
[subcritical verifier](../REPRODUCIBILITY.md#subcritical-momentum-and-weight-checks)
exercises the edge, pole, and weighted laws. The asymptotic
results above take the limiting position distribution at each
detuning. The existing [joint waiting-time theorem](OBSERVATION_TIME.md)
applies on the stronger-attraction side under its stated conditions.
