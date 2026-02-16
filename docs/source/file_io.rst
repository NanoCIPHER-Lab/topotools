File I/O Commands
=================

TopoTools provides a number of file I/O commands that use Tcl scripting rather than standard molfile plugins. While this may result in slower performance for very large files, it provides the flexibility to pass flags to the reader or writer that are not available in the standard VMD API. All commands use the ``topo`` prefix and support flags for specifying molecule IDs and atom selections.

readlammpsdata <file name> [<atom style>]
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Reads atom coordinates, properties, and topology info from a `LAMMPS <https://docs.lammps.org/read_data.html>`_ data file. This is useful for validating data files, manipulating systems within VMD, or generating a ``.psf`` file for visualizing trajectories.

By default, TopoTools tries to infer the **atom style** from comments in the file; if none are found, it defaults to ``full``. This subcommand creates a new molecule and returns its ID.

writelammpsdata <file name> [typelabels] [<atom style>]
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Writes VMD topology data to a `LAMMPS <https://docs.lammps.org/read_data.html>`_ data file.

* Use the ``typelabels`` flag for LAMMPS versions 15Sep2022 or later to support alphanumeric types.
* The default **atom style** is ``full``.
* For practical examples, see the `TopoTools tutorials <https://sites.google.com/site/akohlmey/software/topotools/tutorial-introduction>`_.

readvarxyz <file name>
^^^^^^^^^^^^^^^^^^^^^^
Reads an XYZ-format trajectory (xmol style) with a **varying number of atoms** per frame. Because VMD does not natively support this, the script adds dummy particles. Whether an atom is "present" is flagged in the ``user`` field (``1.0`` for present, ``-1.0`` for absent). Atoms are sorted by type for efficiency, so original bonding and order are not preserved.

writevarxyz <file name> [selmod <sel>] [first|last|step <frame>]
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
The counterpart to ``readvarxyz``. The optional selection string (defaulting to ``"user > 0"``) defines which atoms are written for each frame.

writegmxtop <file name> [<list of CHARMM parameter files>]
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Writes a `GROMACS <https://www.gromacs.org>`_ style topology (``.top``).

* **For Simulations**: If CHARMM parameter files are provided, the topology is suitable for running MD via ``gmx grompp``. This process is described in `doi:10.1021/acs.jcim.6b00103 <https://dx.doi.org/10.1021/acs.jcim.6b00103>`_.
* **For Analysis**: If parameters are omitted, dummy values are used. The resulting file is **only** suitable for trajectory analysis, **not** for starting new simulations.

**Usage Example:**

.. code-block:: tcl

   package require topotools 1.6
   # Load the structure into VMD
   mol new structure.psf
   mol addfile structure.pdb

   # Generate structure.top with parameters for simulation
   topo writegmxtop structure.top [list param1.prm param2.prm]

   # Use GROMACS to create the tpr file
   # gmx grompp -f setup.mdp -c structure.pdb -p structure.top -o simulation.tpr
