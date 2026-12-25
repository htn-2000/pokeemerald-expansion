"""gm/0-3.npz (rendered pictures) -> gm/c.npy (15-bit colours) and gm/fd.npy (whole-screen fades)."""
import numpy as np
Z = [np.load(f'gm/{s}.npz') for s in range(4)]
f = np.concatenate([z['f'] for z in Z]).astype('u2') >> 3
np.save('gm/c.npy', f[..., 0] | f[..., 1] << 5 | f[..., 2] << 10)
np.save('gm/fd.npy', np.concatenate([z['fd'] for z in Z]))
