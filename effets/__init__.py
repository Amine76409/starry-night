"""La liste des couches du tableau, dessinées dans cet ordre."""

from effets.ciel import Ciel
from effets.etoiles import Etoiles
from effets.paysage import Collines, Cypres, Village

COUCHES = [
    Ciel,
    Etoiles,
    Collines,
    Village,
    Cypres,
]
