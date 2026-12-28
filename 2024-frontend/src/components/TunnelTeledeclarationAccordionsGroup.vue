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
const isInGroupe = computed(() => !!canteenInformations.value.groupe)
const accordions = computed(() => {
  const isGroupe = canteenInformations.value.isGroupe
  const list = []
  if (!isInGroupe.value) {
    list.push({
      title: isGroupe ? "Informations du groupe" : "Informations de la cantine",
      isCanteenFields: true,
      pageName: "GestionnaireTunnelApproInformations"
    })
    list.push({
      title: "Couverts annuels",
      pageName: isGroupe ? "GestionnaireTunnelApproCouvertsGroupe" : "GestionnaireTunnelApproCouverts"
    })
    list.push({
      title: "Mode de saisie",
      pageName: "GestionnaireTunnelApproSaisie"
    })
  }
  if (isInGroupe.value) {
    list.push({
      title: "Couverts additionnels",
      pageName: "GestionnaireTunnelApproCouvertsAdditionnels"
    })
  }
  list.push({
    title: "EGalim",
    pageName: "GestionnaireTunnelApproEgalim"
  })
  list.push({
    title: "Origine France et Europe",
    pageName: "GestionnaireTunnelApproOrigine"
  })
  list.push({
    title: "« Local » et circuit court",
    pageName: "GestionnaireTunnelApproLocalCircuitCourt"
  })
  return list
})
</script>

<template>
  <h3 class="fr-h6">Récapitulatif des données d’approvisionnements<span v-if="isInGroupe"> additionnels</span> saisies :</h3>
  <DsfrAccordionsGroup v-model="activeAccordion" class="fr-mb-4w">
    <TunnelTeledeclarationAccordionItem
      v-for="(accordion, index) in accordions"
      :key="accordion.title"
      :id="`accordion-${index}`"
      :accordion="accordion"
    />
  </DsfrAccordionsGroup>
</template>
