"""Diagnostics (Paramètres → Appareils et services → Conso GRDF → ⋮ → Télécharger les diagnostics)."""

from __future__ import annotations

from typing import Any

from homeassistant.components.diagnostics import async_redact_data
from homeassistant.const import CONF_PASSWORD, CONF_USERNAME
from homeassistant.core import HomeAssistant

from .const import CONF_PCE, STAT_BASE
from .coordinator import ConsoGrdfConfigEntry

# Identifiants et numéro de compteur masqués : le fichier peut être joint à un ticket GitHub
A_MASQUER = {CONF_USERNAME, CONF_PASSWORD, CONF_PCE}


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant, entry: ConsoGrdfConfigEntry
) -> dict[str, Any]:
    """Options, tarifs et période des relevés connus, sans données personnelles."""
    coordinator = entry.runtime_data
    data = coordinator.data or {}
    jours = data.get("jours") or {}
    dernier = max(jours) if jours else None
    return {
        "entry": {
            "data": async_redact_data(dict(entry.data), A_MASQUER),
            "options": dict(entry.options),
        },
        "statistiques": STAT_BASE if coordinator.statistiques else None,
        "tarifs_utilises": coordinator.tarifs,
        "tarifs_appris_gazpar2haws": data.get("tarifs_appris"),
        "derniere_lecture": data["lu_le"].isoformat() if data.get("lu_le") else None,
        "derniere_mise_a_jour_reussie": coordinator.last_update_success,
        "releves": {
            "jours": len(jours),
            "premier": min(jours).isoformat() if jours else None,
            "dernier": dernier.isoformat() if dernier else None,
            "dernier_jour": jours.get(dernier) if dernier else None,
        },
    }
