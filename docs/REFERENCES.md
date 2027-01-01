# References

The papers themselves are not kept in this repository. Follow the links.

1. **M. Boeff**, *Micromechanical Modelling of Fatigue Crack Initiation and Growth*,
   doctoral thesis, Fakultät für Maschinenbau, Ruhr-Universität Bochum, 2016.
   URN: `urn:nbn:de:hbz:294-50828`
   (<https://nbn-resolving.org/urn:nbn:de:hbz:294-50828>; free full text in the university repository).
   Section 2.4 (pp. 41–52) gives the periodic boundary conditions implemented here:
   the naming of faces, edges and vertices, the "Coupling-U" scheme, and the use of `*Equation` in Abaqus.

2. **R. J. M. Smit, W. A. M. Brekelmans, H. E. H. Meijer**, "Prediction of the mechanical behavior of
   nonlinear heterogeneous systems by multi-level finite element modeling",
   *Computer Methods in Applied Mechanics and Engineering* 155 (1–2), 181–192, 1998.
   <https://doi.org/10.1016/S0045-7825(97)00139-4>.
   The source the thesis cites for the periodic boundary conditions.

3. **R. Hill**, "Elastic properties of reinforced solids: some theoretical principles",
   *Journal of the Mechanics and Physics of Solids* 11 (5), 357–372, 1963.
   <https://doi.org/10.1016/0022-5096(63)90036-X>.
   Background on the representative volume element.

BibTeX:

```bibtex
@phdthesis{boeff2016,
  author = {Boeff, Martin},
  title  = {Micromechanical Modelling of Fatigue Crack Initiation and Growth},
  school = {Fakult{\"a}t f{\"u}r Maschinenbau, Ruhr-Universit{\"a}t Bochum},
  year   = {2016},
  note   = {urn:nbn:de:hbz:294-50828},
}

@article{smit1998,
  author  = {Smit, R. J. M. and Brekelmans, W. A. M. and Meijer, H. E. H.},
  title   = {Prediction of the mechanical behavior of nonlinear heterogeneous systems by multi-level finite element modeling},
  journal = {Computer Methods in Applied Mechanics and Engineering},
  volume  = {155},
  number  = {1-2},
  pages   = {181--192},
  year    = {1998},
  doi     = {10.1016/S0045-7825(97)00139-4},
}

@article{hill1963,
  author  = {Hill, Rodney},
  title   = {Elastic properties of reinforced solids: some theoretical principles},
  journal = {Journal of the Mechanics and Physics of Solids},
  volume  = {11},
  number  = {5},
  pages   = {357--372},
  year    = {1963},
  doi     = {10.1016/0022-5096(63)90036-X},
}
```
