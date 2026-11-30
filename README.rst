sprite-finder - Find sequential sprite numbers in a sprite sheet project name
#############################################################################

This is my internal tool.  To simplify things, I started to just assign
sequential numbers to all sprites on a sheet.  Counting x/y coordinates is
tedious and error prone.

This tool shows all sprites on screen, highlights the current sprite on hover,
left mouse selects sprites, right mouse deselects them.

When exiting with ESC or RETURN, the list numbers of selected sprites is
printed as single quoted strings.

Synopsis
--------

.. code:: bash

   usage: sprite-finder [-h] [-c CELL_SIZE] [-s SPACING] fname

      Find sequential sprite numbers on a sprite sheet

      positional arguments:
        fname                 Filename of the sprite sheet

      options:
        -h, --help            show this help message and exit
        -c, --cell-size CELL_SIZE
                              The size of an individual sprte cell
        -s, --spacing SPACING
                              Optional spacing between sprites on the grid

Installation
------------

This is not on pypi, if anybody besides me would use that, it would need to be
installed manually or via pipx directly from my github.

.. code:: bash

   pipx install git+https://github.com/dickerdackel/sprite-finder


Support / Contributing
----------------------

Issues can be opened on `github issues`_

.. _github issues: https://github.com/dickerdackel/sprite-finder/issues

Also, please read AI-policy.rst

License
-------

This software is provided under the MIT license.

See LICENSE file for details.
