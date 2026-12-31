``saltext-saltcheck``: unit tests for Salt states
=================================================

SaltCheck runs tests written in ``.tst`` files against the states of a minion and reports
the results, optionally as JUnit XML. It was part of the SaltStack NG core until it was
migrated into this Salt extension.

The extension provides:

* the ``saltcheck`` :doc:`execution module <ref/modules/saltext.saltcheck.modules.saltcheck>`,
  which runs the tests on minions;
* the ``saltcheck`` :doc:`wrapper module <ref/wrapper/saltext.saltcheck.wrapper.saltcheck>`
  for Salt SSH, which copies the states and tests to the target before running them.

Writing tests, the supported assertions and examples are described in the
:doc:`execution module reference <ref/modules/saltext.saltcheck.modules.saltcheck>`.

.. toctree::
  :maxdepth: 2
  :caption: Guides
  :hidden:

  topics/installation

.. toctree::
  :maxdepth: 2
  :caption: Provided Modules
  :hidden:

  ref/modules/index
  ref/wrapper/index

.. toctree::
  :maxdepth: 2
  :caption: Reference
  :hidden:

  changelog


Indices and tables
==================

* :ref:`genindex`
* :ref:`modindex`
* :ref:`search`
