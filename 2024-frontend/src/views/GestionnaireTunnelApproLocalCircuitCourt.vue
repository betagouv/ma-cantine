<script setup>
import { computed } from 'vue'
import { storeToRefs } from 'pinia'
import { useStoreTeledeclaration } from '@/stores/teledeclaration'
import { useStoreCanteen } from '@/stores/canteen'
import urlService from '@/services/urls.js'
import documentation from '@/data/documentation.json'
import AppLinkRouter from '@/components/AppLinkRouter.vue'
import TunnelTeledeclarationField from '@/components/TunnelTeledeclarationField.vue'
import TunnelTeledeclarationGroupTitle from '@/components/TunnelTeledeclarationGroupTitle.vue'

const totalAchatsFields = [
  "valeurViandesVolailles",
  "valeurProduitsDeLaMer",
  "valeurCharcuterie",
  "valeurFruitsEtLegumes",
  "valeurProduitsLaitiers",
  "valeurBoulangerie",
  "valeurAutres",
  "valeurBoissons",
]
const circuitCourtFields = [
  "valeurViandesVolaillesCircuitCourt",
  "valeurProduitsDeLaMerCircuitCourt",
  "valeurCharcuterieCircuitCourt",
  "valeurFruitsEtLegumesCircuitCourt",
  "valeurProduitsLaitiersCircuitCourt",
  "valeurBoulangerieCircuitCourt",
  "valeurAutresCircuitCourt",
  "valeurBoissonsCircuitCourt",
]
const localFields = [
  "valeurViandesVolaillesLocal",
  "valeurProduitsDeLaMerLocal",
  "valeurCharcuterieLocal",
  "valeurFruitsEtLegumesLocal",
  "valeurProduitsLaitiersLocal",
  "valeurBoulangerieLocal",
  "valeurAutresLocal",
  "valeurBoissonsLocal",
]

/* Groupe */
const canteenStore = useStoreCanteen()
const { canteenInformations } = storeToRefs(canteenStore)
const isGroupe = computed(() => canteenInformations.value.isGroupe)
const canteenPage = computed(() => ({
  name: 'CanteenPage',
  params: { canteenUrlComponent: urlService.getCanteenUrl(canteenInformations.value) },
}))

/* Définition du local */
const storeTeledeclaration = useStoreTeledeclaration()
const { diagnostic, isComplete, hasLocalValue } = storeToRefs(storeTeledeclaration)
const isDefinitionLocalKm = computed(() => diagnostic.value.definitionLocal === "KM")
const updateDefinitionLocal = (value) => {
  if (value !== "KM") storeTeledeclaration.setValue("definitionLocalKm", null)
}
const updateLocalValue = () => {
  if (hasLocalValue.value) return
  storeTeledeclaration.setValue("definitionLocal", null)
  storeTeledeclaration.setValue("definitionLocalKm", null)
}
</script>
<template>
  <div class="fr-grid-row fr-grid-row--gutters fr-grid-row--top fr-mb-4w">
    <div class="fr-col-12">
      <h2>« Local » et circuit court</h2>
      <p class="fr-mb-0">
        Cette dernière étape du volet « Approvisionnements » de la télédéclaration est facultative.
        <template v-if="!isGroupe">
          Elle vous permet de valoriser vos efforts d’approvisionnements sur
          <AppLinkRouter :to="canteenPage" title="la page publique de votre cantine" :is-blank="true" />.
        </template>
        En fonction de votre méthode de suivi, vous pouvez renseigner l’origine : pour une ou plusieurs familles, pour chacune des familles, ou pour le total de vos achats.
      </p>
    </div>
  </div>
  <div class="fr-mb-9w">
    <TunnelTeledeclarationGroupTitle title="Achats en circuit court" :documentation="documentation.circuitCourt" />
    <div class="fr-grid-row fr-grid-row--gutters">
      <div class="fr-col-12">
        <TunnelTeledeclarationField name="valeurCircuitCourt" />
      </div>
      <div v-for="field in circuitCourtFields" :key="field" class="fr-col-12 fr-col-md-6">
        <TunnelTeledeclarationField :name="field" />
      </div>
    </div>
  </div>
  <div class="fr-mb-9w">
    <TunnelTeledeclarationGroupTitle title="Achats en produits « locaux »" :documentation="documentation.produitsLocaux" />
    <div class="fr-grid-row fr-grid-row--gutters">
      <div class="fr-col-12">
        <TunnelTeledeclarationField name="valeurLocal" @change="updateLocalValue" />
      </div>
      <div v-for="field in localFields" :key="field" class="fr-col-12 fr-col-md-6">
        <TunnelTeledeclarationField :name="field" @change="updateLocalValue" />
      </div>
      <div v-if="hasLocalValue" class="fr-col-12 fr-col-md-6">
        <TunnelTeledeclarationField name="definitionLocal" @change="updateDefinitionLocal" />
      </div>
      <div v-if="hasLocalValue && isDefinitionLocalKm" class="fr-col-12 fr-col-md-6">
        <TunnelTeledeclarationField name="definitionLocalKm" />
      </div>
    </div>
  </div>
  <div v-if="!isComplete" class="fr-mb-9w">
    <TunnelTeledeclarationGroupTitle title="Total des achats par famille de produits" />
    <DsfrHighlight class="fr-ml-0 fr-mb-2w">
      <p>
        Pour chaque famille de produits renseignée dans les achats « local » ou circuit court, vous devez déclarer le total des achats de cette famille. Les montants déjà inscrits sont issus de votre déclaration des données EGalim.
      </p>
      <p>
        <span class="fr-text--bold">Exemple :</span><br />
        Vous indiquez 35€ de Charcuteries en circuit court, vous devez donc préciser ici le total des achats de Charcuteries effectués dans l’année.
      </p>
    </DsfrHighlight>
    <div class="fr-grid-row fr-grid-row--gutters">
      <div v-for="field in totalAchatsFields" :key="field" class="fr-col-12 fr-col-md-6">
        <TunnelTeledeclarationField :name="field" />
      </div>
    </div>
  </div>
</template>
