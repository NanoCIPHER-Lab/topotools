.. TopoTools documentation master file, created by
   sphinx-quickstart on Sat Feb  7 00:07:52 2026.
   You can adapt this file completely to your liking, but it should at least
   contain the root `toctree` directive.

About TopoTools
=======================

TopoTools is a VMD plugin for manipulating topology information. It is meant to be a complementary tool to psfgen, which is very much optimized for building topologies for biomolecules. TopoTools consists of a generic middleware script layer that makes access to the topology related data stored in VMD more convenient than the existing very basic API, but it also has a number of high-level tools that allow reading and writing of topology file formats that cannot be parsed by the molfile plugins (as they need additional information not available to molfile plugins), parsing of parameter and residue database files for generation of complete input files for MD codes like LAMMPS and HOOMD-blue, and replicating or combining multiple systems (i.e. VMD "molecules").

To find out which version of topotools you have, please open the VMD text mode console and type: package require topotools. This should return the version number of the plugin that you have installed.

Example:

``vmd > package require topotools 1.9``

Please file bug reports and feature requests as GitHub issues: https://github.com/NanoCIPHER-Lab/topotools.

Learn how to use TopoTools from the on-line tutorial.

This package was written by Axel Kohlmeyer. It contains contributed features from:

Josh Vermaas (fully working gromacs topology files for CHARMM)
Konstantin W (replicatemols for non-orthogonal cells)
It is currently maintained by the groups of Jacob Gissinger (Stevens Institute of Technology) and Josh Vermaas (Michigan State University).

Please cite TopoTools as:

Axel Kohlmeyer & Josh Vermaas, (2022). TopoTools: Release 1.9

https://doi.org/10.5281/zenodo.598373

.. toctree::
   :maxdepth: 1
   :numbered:
   :caption: Contents:

   Scope and Usage <scope_usage>
   Main Interface <main_interface>
   File I/O Commands <file_io>
   Utility Functions <utilities>
