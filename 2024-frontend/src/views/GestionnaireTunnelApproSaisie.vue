<script setup>
import { ref, computed, onMounted } from "vue"
import { storeToRefs } from "pinia"
import { useRoute } from "vue-router"
import { useStorePurchaseSummary } from "@/stores/purchaseSummary.js"
import { useStoreTeledeclaration } from "@/stores/teledeclaration.js"
import { useRootStore } from "@/stores/root.js"
import tunnelTeledeclarationService from "@/services/tunnelTeledeclaration.js"
import documentation from "@/data/documentation.json"
import AppHelpCard from "@/components/AppHelpCard.vue"
import AppLinkRouter from "@/components/AppLinkRouter.vue"
import AppLoader from "@/components/AppLoader.vue"
import DiagnosticPurchasesLinked from "@/components/DiagnosticPurchasesLinked.vue"
import DiagnosticModalPrefillComplete from "@/components/DiagnosticModalPrefillComplete.vue"

/* Stores */
const storeTeledeclaration = useStoreTeledeclaration()
const storePurchaseSummary = useStorePurchaseSummary()
const rootStore = useRootStore()
const route = useRoute()

/* Select */
const select = ref()
const diagnosticTypeFieldName = "diagnosticType"
const field = computed(() => tunnelTeledeclarationService.getField(diagnosticTypeFieldName))
const label = computed(() => field.value.shortName)
const errorMessage = computed(() => {
  const errors = tunnelTeledeclarationService.getFieldError(diagnosticTypeFieldName, storeTeledeclaration.getDisplayedErrors(route.meta))
  return errors ? errors.join('. ') : ''
})

/* Prefill */
const prefillSelect = () => {
  select.value = storeTeledeclaration.diagnostic[diagnosticTypeFieldName]
}
onMounted(prefillSelect)

/* Change */
const selectRadio = () => {
  storeTeledeclaration.setValue(diagnosticTypeFieldName, select.value)
}

/* OSA */
const { hasPurchaseTotal } = storeToRefs(storePurchaseSummary)
const prefillModalOpened = ref(false)
const autofillLoading = ref(false)
const autofill = async () => {
  autofillLoading.value = true
  storeTeledeclaration.autofillDiagnostic()
  storeTeledeclaration.markPageAsVisited(route.meta)
  const response = await storeTeledeclaration.saveDiagnostic(route.meta.volet)
  if (response.status === "error") {
    autofillLoading.value = false
    rootStore.notifyServerError(response)
    return
  }
  await storeTeledeclaration.checkDiagnosticSteps()
  autofillLoading.value = false
  prefillModalOpened.value = true
}
</script>
<template>
  <div class="fr-grid-row fr-grid-row--gutters fr-grid-row--top fr-mb-4w">
    <div class="fr-col-12 fr-col-md-7">
      <p>Deux modes de saisie existent pour renseigner les données d’approvisionnements : le mode de saisie simplifiée et le mode de saisie détaillée.</p>
      <p>Si vous avez utilisé <AppLinkRouter :to="{ name: 'PurchasesHome' }" title="l'Outil de Suivi des Achats" />  (ou que vos fournisseurs utilisent l’API ma cantine), alors vous pouvez remplir automatiquement votre télédéclaration à partir de vos achats.</p>
    </div>
    <div class="fr-col-12 fr-col-md-5">
      <AppHelpCard title="Télédéclaration simplifiée ou détaillée : laquelle choisir ?">
        <a target="_blank" :href="documentation.teledeclarationType">Consultez la documentation</a>
      </AppHelpCard>
    </div>
  </div>
  <DsfrRadioButtonSet
    v-model="select"
    :small="true"
    :legend="label"
    :options="field.options"
    @change="selectRadio"
    :error-message="errorMessage"
  />
  <DiagnosticPurchasesLinked class="fr-mt-4w fr-mb-6w">
    <template v-if="hasPurchaseTotal">
      <p>
        Si vous le souhaitez, vous pouvez opter pour la saisie automatique de tous les formulaires suivants (Achats EGalim, Origine France et UE, “Local” et circuit court) et visualiser directement votre récapitulatif.
      </p>
      <div class="ma-cantine--flex-start ma-cantine--flex-gap-1">
        <DsfrButton
          primary
          label="Remplir automatiquement"
          icon="fr-icon-arrow-right-line"
          :icon-right="true"
          :disabled="autofillLoading"
          @click="autofill"
        />
        <AppLoader v-if="autofillLoading" />
      </div>
    </template>
  </DiagnosticPurchasesLinked>
  <DiagnosticModalPrefillComplete :opened="prefillModalOpened" @close="prefillModalOpened = false" />
</template>
