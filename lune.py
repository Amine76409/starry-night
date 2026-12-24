"""La vraie lune de ce soir : calcul de sa phase avec la date."""

from datetime import datetime, timezone

MOIS_LUNAIRE = 29.530588853          # jours entre deux nouvelles lunes
NOUVELLE_LUNE = datetime(2000, 1, 6, 18, 14, tzinfo=timezone.utc)

NOMS = ["Nouvelle lune", "Premier croissant", "Premier quartier", "Lune gibbeuse croissante",
        "Pleine lune", "Lune gibbeuse décroissante", "Dernier quartier", "Dernier croissant"]


def phase(moment=None):
    """0 = nouvelle lune, 0.5 = pleine lune, puis ça recommence à 1."""
    moment = moment or datetime.now(timezone.utc)
    jours = (moment - NOUVELLE_LUNE).total_seconds() / 86400
    return jours / MOIS_LUNAIRE % 1


def nom(p):
    return NOMS[round(p * 8) % 8]
