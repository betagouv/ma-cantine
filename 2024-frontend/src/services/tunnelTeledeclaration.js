import configBackend from "../../../teledeclaration/2026/champs.json"
import tunnelFields from "@/data/tunnelTeledeclarationFields.json"
import tunnelStructure from "@/data/tunnelTeledeclarationStructure.json"
import { toCamelCase } from "@/utils.js"

/* Fields */
const getRequiredProps = (customisation, config) => {
  if (customisation.forceRequired) return { required: true }
  // Thematic volets: required is the same for every diagnostic type
  if (!config.diagnostic_type) return { required: config.is_required, isRequiredDependsOnCanteen: config.is_required_depends_on_canteen }
  // Approvisionnement: required can depend on the diagnostic type
  const { SIMPLE, COMPLETE } = config.diagnostic_type
  const isSameRequired = SIMPLE.is_required === COMPLETE.is_required
  if (isSameRequired) return { required: SIMPLE.is_required }
  return { requiredByType: { SIMPLE: SIMPLE.is_required, COMPLETE: COMPLETE.is_required } }
}

const generateField = (name, config) => {
  const apiKey = toCamelCase(name)
  const customisation = tunnelFields[apiKey] ?? {}
  return {
    apiKey,
    shortName: customisation.shortName ?? config.verbose_name,
    labelRecap: config.verbose_name,
    hint: customisation.hint ?? (config.index_metier || undefined),
    tooltip: customisation.tooltip,
    isRelatedField: customisation.isRelatedField,
    inline: customisation.inline,
    type: customisation.type ?? "number",
    options: customisation.options,
    autofill: name.startsWith("valeur_"),
    ...getRequiredProps(customisation, config),
  }
}

const generateBackendFields = () => {
  const fields = {}
  for (const voletFields of Object.values(configBackend)) {
    for (const [name, config] of Object.entries(voletFields)) {
      const field = generateField(name, config)
      fields[field.apiKey] = field
    }
  }
  return fields
}

const generateAdditionalsFields = () => {
  const additionalsFields = ["diagnosticType"]
  const fields = {}
  for (const apiKey of additionalsFields) fields[apiKey] = { apiKey, ...tunnelFields[apiKey] }
  return fields
}

const generateFields = () => {
  return { ...generateAdditionalsFields(), ...generateBackendFields() }
}

/* Data */
const groups = tunnelStructure.groups
const fields = generateFields()

/* Pages */
const pagesFieldsGroups = {
  GestionnaireTunnelApproInformations: ["informationsCantine", "informationsGroupe"],
  GestionnaireTunnelApproCouverts: ["couverts"],
  GestionnaireTunnelApproCouvertsGroupe: ["couvertsGroupe"],
  GestionnaireTunnelApproSaisie: ["saisie"],
  GestionnaireTunnelApproEgalim: ["egalimSimple", "egalimComplete"],
  GestionnaireTunnelApproOrigine: ["origine"],
  GestionnaireTunnelApproLocalCircuitCourt: ["localCircuitCourt"],
  GestionnaireTunnelGaspillage: ["gaspillage"],
  GestionnaireTunnelConvives: ["information"],
  GestionnaireTunnelVegetarien: ["diversification"],
  GestionnaireTunnelPlastique: ["plastique"],
}

/* Actions */
const getField = (fieldName) => {
  return fields[fieldName]
}

const getFieldError = (fieldName, errors) => {
  const hasError = errors.find(error => error.field === fieldName)
  return hasError ? hasError.message : null
}

const getFieldsListFromPage = (pageName, canteenIsGroupe, diagnosticIsSimple) => {
  let fieldsGroups = pagesFieldsGroups[pageName] || []
  if (canteenIsGroupe) fieldsGroups = fieldsGroups.filter((group) => group !== "informationsCantine")
  if (!canteenIsGroupe) fieldsGroups = fieldsGroups.filter((group) => group !== "informationsGroupe")
  if (diagnosticIsSimple) fieldsGroups = fieldsGroups.filter((group) => group !== "egalimComplete")
  if (!diagnosticIsSimple) fieldsGroups = fieldsGroups.filter((group) => group !== "egalimSimple")
  return groups[fieldsGroups[0]] || []
}

const getFieldsListFromGroup = (groupName) => {
  if (groupName !== "approvisionnement") return groups[groupName]

  return [
    ...groups.informationsCantine,
    ...groups.informationsGroupe,
    ...groups.couverts,
    ...groups.couvertsGroupe,
    ...groups.saisie,
    ...groups.egalimSimple,
    ...groups.egalimComplete,
    ...groups.origine,
    ...groups.localCircuitCourt
  ]
}

const getLocalValueFields = () => {
  return getFieldsListFromGroup("localCircuitCourt").filter((field) => field.startsWith("valeur") && field.endsWith("Local"))
}

const getFieldsWithAutofill = () => {
  return Object.keys(fields).filter((field) => fields[field].autofill)
}

const getGroupeCanteenMealCountError = (canteen, errors) => {
  if (canteen.nombreRepasAn != null) return null
  const messages = [].concat(getFieldError("satellitesNombreRepasAnList", errors) || [])
  return messages.find((message) => message.includes(`« ${canteen.name ?? canteen.id} »`)) || null
}

const getPageFromFieldsGroup = (groupName) => {
  return Object.keys(pagesFieldsGroups).find((pageName) => pagesFieldsGroups[pageName].includes(groupName))
}

export default {
  getField,
  getFieldError,
  getFieldsListFromPage,
  getFieldsListFromGroup,
  getLocalValueFields,
  getFieldsWithAutofill,
  getGroupeCanteenMealCountError,
  getPageFromFieldsGroup,
}
