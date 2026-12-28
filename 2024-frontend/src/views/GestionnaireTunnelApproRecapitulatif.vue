<script setup>
import { computed, ref } from 'vue'
import { storeToRefs } from 'pinia'
import { useStoreTeledeclaration } from '@/stores/teledeclaration'
import { useStoreCanteen } from '@/stores/canteen'
import { formatNumber } from '@/utils'
import AppHelpCard from '@/components/AppHelpCard.vue'
import AppLinkRouter from '@/components/AppLinkRouter.vue'
import TunnelTeledeclarationAccordionsGroup from '@/components/TunnelTeledeclarationAccordionsGroup.vue'
import TunnelTeledeclarationModal from '@/components/TunnelTeledeclarationModal.vue'
import TunnelTeledeclarationMealCostField from '@/components/TunnelTeledeclarationMealCostField.vue'

/* Stores */
const teledeclarationStore = useStoreTeledeclaration()
const { diagnostic, canBeTeledeclared, hasSatellitesErrors } = storeToRefs(teledeclarationStore)
const canteenStore = useStoreCanteen()
const { canteenInformations } = storeToRefs(canteenStore)
const isGroupe = computed(() => canteenInformations.value.isGroupe)
const isInGroupe = computed(() => !!canteenInformations.value.groupe)

/* Introduction */
const introduction = computed(() => {
  const mealCount = isGroupe.value ? diagnostic.value?.satellitesNombreRepasAnSum : diagnostic.value?.nombreRepasAn
  const satellitesCount = canteenInformations.value.satellitesCount
  return {
    valeurTotale: formatNumber(diagnostic.value?.valeurTotale),
    couverts: `${formatNumber(mealCount)}\u00A0${mealCount > 1 ? 'couverts' : 'couvert'}`,
    restaurants: `${satellitesCount}\u00A0${satellitesCount > 1 ? 'restaurants' : 'restaurant'}`,
  }
})

/* TD CTA */
const sentence = computed(() => {
  if (!canBeTeledeclared.value) return "Vous devez corriger votre télédéclaration pour la télédéclarer"
  if (isGroupe.value) return "Je valide ma télédéclaration"
  return "Je valide ma télédéclaration et la publication des données sur ma page publique"
})
const icon = computed(() => canBeTeledeclared.value ? "fr-icon-checkbox-circle-fill fr-text-default--success" : "fr-icon-checkbox-line fr-text-mention--grey")
const isModalOpened = ref(false)
</script>
<template>
  <div>
    <div class="fr-grid-row fr-grid-row--gutters fr-grid-row--top fr-mb-2w">
      <div class="fr-col-12 fr-col-md-7">
        <h2 class="fr-h5">Votre télédéclaration vous semble-t-elle cohérente ?</h2>
        <p v-if="canBeTeledeclared">Toutes vos données d’approvisionnement sont saisies. Le récapitulatif de vos données est consultable ci-dessous. Vous pouvez donc vérifier vos données avant de soumettre votre télédéclaration.</p>
        <template v-if="isInGroupe">
          <p>
            Les approvisionnements que vous allez télédéclarer viendront compléter ceux déclarés par votre groupe, sans modifier la télédéclaration de ce dernier. Ils seront pris en compte dans votre justificatif de télédéclaration.
          </p>
          <DsfrCallout class="tunnel-teledeclaration-callout-field">
            <p class="fr-mb-0">
              Vous allez déclarer <span class="fr-text--bold">{{ introduction.valeurTotale }}&nbsp;€&nbsp;HT</span> d’achat additionnels pour <span class="fr-text--bold">{{ introduction.couverts }}</span>.
            </p>
          </DsfrCallout>
        </template>
        <TunnelTeledeclarationMealCostField v-else>
          <template #introduction>
            <p class="fr-mb-2w">
              Vous allez déclarer <span class="fr-text--bold">{{ introduction.valeurTotale }}&nbsp;€&nbsp;HT d’achat</span>
              <template v-if="isGroupe"> pour les <span class="fr-text--bold">{{ introduction.restaurants }}</span> de votre groupe, rassemblant <span class="fr-text--bold">{{ introduction.couverts }}</span>.</template>
              <template v-else> pour <span class="fr-text--bold">{{ introduction.couverts }}</span>.</template>
            </p>
          </template>
        </TunnelTeledeclarationMealCostField>
      </div>
      <div class="fr-col-12 fr-col-md-5">
        <AppHelpCard
          :title="sentence"
          :icon="icon"
          :changeIconColor="true"
        >
          <DsfrButton
            label="Télédéclarer"
            icon="ri-send-plane-line"
            :disabled="!canBeTeledeclared"
            @click="isModalOpened = true"
          />
        </AppHelpCard>
      </div>
    </div>
    <DsfrAlert
      v-if="isGroupe && hasSatellitesErrors"
      type="error"
      title="Erreurs detectées sur des cantines rattachées à votre groupe"
      class="fr-mb-4w"
    >
      <p>
        Vous ne pouvez pas télédéclarer tant que les cantines rattachées à votre groupe ne sont pas corrigées. Retrouvez les cantines concernées par ces erreurs sur la page :
        <AppLinkRouter :to="{ name: 'GestionnaireCantineGroupe' }" title="Cantines du groupe" />
      </p>
    </DsfrAlert>
    <TunnelTeledeclarationAccordionsGroup />
    <TunnelTeledeclarationModal v-model:opened="isModalOpened" @close="isModalOpened = false" />
  </div>
</template>
