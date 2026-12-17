"""Corresponding specks on a printing block and its new, articulated wing."""

import numpy as np

from .atlas import image


def trace(name, cx, cy, w, h):
    a = image(name)
    y, x = np.nonzero((a[::4, ::4, 3] > 151) & (a[::4, ::4, 0] > 115))
    return np.stack(
        [
            cx + ((x * 4 + 0.5) / a.shape[1] - 0.5) * w,
            cy + ((y * 4 + 0.5) / a.shape[0] - 0.5) * h,
        ],
        axis=1,
    )


def scatter(target):
    rng = np.random.default_rng(19001)
    ash = np.vstack(
        (trace("fore", 224, -83, 462, 347), trace("hind", 155, 173, 330, 462))
    )
    new = trace("filigree", 236, 55, 520, 707)

    # Match local neighbourhoods, then allow a fraction to drift across the wing.
    def take(a):
        q = a[rng.choice(len(a), 4320, replace=False)]
        key = np.arctan2(q[:, 1], q[:, 0]) * 14
        return q[
            np.argsort(
                np.floor(key) * 900
                + np.hypot(q[:, 0], q[:, 1])
                + rng.random(len(q)) * 55
            )
        ]

    np.hstack((take(ash), take(new), rng.random((4320, 2)))).astype("<f4").tofile(
        target
    )


def tessellate(path):
    import json

    from PIL import Image

    a = np.array(Image.fromarray(image("robot")).resize((89, 113)))
    points = []
    for y, x in zip(*np.nonzero(a[:, :, 3] > 96)):
        r, g, b = a[y, x, :3].tolist()
        points.append([int(x) - 44, int(y) - 56, r * 65536 + g * 256 + b])
    path.write_text(json.dumps(points), encoding="ascii")
