:short-description: GObject API reference styled like GStreamer's hotdoc pages

GObject API
===========

The theme styles the `sphinx-gobject-domain <https://github.com/tintou/sphinx-gobject-domain>`_
output like hotdoc's API pages.

.. gobject:namespace:: Demo

.. gobject:class:: Allocator
   :parent: Gst.Object
   :c-name: DemoAllocator
   :since: 1.0

   Memory is usually created by allocators with a :gobject:meth:`Allocator.alloc`
   method call.

   .. gobject:constructor:: DemoAllocator *new(const char *name)
      :annotations: (constructor)

      Create a new allocator.

      :param name: (nullable): the name of the allocator
      :returns: (transfer full): a new :gobject:class:`Allocator`

   .. gobject:method:: DemoMemory *alloc(DemoAllocator *allocator, gsize size, DemoAllocationParams *params)
      :since: 1.2

      Use the allocator to allocate a new memory block with memory that is at least
      ``size`` big.

      :param allocator: a :gobject:class:`Allocator`
      :param size: size of the visible memory area
      :param params: (nullable): optional parameters
      :returns: (nullable) (transfer full): a new memory block, or ``NULL``

   .. gobject:method:: void free(DemoAllocator *allocator, DemoMemory *memory)
      :deprecated: 1.4

      Free memory that was originally allocated with this allocator.

   .. gobject:signal:: void changed(gpointer user_data)
      :flags: run-last

      Emitted when the allocator changes.

   .. gobject:property:: name
      :type: str
      :flags: readable, writable
      :default: NULL

      The name of the allocator.

.. gobject:enum:: MemoryFlags

   Flags describing a memory block.

   .. gobject:member:: READONLY = 2

      The memory is read-only.
