import canteensActionsService from "@/services/canteensActions.js"

const getBadge = (name, campaignDates) => {
  let label = null
  let type = null
  let icon = false
  const isInCampaign = campaignDates.inCorrection || campaignDates.inTeledeclaration
  const toTeledeclare = canteensActionsService.isToTeledeclare(name)
  const hasTeledeclared = canteensActionsService.isTeledeclared(name)
  const waitingCentral = canteensActionsService.isWaiting(name)
  const needsFill = canteensActionsService.isToComplete(name)
  const notTeledeclared = canteensActionsService.isNotTeledeclared(name)

  switch (true) {
    case hasTeledeclared: // Always display if a diagnostic is teledeclared
      label = "Télédéclaré"
      type = "success"
      icon = true
      break
    case notTeledeclared: // If diagnostic is not teledeclared
      label = "Non télédéclaré"
      type = "neutral"
      break
    case isInCampaign && toTeledeclare: // If diagnostic needs to be teledeclared
      label = "À télédéclarer"
      type = "warning"
      break
    case isInCampaign && needsFill: // If diagnostic or canteen is missing data to teledeclare
      label = "À compléter"
      type = "warning"
      break
    case isInCampaign && waitingCentral: // If central did not teledeclare its diagnostic
      label = "En attente du groupe"
      type = "warning"
      break
  }
  return {
    label,
    type,
    icon,
  }
}

const getTeledeclareButton = (action) => {
  if (!canteensActionsService.isToTeledeclare(action)) return false

  return {
    label: "Télédéclarer",
    name: "GestionnaireTunnelApproRecapitulatif",
    type: "primary",
    icon: "fr-icon-send-plane-line",
  }
}

const getCompleteButton = (action) => {
  if (!canteensActionsService.isToComplete(action)) return false

  return {
    label: "À compléter",
    name: "GestionnaireCantineTeledeclarationEnCours",
    type: "tertiary",
    noIcon: true,
  }
}

export default { getBadge, getTeledeclareButton, getCompleteButton }
