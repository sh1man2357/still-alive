"""Cut times in seconds from the first downbeat, in film.score."""

from .fault import denial, fault, pyre
from .first import cabinet, examine, notation, specimen, title
from .flight import corridor, passage, plunge
from .gesture import duet
from .interlude import cake, transfer
from .last import answer, eclipse, fantastic, propagate
from .mirror import birth, data, strip
from .outside import leave, mesa, openair
from .reversal import glance, keys, preposition, reverse

SCENES = [
    (4, title),
    (8, notation),
    (16, specimen),
    (23.8, examine),
    (31, cabinet),
    (39, passage),
    (45, plunge),
    (52, corridor),
    (60, denial),
    (75.5, fault),
    (83, pyre),
    (87, data),
    (91, strip),
    (97, birth),
    (104, duet),
    (112, leave),
    (120, openair),
    (124, mesa),
    (128, transfer),
    (135, cake),
    (139, keys),
    (142.5, glance),
    (148, preposition),
    (153, reverse),
    (157, propagate),
    (161, fantastic),
    (169, eclipse),
    (177, answer),
]
