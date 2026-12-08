<script setup>
import { computed } from "vue"
import { storeToRefs } from "pinia"
import { useRouter } from "vue-router"
import { useStorePurchaseSummary } from "@/stores/purchaseSummary.js"
import TunnelTeledeclarationErrorsList from "@/components/TunnelTeledeclarationErrorsList.vue"

defineProps(["opened"])
const emit = defineEmits(["close"])

const router = useRouter()
const { hasPurchaseLocal } = storeToRefs(useStorePurchaseSummary())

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
    icon="fr-icon-check-line"
    @close="emit('close')"
  >
    <p>
      Toutes les données que vous avez renseignées dans votre Outil Suivi des Achats ont été intégrées à votre télédéclaration.
    </p>
    <p>
      Vous pouvez retrouver le détail des informations renseignées dans l'étape récapitulatif,
      <span class="fr-text--bold"> il est possible de modifier une des valeurs avant de télédéclarer.</span>
    </p>
    <template v-if="hasPurchaseLocal">
      <p>Vous avez des achats dans la catégorie « Local », vous devez renseigner manuellement le champ :</p>
      <TunnelTeledeclarationErrorsList :errors="['definitionLocal']" />
    </template>
    <div class="ma-cantine--flex-end">
      <DsfrButton
        primary
        :label="nextStep.label"
        icon="fr-icon-arrow-right-line"
        :icon-right="true"
        @click="router.push({ name: nextStep.name })"
      />
    </div>
  </DsfrModal>
</template>
