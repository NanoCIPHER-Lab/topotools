Utility Functions
=================

These are convenient tools built on top of the TopoTools API. You can access them directly using the ``::TopoTools::`` namespace prefix or import them into your current namespace using ``namespace import ::TopoTools::<pattern>``.

mergemols <list of molecule ids>
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Combines multiple separate molecules into a single new molecule. This operation is non-destructive. It returns the molecule ID of the new molecule, or -1 if it fails.

**Usage Example:**

.. code-block:: tcl

   package require topotools 1.6
   # load molecules to be merged into VMD
   set midlist {}
   set mol [mol new part1.psf waitfor all]
   mol addfile part1.pdb
   lappend midlist $mol

   set mol [mol new part2.psf waitfor all]
   mol addfile part2.pdb $mol
   lappend midlist $mol

   # do the magic
   set mol [::TopoTools::mergemols $midlist]
   animate write psf merged.psf $mol
   animate write pdb merged.pdb $mol

selections2mol <list of atom selections>
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Similar to ``mergemols``, this command combines one or more atom selections—potentially from different molecules—into one new molecule. This is also non-destructive and returns the new molecule ID.

**Usage Example:**

.. code-block:: tcl

   package require topotools 1.6
   set sellist {}
   set sel [atomselect 0 protein]
   lappend sellist $sel

   set sel [atomselect 0 protein]
   $sel frame 200
   $sel moveby {50.0 50.0 0.0}
   lappend sellist $sel

   set sel [atomselect 1 "same residue as (within 3.0 of chain L)"]
   lappend sellist $sel

   # do the magic
   set mol [::TopoTools::selections2mol $sellist]
   animate write psf combinedsel.psf $mol
   animate write pdb combinedsel.pdb $mol

replicatemol <mol> <nx> <ny> <nz>
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Replicates the current unit cell based on the specified integer counts for the x, y, and z directions.

**Usage Example:**

.. code-block:: tcl

   package require topotools 1.5
   # load a molecule
   set mol [mol new pegc12e8-small.xml type hoomd waitfor all]

   # do the magic
   set newmol [::TopoTools::replicatemol $mol 2 2 1]
   animate write hoomd replicated.xml $newmol
