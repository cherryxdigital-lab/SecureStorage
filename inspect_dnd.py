import tkinterdnd2, inspect
print('version:', getattr(tkinterdnd2, '__version__', 'unknown'))
print('attrs', [a for a in dir(tkinterdnd2) if 'drag' in a.lower() or 'dnd' in a.lower()])

cls = tkinterdnd2.TkinterDnD
print('TkinterDnD class methods:')
print([m for m in dir(cls) if not m.startswith('__')])
print('\ncls source:')
print(inspect.getsource(cls))
