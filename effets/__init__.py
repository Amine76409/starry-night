"""La liste des couches du tableau, dessinées dans cet ordre."""

from effets.ciel import Ciel
from effets.aurore import Aurore
from effets.constellation import Constellation
from effets.etoiles import Etoiles
from effets.paysage import Collines, Cypres, Village
from effets.filantes import Filantes
from effets.fumee import Fumee
from effets.lucioles import Lucioles
from effets.riviere import Riviere
from effets.meteo import Meteo

COUCHES = [
    Ciel,
    Etoiles,
    Aurore,
    Constellation,
    Filantes,
    Collines,
    Riviere,
    Village,
    Fumee,
    Cypres,
    Lucioles,
    Meteo,
]
