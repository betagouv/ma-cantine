import cantines from "@/data/cantines.json"

const actions = cantines.actions

/* Groups of actions */
const toCompleteActions = [
  actions.addSatellites,
  actions.fillCanteenData,
  actions.prefillDiagnostic,
  actions.createDiagnostic,
  actions.fillDiagnostic,
  actions.fillSatelliteCanteenData,
]
const toTeledeclareActions = [actions.teledeclare]
const isTeledeclaredActions = [actions.nothingSatelliteTeledeclared, actions.satelliteTeledeclareGroupeTeledeclared, actions.nothing]
const isWaitingActions = [actions.nothingSatellite, actions.satelliteTeledeclareWaiting]
const satelliteToTeledeclareActions = [actions.satelliteTeledeclareWaiting, actions.satelliteTeledeclareGroupeTeledeclared]
const notTeledeclaredActions = [actions.didNotTeledeclare]

/* Check action type */
const isToComplete = (action) => toCompleteActions.includes(action)
const isToTeledeclare = (action) => toTeledeclareActions.includes(action)
const isTeledeclared = (action) => isTeledeclaredActions.includes(action)
const isWaiting = (action) => isWaitingActions.includes(action)
const isNotTeledeclared = (action) => notTeledeclaredActions.includes(action)
const isSatelliteToTeledeclare = (action) => satelliteToTeledeclareActions.includes(action)

export default {
  actions,
  isToComplete,
  isToTeledeclare,
  isTeledeclared,
  isWaiting,
  isNotTeledeclared,
  isSatelliteToTeledeclare,
}
