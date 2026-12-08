<script setup>
import { ref, computed, onMounted } from "vue"
import { useRoute } from "vue-router"
import { useStoreTeledeclaration } from "@/stores/teledeclaration.js"
import tunnelTeledeclarationService from "@/services/tunnelTeledeclaration.js"
import documentation from "@/data/documentation.json"
import AppHelpCard from "@/components/AppHelpCard.vue"
import AppLinkRouter from "@/components/AppLinkRouter.vue"

/* Stores */
const storeTeledeclaration = useStoreTeledeclaration()
const route = useRoute()

/* Select */
const select = ref()
const diagnosticTypeFieldName = "diagnosticType"
const generatedFromPurchasesFieldName = "generatedFromPurchases"
const field = computed(() => tunnelTeledeclarationService.getField(diagnosticTypeFieldName))
const isRequired = computed(() => field.value.required)
const label = computed(() => field.value.shortName)
const errorMessage = computed(() => {
  const errors = tunnelTeledeclarationService.getFieldError(diagnosticTypeFieldName, storeTeledeclaration.getDisplayedErrors(route.meta))
  return errors ? errors.join('. ') : ''
})
const options = computed(() => field.value.options || [])

/* Prefill */
const prefillSelect = () => {
  select.value = storeTeledeclaration.diagnostic[diagnosticTypeFieldName]
}
onMounted(prefillSelect)

/* Change */
const selectRadio = () => {
  storeTeledeclaration.setValue(diagnosticTypeFieldName, select.value)
  storeTeledeclaration.setValue(generatedFromPurchasesFieldName, false)
}
</script>
<template>
  <div class="fr-grid-row fr-grid-row--gutters fr-grid-row--top fr-mb-4w">
    <div class="fr-col-12 fr-col-md-7">
      <p>Deux modes de saisie existent pour renseigner les données d’approvisionnements : le mode de saisie simplifiée et le mode de saisie détaillée.</p>
      <p>Si vous avez utilisé <AppLinkRouter :to="{ name: 'PurchasesHome' }" title="l'Outil de Suivi des Achats" />  (ou que vos fournisseurs utilisent l’API ma cantine), alors vous pouvez opter pour la saisie automatique.</p>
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
    :required="isRequired"
    :legend="label"
    :options="options"
    @change="selectRadio"
    :error-message="errorMessage"
  />
</template>
