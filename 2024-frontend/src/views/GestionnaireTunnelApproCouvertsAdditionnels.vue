<script setup>
import { computed, ref } from "vue"
import { storeToRefs } from "pinia"
import { useRoute } from "vue-router"
import { useStorePurchaseSummary } from "@/stores/purchaseSummary.js"
import { useStoreTeledeclaration } from "@/stores/teledeclaration.js"
import { useRootStore } from "@/stores/root.js"
import documentation from "@/data/documentation.json"
import AppHelpCard from "@/components/AppHelpCard.vue"
import AppLoader from "@/components/AppLoader.vue"
import TunnelTeledeclarationField from "@/components/TunnelTeledeclarationField.vue"
import TunnelTeledeclarationCalloutField from "@/components/TunnelTeledeclarationCalloutField.vue"
import DiagnosticPurchasesLinked from "@/components/DiagnosticPurchasesLinked.vue"
import DiagnosticModalPrefillComplete from "@/components/DiagnosticModalPrefillComplete.vue"

/* Stores */
const storeTeledeclaration = useStoreTeledeclaration()
const storePurchaseSummary = useStorePurchaseSummary()
const rootStore = useRootStore()
const route = useRoute()

/* Groupe */
const { diagnosticRecap } = storeToRefs(storeTeledeclaration)
const groupeMealCount = computed(() => diagnosticRecap.value?.groupeDiagnosticNombreRepasAn ?? null)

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
  <div class="fr-grid-row fr-grid-row--gutters fr-grid-row--top">
    <div class="fr-col-12 fr-col-md-7">
      <h2 class="fr-h5">Vos approvisionnements additionnels sont-ils liés à un ajout de couverts ?</h2>
      <p>
        Ce volet additionnel permet aux restaurants membres d’un groupe de télédéclarer des achats liés à des approvisionnements et/ou prestations non inclus dans la télédéclaration groupée (goûters, repas hors prestation groupée, pain, desserts, etc.).
      </p>
    </div>
    <div class="fr-col-12 fr-col-md-5">
      <AppHelpCard title="Informations utiles">
        <ul class="ma-cantine--unstyled-list fr-mb-0">
          <li class="fr-mb-1w">
            <a :href="documentation.calculerNombreCouverts" target="_blank">Aide au calcul de couvert</a>
          </li>
        </ul>
      </AppHelpCard>
    </div>
  </div>
  <div class="fr-grid-row fr-grid-row--gutters">
    <div class="fr-col-12 fr-col-md-7">
      <TunnelTeledeclarationCalloutField
        v-if="groupeMealCount !== null"
        text="Nombre de couverts"
        mention="Télédéclarés par votre groupe"
        :value="groupeMealCount"
        class="fr-mb-4w"
      />
      <TunnelTeledeclarationField name="nombreRepasAn" />
    </div>
  </div>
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
