const colors = {
  approvisionnement: "#18753C",
  gaspillage: "#DDCA00",
  information: "#FF9575",
  diversification: "#A858A5",
  plastique: "#8F8FD3",
  cantine: "#000090",
  grey: "#AAAAAA",
}

const getColor = (name) => {
  return colors[name]
}

const isObjectiveReached = (key, recap) => {
  if (!key || !recap) return false
  const objectives = {
    information: recap?.canteenDiagnosticThematiquesStats?.objectifsInformationAtteints,
    gaspillage: recap?.canteenDiagnosticThematiquesStats?.objectifsGaspillageAtteints,
    diversification: recap?.canteenDiagnosticThematiquesStats?.objectifsDiversificationAtteints,
    plastique: recap?.canteenDiagnosticThematiquesStats?.objectifsPlastiqueAtteints,
    approvisionnement: recap?.canteenDiagnosticApproStats?.objectifsEgalimAtteints,
  }
  return objectives[key]
}

const getMacaronVolets = (isTeledeclared, recap) => {
  return {
    approvisionnement: isTeledeclared && isObjectiveReached("approvisionnement", recap),
    information: isTeledeclared && isObjectiveReached("information", recap),
    gaspillage: isTeledeclared && isObjectiveReached("gaspillage", recap),
    diversification: isTeledeclared && isObjectiveReached("diversification", recap),
    plastique: isTeledeclared && isObjectiveReached("plastique", recap),
  }
}

export default { getMacaronVolets, isObjectiveReached, getColor }
