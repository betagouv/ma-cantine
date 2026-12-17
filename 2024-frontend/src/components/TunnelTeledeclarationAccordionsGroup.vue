<script setup>
import { ref, computed } from 'vue'
import { storeToRefs } from 'pinia'
import { useStoreCanteen } from '@/stores/canteen'
import TunnelTeledeclarationAccordionItem from '@/components/TunnelTeledeclarationAccordionItem.vue'

/* Stores */
const canteenStore = useStoreCanteen()
const { canteenInformations } = storeToRefs(canteenStore)

/* Accordions */
const activeAccordion = ref()
const accordions = computed(() => {
  const isGroupe = canteenInformations.value.isGroupe
  return [
    {
      title: isGroupe ? "Informations du groupe" : "Informations de la cantine",
      isCanteenFields: true,
      pageName: "GestionnaireTunnelApproInformations"
    },
    {
      title: "Couverts annuels",
      pageName: isGroupe ? "GestionnaireTunnelApproCouvertsGroupe" : "GestionnaireTunnelApproCouverts"
    },
    {
      title: "Mode de saisie",
      pageName: "GestionnaireTunnelApproSaisie"
    },
    {
      title: "EGalim",
      pageName: "GestionnaireTunnelApproEgalim"
    },
    {
      title: "Origine France et Europe",
      pageName: "GestionnaireTunnelApproOrigine"
    },
    {
      title: "« Local » et circuit court",
      pageName: "GestionnaireTunnelApproLocalCircuitCourt"
    }
  ]
})
</script>

<template>
  <h3 class="fr-h6">Récapitulatif des données d’approvisionnements saisies :</h3>
  <DsfrAccordionsGroup v-model="activeAccordion" class="fr-mb-4w">
    <TunnelTeledeclarationAccordionItem
      v-for="(accordion, index) in accordions"
      :key="accordion.title"
      :id="`accordion-${index}`"
      :accordion="accordion"
    />
  </DsfrAccordionsGroup>
</template>
