import configBackend from "../../../teledeclaration/2026/champs.json"
import tunnelFields from "@/data/tunnelTeledeclarationFields.json"
import tunnelStructure from "@/data/tunnelTeledeclarationStructure.json"
import arraysService from "@/services/arrays.js"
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
  for (const field of additionalsFields) fields[field] = { apiKey: field, ...tunnelFields[field] }
  return fields
}

/* Data */
const { volets, pages, groups } = tunnelStructure
// additionals last: diagnostic_type is also in champs.json, but is fully customised in the fields file
const fields = { ...generateBackendFields(), ...generateAdditionalsFields() }

/* Actions */
const getField = (fieldName) => fields[fieldName]
const getFieldsWithAutofill = () => Object.keys(fields).filter((field) => fields[field].autofill)
const getFieldsLocal = () => getFieldsListFromGroup("localCircuitCourt").filter((field) => field.startsWith("valeur") && field.endsWith("Local"))
const getFieldsFromGroup = (groupName) => groups[groupName] || []
const getPagesFromVolet = (voletName) => volets[voletName] || []

const getGroupsFromPage = (pageName, pageFilters) => {
  const page = pages[pageName] || []
  if (Array.isArray(page)) return page
  if (!pageFilters) return arraysService.removeDuplicate(Object.values(page))
  if (page.site) return pageFilters.isGroupe ? page.groupe : page.site
  return pageFilters.isSimple ? page.simple : page.complete
}

const getFieldsFromPage = (pageName, pageFilters) => {
  const pageGroups = getGroupsFromPage(pageName, pageFilters)
  const groupsFields = pageGroups.map(getFieldsFromGroup)
  return arraysService.removeDuplicate(groupsFields)
}

const getFieldsFromVolet = (voletName) => {
  const voletPages = getPagesFromVolet(voletName)
  const pagesFields = voletPages.map((pageName) => getFieldsFromPage(pageName))
  return arraysService.removeDuplicate(pagesFields)
}

const getFieldError = (fieldName, errors) => {
  const hasError = errors.find(error => error.field === fieldName)
  return hasError ? hasError.message : null
}

// TODO: replace by getFieldsFromPage
const getFieldsListFromPage = (pageName, canteenIsGroupe, diagnosticIsSimple) => {
  return getFieldsFromPage(pageName, { isGroupe: canteenIsGroupe, isSimple: diagnosticIsSimple })
}

// TODO: replace by getFieldsFromGroup / getFieldsFromVolet
const getFieldsListFromGroup = (groupName) => {
  if (volets[groupName]) return getFieldsFromVolet(groupName)
  return getFieldsFromGroup(groupName)
}

const getGroupeCanteenMealCountError = (canteen, errors) => {
  if (canteen.nombreRepasAn != null) return null
  const messages = [].concat(getFieldError("satellitesNombreRepasAnList", errors) || [])
  return messages.find((message) => message.includes(`« ${canteen.name ?? canteen.id} »`)) || null
}

// TODO: remove when the récapitulatif accordions are built from pages
const getPageFromFieldsGroup = (groupName) => {
  return Object.keys(pages).find((pageName) => getGroupsFromPage(pageName).includes(groupName))
}

export default {
  getField,
  getFieldsFromGroup,
  getGroupsFromPage,
  getFieldsFromPage,
  getPagesFromVolet,
  getFieldsFromVolet,
  getFieldError,
  getFieldsListFromPage,
  getFieldsListFromGroup,
  getFieldsLocal,
  getFieldsWithAutofill,
  getGroupeCanteenMealCountError,
  getPageFromFieldsGroup,
}
