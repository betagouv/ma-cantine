<script setup>
import { computed } from "vue"
import { storeToRefs } from "pinia"
import { useRouter } from "vue-router"
import { useStorePurchaseSummary } from "@/stores/purchaseSummary.js"
import tunnelTeledeclarationService from "@/services/tunnelTeledeclaration.js"

defineProps(["opened"])
const emit = defineEmits(["close"])

const router = useRouter()
const { hasPurchaseLocal } = storeToRefs(useStorePurchaseSummary())
const definitionLocalLabel = tunnelTeledeclarationService.getField("definitionLocal").shortName

/* Next step */
const nextStep = computed(() => {
  if (hasPurchaseLocal.value) return { label: "Aller à l'étape « Local » et circuit court", name: "GestionnaireTunnelApproLocalCircuitCourt" }
  return { label: "Aller au récapitulatif", name: "GestionnaireTunnelApproRecapitulatif" }
})
</script>

<template>
  <DsfrModal
    :opened="opened"
    title="Le remplissage automatique a été effectué"
    @close="emit('close')"
  >
    <p>
      Toutes les données que vous avez renseignées dans votre Outil Suivi des Achats ont été intégrées à votre télédéclaration.
      Vous pouvez retrouver le détail des informations renseignées dans l'étape récapitulatif.
      Il est possible de modifier une des valeurs avant de télédéclarer.
    </p>
    <p v-if="hasPurchaseLocal" class="fr-text--bold">
      Attention : comme vous avez indiqué des achats dans la catégorie « Local », il vous reste à remplir manuellement le champ « {{ definitionLocalLabel }} ».
    </p>
    <div class="ma-cantine--flex-end">
      <DsfrButton
        primary
        :label="nextStep.label"
        @click="router.push({ name: nextStep.name })"
      />
    </div>
  </DsfrModal>
</template>
