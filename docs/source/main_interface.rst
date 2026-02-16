Main command interface
======================

This is the *middleware* part of the package that provides abstract operations on top of the low-level API, modeled after internal VMD commands to provide a consistent interface. Commands begin with the ``topo`` keyword followed by a subcommand.

.. code-block:: tcl

   topo <command> [args...] <flags>

Common flags
------------

These flags apply to all ``topo`` commands and select the molecule and atoms to operate on. The ``-sel`` flag accepts both predefined selection functions and selection texts. For operations involving bonds, angles, dihedrals, and impropers, the selection applies to topological data where all atoms are included in the selection.

.. code-block:: text

   -molid <num>|top           molecule id (default: 'top')
   -sel <selection>           atom selection function or text (default: 'all')

Flags for bond operations:

.. code-block:: text

   -bondtype  <typename>   bond type name (default: unknown)
   -bondorder <bondorder>  bond order parameter (default: 1)

numatoms
--------
Returns the number of atoms.

numatomtypes
------------
Returns the number of atom types based on the ``type`` property.

atomtypenames
-------------
Returns a list of unique atom type names.

guessatom <property> <from>
---------------------------
Resets per atom data using heuristics, useful for file formats lacking certain properties. Supported combinations include guessing ``element`` from ``mass`` or ``name``/``type``, ``mass`` from ``element``, ``name`` from ``element``/``type``, ``radius`` from ``element``, ``type`` from ``element``/``name``, and a ``lammps`` shortcut for guessing ``element`` from ``mass``, then ``name`` and ``radius`` from ``element``.

numbonds
--------
Returns the number of bonds.

numbondtypes
------------
Returns the number of unique bond types.

bondtypenames
-------------
Returns a list of all unique bond types.

clearbonds
----------
Deletes all bonds.

retypebonds
-----------
Assigns new bond types based on concatenated atom type strings.

addbond <id1> <id2> [-bondtype <type>] [-bondorder <order>]
-----------------------------------------------------------
Defines a bond between two specified atoms, with optional type and order flags.

delbond <id1> <id2>
-------------------
Deletes a bond between two specified atoms.

getbondlist [type|order|both|none]
----------------------------------
Returns a list of unique bonds, including atom indices and optionally bond type name and/or order.

setbondlist [type|order|both|none] <list>
-----------------------------------------
Defines bonds from a list in the format returned by ``topo getbondlist``.

num(angle|dihedral|improper|crossterm)s
---------------------------------------
Returns the count of angles, dihedrals, impropers, or crossterms.

num(angle|dihedral|improper)types
---------------------------------
Returns the count of unique angle, dihedral, or improper types.

(angle|dihedral|improper)typenames
----------------------------------
Returns a list of all unique angle, dihedral, or improper types.

clear(angle|dihedral|improper|crossterm)s
-----------------------------------------
Deletes all specified topology items.
