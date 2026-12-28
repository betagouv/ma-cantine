import { defineStore } from "pinia"
import { computed, ref } from "vue"
import { useRootStore } from "@/stores/root.js"
import { useStorePurchaseSummary } from "@/stores/purchaseSummary.js"
import diagnosticService from "@/services/diagnostics.js"
import canteenService from "@/services/canteens.js"
import tunnelTeledeclaration from "@/services/tunnelTeledeclaration.js"
import canteensActionsService from "@/services/canteensActions.js"

const useStoreTeledeclaration = defineStore("teledeclaration", () => {
  const diagnostic = ref(null)
  const canteenSavedId = ref(null)
  const canteenAction = ref(null)
  const year = Number(window.TELEDECLARATION_YEAR)
  const diagnosticErrors = ref([])
  const diagnoticCheck = ref({})
  const diagnosticRecap = ref(null)
  const groupeCanteensMealCount = ref([])
  const hasDiagnostic = computed(() => diagnostic.value !== null)
  const hasErrors = computed(() => diagnosticErrors.value.length > 0)
  const isSimple = computed(() => diagnostic.value?.diagnosticType === "SIMPLE")
  const isComplete = computed(() => diagnostic.value?.diagnosticType === "COMPLETE")
  const hasLocalValue = computed(() => tunnelTeledeclaration.getFieldsLocal().some((field) => Number(diagnostic.value?.[field]) > 0))
  const isSaved = ref(true)
  const forceRenderRefresh = ref(0)
  const isTeledeclared = computed(() => diagnostic.value?.isTeledeclared)
  const canBeTeledeclared = computed(() => canteensActionsService.isToTeledeclare(canteenAction.value) || canteensActionsService.isSatelliteToTeledeclare(canteenAction.value))
  const hasSatellitesErrors = computed(() => canteenAction.value === canteensActionsService.actions.fillSatelliteCanteenData)
  const visitedPagesSeparator = ","
  const tunnelApproVisitedPages = computed(() => diagnostic.value?.tunnelAppro?.split(visitedPagesSeparator) || [])
  const voletTunnelProgressionFields = {
    approvisionnement: "tunnelAppro",
    gaspillage: "tunnelWaste",
    diversification: "tunnelDiversification",
    plastique: "tunnelPlastic",
    information: "tunnelInfo",
  }

  /* Init store with diagnostic of the current campaign */
  async function initStore(canteenId) {
    if (canteenSavedId.value === Number(canteenId)) return
    const diagnosticsResponse = await diagnosticService.fetchDiagnostics(canteenId, "v2")
    if (diagnosticsResponse?.status === "error") useRootStore().notifyServerError(diagnosticsResponse)
    const diagnosticYear = diagnosticsResponse?.results?.find((result) => result.year === year) || null
    if (!diagnosticYear) {
      deleteStore()
      await setDiagnosticRecap(canteenId)
    } else {
      setDiagnostic(diagnosticYear)
      setCanteenId(canteenId)
      await setCanteenAction()
      await checkDiagnosticSteps()
      await setDiagnosticRecap()
      await setGroupeCanteensMealCount()
    }
  }

  /* Check diagnostic and canteen for the "volets" */
  async function checkDiagnosticSteps() {
    if (!diagnostic.value) return
    const canteenId = diagnostic.value.canteenId
    const diagnosticCheck = await diagnosticService.checkDiagnostic(canteenId, diagnostic.value.id)
    const canteenCheck = await canteenService.checkCanteen(canteenId)
    const check = {
      ...diagnosticCheck,
      errors: {...canteenCheck.errors, ...diagnosticCheck.errors}
    }
    addErrorsFromCheck(check.errors)
    diagnoticCheck.value = check
    return check
  }

  /* Fetch the recap of the diagnostic for the year */
  async function setDiagnosticRecap(canteenId = diagnostic.value?.canteenId) {
    if (!canteenId) {
      diagnosticRecap.value = null
      return
    }
    const response = await diagnosticService.fetchDiagnosticYearRecap(canteenId, year)
    diagnosticRecap.value = response.status === "error" ? null : response
  }

  /* Refresh the diagnostic */
  async function refreshDiagnostic() {
    if (!diagnostic.value) return
    const response = await diagnosticService.fetchDiagnostic(diagnostic.value.canteenId, diagnostic.value.id, "v2")
    if (response.status !== "error") setDiagnostic(response)
  }

  /* Fetch the meal count of each canteen of the groupe */
  async function setGroupeCanteensMealCount() {
    groupeCanteensMealCount.value = []
    const hasCanteenMealCount = diagnostic.value?.satellitesNombreRepasAnList?.length > 0
    if (hasCanteenMealCount) {
      const response = await diagnosticService.fetchGroupeCanteensMealCountDetailled(diagnostic.value.canteenId, diagnostic.value.id)
      if (response.status !== "error") groupeCanteensMealCount.value = response
    }
  }

  /* Update the meal count of one canteen of the groupe */
  async function updateGroupCanteenMealCount(id, nombreRepasAn) {
    if (!diagnostic.value) return
    const payload = { id, nombreRepasAn }
    const response = await diagnosticService.updateGroupeCanteenMealCount(diagnostic.value.canteenId, diagnostic.value.id, payload)
    if (response.status === "error") useRootStore().notifyServerError(response)
    else {
      groupeCanteensMealCount.value = response
      await refreshDiagnostic()
    }
    return response
  }

  /* Teledeclare diagnostic */
  async function teledeclare() {
    if (!diagnostic.value) return
    const response = await diagnosticService.teledeclareDiagnostic(diagnostic.value.canteenId, diagnostic.value.id)
    if (response?.status === "error") return response
    setDiagnostic({ ...diagnostic.value, isTeledeclared: true })
    await setCanteenAction()
    await setDiagnosticRecap()
    return response
  }

  /* Cancel teledeclaration of the diagnostic */
  async function cancelTeledeclaration() {
    if (!diagnostic.value) return
    const response = await diagnosticService.cancelTeledeclaration(diagnostic.value.canteenId, diagnostic.value.id)
    if (response?.status === "error") return response
    setDiagnostic({ ...diagnostic.value, isTeledeclared: false })
    await setCanteenAction()
    await setDiagnosticRecap()
    return response
  }

  /* Save diagnostic */
  async function saveDiagnostic(volet) {
    if (!diagnostic.value) return
    const canteenId = diagnostic.value.canteenId
    const response = await saveVolet(canteenId, volet)
    if (response.status === "error") replaceErrors(response.list)
    else await refreshDiagnostic()
    await setCanteenAction()
    return response
  }

  /* Save the fields of a volet */
  async function saveVolet(canteenId, volet) {
    const isApprovisionnement = volet === "approvisionnement"
    const extraFields = isApprovisionnement ? ["generatedFromPurchases"] : []
    const fields = [...tunnelTeledeclaration.getFieldsFromVolet(volet), voletTunnelProgressionFields[volet], ...extraFields]
    const voletValues = Object.fromEntries(fields.map((field) => [field, diagnostic.value[field]]))
    return await diagnosticService.updateVolet(canteenId, diagnostic.value.id, volet, voletValues)
  }

  /* Save the total value and get the meal cost computed by the backend */
  async function saveMealCost() {
    if (!diagnostic.value) return
    const canteenId = diagnostic.value.canteenId
    const response = await diagnosticService.updateDiagnostic(canteenId, diagnostic.value.id, { valeurTotale: diagnostic.value.valeurTotale })
    if (response.status === "error") replaceErrors(response.list)
    else setValue("coutRepas", response.coutRepas)
    return response
  }

  /* Fill the diagnostic with the purchases values */
  function autofillDiagnostic() {
    const autofillSteps = ["egalim", "origine", "localCircuitCourt"]
    const purchaseSummary = useStorePurchaseSummary().purchaseSummary
    const fields = tunnelTeledeclaration.getFieldsWithAutofill()
    for (const field of fields) setValue(field, purchaseSummary[field])
    setValue("generatedFromPurchases", true)
    autofillSteps.forEach((slug) => markPageAsVisited({ slug, volet: "approvisionnement" }))
  }

  /* Save the visit of the page : the page slug in the list of the visited pages for the appro, "complet" for the other volets */
  function markPageAsVisited({ slug, volet }) {
    if (!diagnostic.value || !volet) return
    if (volet !== "approvisionnement") diagnostic.value[voletTunnelProgressionFields[volet]] = "complet"
    else if (slug && !tunnelApproVisitedPages.value.includes(slug)) {
      diagnostic.value.tunnelAppro = [...tunnelApproVisitedPages.value, slug].join(visitedPagesSeparator)
    }
  }

  /* Check if the page has been visited : the page slug in the list of the visited pages for the appro, "complet" for the other volets */
  function isPageVisited({ slug, volet }) {
    if (volet === "approvisionnement") return tunnelApproVisitedPages.value.includes(slug)
    return diagnostic.value?.[voletTunnelProgressionFields[volet]] === "complet"
  }

  /* Check if the volet has no errors according to the last check */
  function isVoletClean(volet) {
    const isCleanVolets = {
      information: diagnoticCheck.value.isCleanInformation,
      gaspillage: diagnoticCheck.value.isCleanGaspillage,
      diversification: diagnoticCheck.value.isCleanDiversification,
      plastique: diagnoticCheck.value.isCleanPlastique,
      approvisionnement: diagnoticCheck.value.isCleanApprovisionnement
    }
    return isCleanVolets[volet]
  }

  /* Check if the volet has been filled from the last check */
  function isVoletFilled(volet) {
    const isFilledVolets = {
      information: diagnoticCheck.value.isFilledInformation,
      gaspillage: diagnoticCheck.value.isFilledGaspillage,
      diversification: diagnoticCheck.value.isFilledDiversification,
      plastique: diagnoticCheck.value.isFilledPlastique,
      approvisionnement: diagnoticCheck.value.isFilledApprovisionnement
    }
    return isFilledVolets[volet]
  }

  /* Only display errors if the step or the volet has been visited before */
  function getDisplayedErrors({ slug, volet }) {
    if (isPageVisited({ slug, volet })) return diagnosticErrors.value
    return []
  }

  /* Set canteen id */
  function setCanteenId(canteenId) {
    canteenSavedId.value = Number(canteenId)
  }

  /* TO IMPROVE : Set the action to do by the canteen for the current campaign */
  async function setCanteenAction() {
    if (!canteenSavedId.value || !year) return
    const canteens = await canteenService.fetchCanteensActions(year)
    const canteen = canteens.find((canteen) => canteen.id === canteenSavedId.value)
    canteenAction.value = canteen?.action || null
  }

  /* Set all diagnostic */
  function setDiagnostic(newDiagnostic) {
    diagnostic.value = newDiagnostic
    isSaved.value = true
  }

  /* Set value for diagnostic */
  function setValue(field, value) {
    diagnostic.value[field] = value
    isSaved.value = false
    clearError(field)
  }

  /* Mark a page as not visited : remove the page slug from the visited pages for the appro, empty the progression for the other volets */
  function resetPageProgression({ slug, volet }) {
    if (volet !== "approvisionnement") diagnostic.value[voletTunnelProgressionFields[volet]] = null
    else diagnostic.value.tunnelAppro = tunnelApproVisitedPages.value.filter((page) => page !== slug).join(visitedPagesSeparator)
  }

  /* Empty the fields of a page */
  function resetPageFields(pageName) {
    const fields = tunnelTeledeclaration.getFieldsFromPage(pageName, { isSimple: isSimple.value })
    fields.forEach((field) => setValue(field, null))
    forceRenderRefresh.value++
  }

  /* Empty store */
  function deleteStore() {
    refreshStore()
    diagnostic.value = null
    canteenAction.value = null
    isSaved.value = true
    diagnoticCheck.value = {}
    diagnosticRecap.value = null
    groupeCanteensMealCount.value = []
    diagnosticErrors.value = []
  }

  /* Force refresh store on next init */
  function refreshStore() {
    canteenSavedId.value = null
  }

  /* Format errors object into a list of { field, message } */
  function formatErrorToList(errors) {
    const errorsKeys = Object.keys(errors)
    const errorsValues = Object.values(errors)
    const errorList = []
    for (let i = 0; i < errorsKeys.length; i++) {
      errorList.push({ field: errorsKeys[i], message: errorsValues[i] })
    }
    return errorList
  }

  /* Format and add diagnostic errors */
  function addErrorsFromCheck(errors) {
    const errorList = formatErrorToList(errors)
    clearErrors()
    setErrors(errorList)
  }

  /* Replace errors list */
  function setErrors(newErrors) {
    diagnosticErrors.value = newErrors
  }

  /* Replace in errors list */
  function replaceErrors(newErrors) {
    const updatedErrors = diagnosticErrors.value
    for (let i = 0; i < newErrors.length; i++) {
      const newError = newErrors[i]
      clearError(newError.field)
      const oldErrorIndex = updatedErrors.findIndex((error) => error.field === newError.field)
      if (oldErrorIndex !== -1) updatedErrors.splice(oldErrorIndex, 1)
      updatedErrors.push(newError)
    }
    setErrors(updatedErrors)
  }

  /* Clear diagnostic errors for the current campaign */
  const clearErrors = () => {
    diagnosticErrors.value = []
    diagnoticCheck.value = {}
  }

  /* Clear one error */
  const clearError = (field) => {
    diagnosticErrors.value = diagnosticErrors.value.filter((error) => error.field !== field)
  }

  /* Remove the error message of one canteen of the groupe */
  function clearErrorNombreRepasAnList(errorCell) {
    const errorField = "satellitesNombreRepasAnList"
    const allMessageErrors = tunnelTeledeclaration.getFieldError(errorField, diagnosticErrors.value) || []
    const removedMessageErrors = allMessageErrors.filter((message) => message !== errorCell)
    replaceErrors([{ field: errorField, message: removedMessageErrors }])
  }

  /* Keep only the errors related to the fields displayed on the given page */
  function getErrorsPage(pageName, canteenIsGroupe) {
    const fieldsList = tunnelTeledeclaration.getFieldsFromPage(pageName, { isGroupe: canteenIsGroupe, isSimple: isSimple.value })
    return diagnosticErrors.value.filter((error) => fieldsList.includes(error.field))
  }

  /* Has errors on field */
  function isFieldError(field) {
    return diagnosticErrors.value.some((error) => error.field === field)
  }

  /* Get error message for field */
  function getErrorMessage(field) {
    return diagnosticErrors.value.find((error) => error.field === field)?.message.join(". ")
  }

  /* Check if a volet has errors */
  function hasVoletErrors(volet) {
    const fields = tunnelTeledeclaration.getFieldsFromVolet(volet)
    return diagnosticErrors.value.some(error => fields.includes(error.field))
  }

  /* Get year of the current campaign */
  function getYear() {
    return year
  }

  return {
    diagnostic,
    canteenAction,
    hasSatellitesErrors,
    diagnosticErrors,
    diagnoticCheck,
    diagnosticRecap,
    groupeCanteensMealCount,
    hasDiagnostic,
    hasErrors,
    isSimple,
    isComplete,
    hasLocalValue,
    isSaved,
    forceRenderRefresh,
    isTeledeclared,
    canBeTeledeclared,
    initStore,
    checkDiagnosticSteps,
    teledeclare,
    cancelTeledeclaration,
    deleteStore,
    refreshStore,
    getYear,
    setDiagnostic,
    setValue,
    resetPageProgression,
    resetPageFields,
    saveDiagnostic,
    saveMealCost,
    updateGroupCanteenMealCount,
    autofillDiagnostic,
    markPageAsVisited,
    isPageVisited,
    isVoletClean,
    isVoletFilled,
    getDisplayedErrors,
    addErrorsFromCheck,
    clearErrors,
    clearError,
    clearErrorNombreRepasAnList,
    getErrorsPage,
    isFieldError,
    getErrorMessage,
    hasVoletErrors,
  }
})

export { useStoreTeledeclaration }
